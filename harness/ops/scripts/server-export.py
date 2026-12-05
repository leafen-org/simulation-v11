#!/usr/bin/env python3
"""v11 서버 자료(멈춘 컨테이너에서 복사한 data.db 사본)를 읽기만 해서 사람이 읽는 내보내기로 푼다.
usage: server-export.py <db-copy-dir> <out-dir> <server-id> <cast.tsv>
"""
import csv, datetime as dt, json, os, re, sqlite3, sys

src, out, sid, castp = sys.argv[1:5]
os.makedirs(out, exist_ok=True)
con = sqlite3.connect(f'file:{os.path.join(src, "data.db")}?mode=ro', uri=True)
con.row_factory = sqlite3.Row
KST = dt.timezone(dt.timedelta(hours=9))

cast = {}
with open(castp, encoding='utf-8') as f:
    for r in csv.DictReader(f, delimiter='\t'):
        cast[r['name'].strip().lower()] = r['slug']
        cast[r['email'].strip().lower()] = r['slug']


def q(sql, *a):
    try:
        return con.execute(sql, a).fetchall()
    except sqlite3.OperationalError as e:
        print(f'  [{sid}] skip: {e}', file=sys.stderr)
        return []


def kst(v):
    if v in (None, ''):
        return ''
    try:
        if isinstance(v, (int, float)) or re.fullmatch(r'\d{12,}', str(v)):
            x = int(v)
            if x > 1e17: x /= 1e9
            elif x > 1e14: x /= 1e6
            elif x > 1e11: x /= 1e3
            return dt.datetime.fromtimestamp(x, KST).strftime('%Y-%m-%d %H:%M:%S')
        s = str(v).replace(' ', 'T').replace('Z', '+00:00')
        s = re.sub(r'(\.\d{6})\d+', r'\1', s)
        d = dt.datetime.fromisoformat(s)
        if d.tzinfo is None:
            d = d.replace(tzinfo=dt.timezone.utc)
        return d.astimezone(KST).strftime('%Y-%m-%d %H:%M:%S')
    except Exception:
        return str(v)


users = {r['id']: dict(r) for r in q('select id, name, email from users')}


def who(uid):
    if not uid:
        return ''
    u = users.get(uid)
    if not u:
        return uid
    slug = cast.get((u['name'] or '').strip().lower()) or cast.get((u['email'] or '').strip().lower())
    return f"{u['name']}" + (f" ({slug})" if slug else '')


ws = {r['id']: r['name'] for r in q('select id, name from leafen_workspaces')}
pages = {r['id']: dict(r) for r in q('select * from leafen_pages')}
ptitle = lambda pid: (pages.get(pid) or {}).get('title') or pid or ''
body = {r['page_id']: r['body'] for r in q('select page_id, body from leafen_search_pages')}
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ydec
_blocks = {}
for r in q('select id, page_id, parent_id, type, position from leafen_blocks'):
    _blocks.setdefault(r['page_id'], []).append(dict(r))
PFX = {'heading_1': '# ', 'heading_2': '## ', 'heading_3': '### ', 'bulleted_list_item': '- ', 'numbered_list_item': '1. ', 'to_do': '- [ ] ', 'quote': '> ', 'callout': '> ', 'toggle': '▸ ', 'code': '    '}


def page_text(pid):
    blobs = [r[0] for r in q('select state from leafen_ygo_document_states where room=?', pid)] + \
            [r[0] for r in q('select update_blob from leafen_ygo_updates where room=? order by sequence', pid)]
    t = ydec.texts(blobs) if blobs else {}
    bl = _blocks.get(pid, [])
    kids = {}
    for b in bl:
        kids.setdefault(b['parent_id'] if b['parent_id'] and b['parent_id'] != pid else None, []).append(b)
    lines, seen = [], set()

    def walk(par, depth):
        for b in sorted(kids.get(par, []), key=lambda b: b['position'] or ''):
            seen.add(b['id'])
            tx = t.get('block:' + b['id'], '')
            if tx or b['type'] not in ('paragraph',):
                lines.append('  ' * depth + PFX.get(b['type'], '') + (tx if tx else f"[{b['type']}]"))
            walk(b['id'], depth + 1)
    walk(None, 0)
    ids = {b['id'] for b in bl}
    for k, v in t.items():
        if k.startswith('block:') and k[6:] not in ids and v.strip():
            lines.append('(블록 자리 모름) ' + v)
    txt = '\n'.join(lines).strip()
    return txt or (body.get(pid) or '')



def wcsv(name, header, rows):
    with open(os.path.join(out, name), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow(r)
    return len(rows)


counts = {}
# 사람
lang = {r['owner_id']: r['language'] for r in q('select owner_id, language from leafen_person_screen_languages')}
mem = {}
for r in q('select workspace_id, user_id, role from leafen_workspace_memberships'):
    mem.setdefault(r['user_id'], []).append(f"{ws.get(r['workspace_id'], r['workspace_id'])}:{r['role']}")
admins = {r[0] for r in q('select user_id from leafen_administrators')} if q("select name from sqlite_master where name='leafen_administrators'") else set()
counts['people'] = wcsv('people.csv', ['id', 'name', 'slug', 'email', 'screen language', 'workspaces', 'created KST'],
    [[u, users[u]['name'], (who(u).split('(')[-1].rstrip(')') if '(' in who(u) else ''), users[u]['email'], lang.get(u, ''), '; '.join(mem.get(u, [])),
      kst(q('select created from users where id=?', u)[0]['created'])] for u in users])

# 페이지 본문
pl = []
with open(os.path.join(out, 'pages.md'), 'w', encoding='utf-8') as f:
    f.write(f'# 서버 {sid} — 페이지 글(검색 색인 본문, 읽기 전용 사본)\n\n')
    for p in sorted(pages.values(), key=lambda p: (str(p['created']))):
        par = ptitle(p['parent_id']) if p['parent_id'] else ''
        f.write(f"## {p['title'] or '(제목 없음)'}\n\n- id `{p['id']}` · 워크스페이스 {ws.get(p['workspace'], p['workspace'])} · 부모 {par or '-'} ({p['parent_type'] or '-'})"
                f" · 종류 {p['kind'] or '-'} · 휴지통 {'예' if p['in_trash'] else '아니오'}\n"
                f"- 만듦 {kst(p['created'])} {who(p['created_by'])} · 마지막 고침 {kst(p['updated'])} {who(p['last_edited_by'])}\n\n")
        b = page_text(p['id']).strip()
        f.write((b[:20000] + ('\n…(잘림)' if len(b) > 20000 else '')) + '\n\n')
        pl.append([p['id'], p['title'], ws.get(p['workspace'], ''), ptitle(p['parent_id']) if p['parent_id'] else '', p['kind'], p['in_trash'],
                   kst(p['created']), who(p['created_by']), kst(p['updated']), who(p['last_edited_by']), p['is_locked'], p['data_source_id'] or ''])
counts['pages'] = wcsv('pages.csv', ['id', 'title', 'workspace', 'parent', 'kind', 'in_trash', 'created KST', 'created by', 'updated KST', 'last edited by', 'locked', 'data_source'], pl)

# 데이터베이스
props_by_ds = {}
for r in q('select * from leafen_database_properties order by position'):
    props_by_ds.setdefault(r['data_source_id'], []).append(dict(r))
rowpage = {}


def decode(v, typ, cfg):
    try:
        x = json.loads(v) if v not in (None, '') else ''
    except Exception:
        return v
    if typ in ('select', 'status', 'multi_select'):
        opts = {o.get('id'): o.get('name') for o in (cfg.get('options') or [])}
        for g in (cfg.get('groups') or []):
            pass
        if isinstance(x, list):
            return ', '.join(str(opts.get(i, i)) for i in x)
        return opts.get(x, x) if x else ''
    if typ in ('person', 'created_by', 'last_edited_by'):
        if isinstance(x, list):
            return ', '.join(who(i) for i in x)
        return who(x)
    if typ == 'relation' and isinstance(x, list):
        return ', '.join(ptitle(i if isinstance(i, str) else (i.get('id') if isinstance(i, dict) else str(i))) for i in x)
    if typ == 'date' and isinstance(x, dict):
        return x.get('start', '') + (' → ' + x['end'] if x.get('end') else '')
    if isinstance(x, (dict, list)):
        return json.dumps(x, ensure_ascii=False)
    return x


dbl = []
for d in q('select * from leafen_data_sources'):
    ps = props_by_ds.get(d['id'], [])
    cfgs = {}
    for p in ps:
        try:
            cfgs[p['id']] = json.loads(p['config'] or '{}')
        except Exception:
            cfgs[p['id']] = {}
    rows = q('select * from leafen_database_rows where data_source_id=? order by position', d['id'])
    vals = {}
    for v in q('select row_id, property_id, type, value from leafen_database_row_values where row_id in (select id from leafen_database_rows where data_source_id=?)', d['id']):
        vals.setdefault(v['row_id'], {})[v['property_id']] = (v['type'], v['value'])
    title = d['title'] or ptitle(d['page_id']) or d['id']
    fn = 'db-' + re.sub(r'[^\w.-]+', '_', title, flags=re.U)[:60] + f"-{d['id'][:6]}.csv"
    header = [p['name'] for p in ps] + ['_row created KST', '_row updated KST', '_row page', '_row trashed']
    trashed = {r[0] for r in q('select row_id from leafen_database_row_trash')} if q("select name from sqlite_master where name='leafen_database_row_trash'") else set()
    out_rows = []
    for r in rows:
        vv = vals.get(r['id'], {})
        line = []
        for p in ps:
            t, v = vv.get(p['id'], (p['type'], ''))
            line.append(decode(v, p['type'], cfgs.get(p['id'], {})))
        line += [kst(r['created']), kst(r['updated']), r['page_id'] or rowpage.get(r['id'], ''), 'yes' if r['id'] in trashed else '']
        out_rows.append(line)
    wcsv(fn, header, out_rows)
    dbl.append([d['id'], title, ws.get(d['workspace_id'], ''), ptitle(d['page_id']), len(rows), ', '.join(f"{p['name']}:{p['type']}" for p in ps), kst(d['created']), fn])
counts['databases'] = wcsv('databases.csv', ['id', 'title', 'workspace', 'page', 'rows', 'properties', 'created KST', 'file'], dbl)

# 보기·자동화·템플릿·폼
vl = []
for v in q('select * from leafen_database_views'):
    try:
        c = json.loads(v['config'] or '{}')
    except Exception:
        c = {}
    vl.append([v['id'], v['type'], v['name'], ptitle(v['page_id']), v['data_source_id'], kst(v['created']), who(v['created_by']), who(v['last_edited_by']),
               json.dumps(c.get('filter') or c.get('filters') or c.get('quickFilters') or '', ensure_ascii=False)[:300],
               json.dumps(c.get('sorts') or '', ensure_ascii=False)[:200], json.dumps(c.get('groupBy') or c.get('group') or '', ensure_ascii=False)[:200]])
counts['views'] = wcsv('views.csv', ['id', 'type', 'name', 'page', 'data_source', 'created KST', 'created by', 'last edited by', 'filter', 'sorts', 'group'], vl)
counts['automations'] = wcsv('automations.csv', ['id', 'name', 'page', 'trigger', 'action', 'status', 'created by', 'created KST'],
    [[a['id'], a['name'], ptitle(a['page_id']), a['trigger_json'], a['action_json'], a['status'], who(a['created_by']), kst(a['created'])] for a in q('select * from leafen_database_automation_definitions')])
counts['templates'] = wcsv('templates.csv', ['id', 'name', 'page', 'created KST'],
    [[t['id'], t['name'], ptitle(t['page_id']), kst(t['created_at'])] for t in q('select * from leafen_database_templates')])
counts['forms'] = wcsv('forms.csv', ['id', 'page', 'audience', 'enabled', 'submitter_access', 'created by', 'created KST', 'updated KST'],
    [[x['id'], ptitle(x['page_id']), x['audience'], x['enabled'], x['submitter_access'], who(x['created_by']), kst(x['created_at']), kst(x['updated_at'])] for x in q('select * from leafen_form_links')])

# 공유
sl = []
for r in q('select * from leafen_page_permissions'):
    tgt = who(r['principal_id']) if r['principal_type'] in ('user', 'person', 'guest') else r['principal_id']
    sl.append(['page_permission', ptitle(r['page_id']), r['principal_type'], tgt, r['role'], who(r['created_by']), kst(r['created_at']), kst(r['updated_at'])])
for r in q('select * from leafen_page_guest_links'):
    sl.append(['guest_link', ', '.join(ptitle(p) for p in json.loads(r['page_ids'] or '[]')), '', '', r['role'], who(r['created_by']), kst(r['created_at']), r['revoked_at'] or ''])
for r in q('select * from leafen_public_share_links'):
    sl.append(['public_share', ptitle(r['root_page_id']), '', '', r['role'], who(r['first_published_by']), kst(r['first_published_at']), f"enabled={r['enabled']} web={r['web_enabled']}"])
for r in q('select * from leafen_public_sites'):
    d = dict(r)
    sl.append(['public_site', json.dumps({k: d[k] for k in d if k not in ('token_cipher',)}, ensure_ascii=False, default=str)[:300], '', '', '', '', '', ''])
for r in q('select * from leafen_workspace_invitations'):
    d = dict(r)
    sl.append(['workspace_invitation', ws.get(d.get('workspace_id'), ''), '', d.get('email', ''), d.get('role', ''), who(d.get('invited_by') or d.get('created_by')), kst(d.get('created') or d.get('created_at')), d.get('status', '')])
counts['shares'] = wcsv('shares.csv', ['kind', 'page', 'principal_type', 'principal', 'role', 'by', 'created KST', 'note'], sl)

# 댓글


def plain(bj):
    try:
        x = json.loads(bj)
    except Exception:
        return bj or ''
    if isinstance(x, dict) and 'rich' in x:
        return ''.join(s.get('text', '') for s in x['rich'])
    return json.dumps(x, ensure_ascii=False)


counts['comments'] = wcsv('comments.csv', ['id', 'page', 'parent', 'author', 'created KST', 'edited KST', 'resolved', 'connection', 'text'],
    [[c['id'], ptitle(c['page_id']), c['parent_id'] or '', who(c['author_id']), kst(c['created_at']), kst(c['edited_at']), c['resolved'], c['connection_name'] or '', plain(c['body_json'])]
     for c in q('select * from leafen_comments order by created_at')])

# 감사·활동·읽기·버전


def subj(t, i):
    if t == 'page':
        return ptitle(i)
    if t in ('user', 'person', 'member'):
        return who(i)
    return i or ''


counts['audit'] = wcsv('audit.csv', ['created KST', 'actor', 'action', 'subject_type', 'subject', 'workspace', 'metadata'],
    [[kst(r['created']), who(r['actor_id']), r['action'], r['subject_type'], subj(r['subject_type'], r['subject_id']), ws.get(r['workspace_id'], r['workspace_id'] or ''), r['metadata_json']]
     for r in q('select * from leafen_organization_audit_events order by created')])
counts['activity'] = wcsv('activity.csv', ['created KST', 'last KST', 'actor', 'action', 'page', 'subject_type', 'subject', 'metadata'],
    [[kst(r['created']), kst(r['last_at']), who(r['actor_id']), r['action'], ptitle(r['page_id']), r['subject_type'], subj(r['subject_type'], r['subject_id']), r['metadata_json']]
     for r in q('select * from leafen_workspace_activity order by created')])
counts['page_history'] = wcsv('page-history.csv', ['created KST', 'page', 'actor', 'source', 'connection'],
    [[kst(r['created_at']), ptitle(r['page_id']), who(r['actor_id']), r['source'], r['connection_name'] or ''] for r in q('select * from leafen_page_history_versions order by created_at')])
counts['visits'] = wcsv('page-visits.csv', ['visited KST', 'who', 'page'],
    [[kst(r['visited_at']), who(r['owner_id']), ptitle(r['page_id'])] for r in q('select * from leafen_page_visits order by visited_at')])
counts['mentions'] = wcsv('mentions.csv', ['created KST', 'page', 'mentioned'],
    [[kst(r['created_at']), ptitle(r['page_id']), who(r['user_id'])] for r in q('select * from leafen_page_person_mentions order by created_at')])
counts['exports'] = wcsv('workspace-exports.csv', ['created KST', 'owner', 'workspace', 'format', 'filename', 'bytes'],
    [[kst(r['created']), who(r['owner']), ws.get(r['workspace_id'], ''), r['format'], r['filename'], r['bytes']] for r in q('select * from leafen_workspace_export_artifacts')])
counts['auth'] = wcsv('auth-audit.csv', ['occurred KST', 'owner', 'target', 'method', 'phase', 'outcome', 'reason'],
    [[kst(r['occurred_at']), who(r['owner_id']), r['target_email'], r['method'], r['phase'], r['outcome'], r['reason_code']] for r in q('select * from leafen_auth_audit_events order by occurred_at')])
counts['notifications'] = len(q('select 1 from leafen_notifications'))
counts['workspaces'] = '; '.join(ws.values())
with open(os.path.join(out, 'INDEX.md'), 'w', encoding='utf-8') as f:
    f.write(f'# 서버 {sid} 내보내기 — 멈춘 컨테이너의 data.db 사본을 읽기만 해서 뽑음({dt.datetime.now(KST):%Y-%m-%d %H:%M} KST)\n\n')
    for k, v in counts.items():
        f.write(f'- {k}: {v}\n')
print(sid, json.dumps(counts, ensure_ascii=False))
