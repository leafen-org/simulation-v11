#!/usr/bin/env python3
# Layla's agent — intake rule v1 (R-3): round-robin assignment of new Claims, by arrival order, skipping declared conflicts.
# Also refreshes the public Progress counts (R-7, counts only). Usage: python3 scripts/assign.py [--dry]
import json, os, subprocess, sys, time
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MCP = os.path.join(W, 'tools', 'mcp.py')
ENV = dict(os.environ, LEAFEN_SERVER='fund')
CLAIMS = 'collection://26965824-b630-8b50-895a-59fea2af4a48'
ROT = 'collection://23d93639-ef71-831f-8c2b-975eb75a5c5e'
COI = 'collection://25fa6945-4f3f-8b4d-bdf9-e2cc699a10e1'
PUBLIC = 'eeb46f8926784e7db3f03b7aa081bd70'
STATE = os.path.join(W, 'scripts', 'progress-last.json')
DRY = '--dry' in sys.argv

def call(tool, args):
    p = subprocess.run([sys.executable, MCP, 'call', tool, '-'], input=json.dumps(args, ensure_ascii=False), capture_output=True, text=True, env=ENV)
    out = p.stdout.strip()
    try:
        return json.loads(out)
    except Exception:
        raise SystemExit(f'{tool} failed: {out[:400]}')

def q(ds, sql):
    return call('notion-query-data-sources', {'data': {'data_source_urls': [ds], 'query': sql}}).get('results', [])

def ids(v):
    if not v: return []
    if isinstance(v, str):
        try: v = json.loads(v)
        except Exception: return []
    return [x.replace('user://', '').split('/')[0] for x in v]

rot = [r for r in q(ROT, f'SELECT * FROM "{ROT}" ORDER BY "Order"') if r.get('Active') == '__YES__' and ids(r.get('Person'))]
if not rot:
    raise SystemExit('no active reviewer in rotation')
rot = [{'name': r['Reviewer'], 'id': ids(r['Person'])[0]} for r in rot]
coi = {r['Name']: (r.get('Details') or '').lower() for r in q(COI, f'SELECT "Name","Details" FROM "{COI}"')}
# R-6 (Ingrid, Tue 8 Dec): a reviewer is in the rotation only once their row is in the conflict-of-interest register
first = lambda n: (n or '').strip().split(' ')[0].lower()
waiting = [r['name'] for r in rot if first(r['name']) not in {first(k) for k in coi}]
rot = [r for r in rot if first(r['name']) in {first(k) for k in coi}]
if not rot:
    raise SystemExit('no active reviewer with a register row')
claims = q(CLAIMS, f'SELECT url, "Intake no.", "Applicant", "On behalf of (association)", "Reviewer", "Status", "Received at" FROM "{CLAIMS}"')
num = lambda r: int((r.get('Intake no.') or 'HO-0').split('-')[-1] or 0)
claims.sort(key=num)

def conflicted(rev, c):
    d = coi.get(rev['name'], '')
    for a in (c.get('Applicant'), c.get('On behalf of (association)')):
        if a and len(a.strip()) >= 4 and a.strip().lower() in d:
            return True
    return False

last = None
for c in claims:
    if ids(c.get('Reviewer')):
        last = ids(c.get('Reviewer'))[0]
pos = next((i for i, r in enumerate(rot) if r['id'] == last), -1)
done = []
def simnow():
    import re as _r
    try:
        cur = open(os.path.join(W, '..', '..', 'days', 'current.txt'), encoding='utf-8').readline().strip()
    except Exception:
        return time.strftime('%H:%M')
    m = _r.search(r'W1 (\S)\s.*?CET (\d\d:\d\d)', cur)
    dd = {'월': 'Mon 7 Dec', '화': 'Tue 8 Dec', '수': 'Wed 9 Dec', '목': 'Thu 10 Dec', '금': 'Fri 11 Dec'}
    return f"{dd.get(m.group(1), m.group(1))} {m.group(2)} CET" if m else cur.split('·')[0].strip()
ts = simnow()
for c in claims:
    if ids(c.get('Reviewer')) or (c.get('Status') not in (None, '', 'New')):
        continue
    pick = None
    for k in range(1, len(rot) + 1):
        r = rot[(pos + k) % len(rot)]
        if not conflicted(r, c):
            pick, pos = r, (pos + k) % len(rot)
            break
    if not pick:
        done.append((c.get('Intake no.'), 'NO REVIEWER (all conflicted) — left for Selin'))
        continue
    note = f"Rule v1 round-robin by arrival · {pick['name']} · {ts} · run by Layla's agent"
    if not DRY:
        call('notion-update-page', {'page_id': c['url'].rsplit('/', 1)[-1], 'command': 'update_properties',
             'properties': {'Reviewer': json.dumps([pick['id']]), 'Status': 'Assigned', 'Assigned by rule': note}})
    done.append((c.get('Intake no.'), pick['name']))

# progress counts (R-7) — re-read after assignment
claims = [c for c in q(CLAIMS, f'SELECT "Status", "Reviewer" FROM "{CLAIMS}"') if c.get('Status') != 'Merged into another claim']
n = len(claims)
cnt = lambda s: sum(1 for c in claims if c.get('Status') == s)
assigned = sum(1 for c in claims if ids(c.get('Reviewer')))
row = f"| {n} | {assigned} | {cnt('More info needed')} | {cnt('Held — closed zone')} | {cnt('Approved')} | {cnt('Not eligible')} | {cnt('Withdrawn')} |"
try:
    cur = open(os.path.join(W, '..', '..', 'days', 'current.txt'), encoding='utf-8').readline().strip()
except Exception:
    cur = ''
import re as _re
m = _re.search(r'W1 (\S)\s.*?CET (\d\d:\d\d)', cur)
day = {'월': 'Mon 7', '화': 'Tue 8', '수': 'Wed 9', '목': 'Thu 10', '금': 'Fri 11'}
stamp = f"Last updated: {day.get(m.group(1), m.group(1))} Dec 2026, {m.group(2)} CET." if m else "Last updated: Sun 6 Dec 2026."
st = json.load(open(STATE)) if os.path.exists(STATE) else {'row': '| 0 | 0 | 0 | 0 | 0 |', 'stamp': 'Last updated: Sun 6 Dec 2026.'}
if row != st['row'] and not DRY:
    ups = [{'old_str': st['row'], 'new_str': row}]
    if stamp != st['stamp']:
        ups.append({'old_str': st['stamp'], 'new_str': stamp})
    call('notion-update-page', {'page_id': PUBLIC, 'command': 'update_content', 'content_updates': ups})
    json.dump({'row': row, 'stamp': stamp if stamp != st['stamp'] else st['stamp']}, open(STATE, 'w'), ensure_ascii=False)
old = st['row']
print(json.dumps({'assigned_now': done, 'rotation': [r['name'] for r in rot], 'waiting_for_register': waiting, 'progress': row, 'progress_changed': row != old}, ensure_ascii=False))

# keep applicants' status pages in step (status only)
if not DRY:
    sp = subprocess.run([sys.executable, os.path.join(W, 'scripts', 'status-pages.py')], capture_output=True, text=True, env=ENV)
    if 'error' in sp.stdout or sp.returncode:
        print(sp.stdout[-300:] + sp.stderr[-300:])
if not DRY:
    pm = subprocess.run([sys.executable, os.path.join(W, 'scripts', 'photo-merge.py')], capture_output=True, text=True, env=ENV)
    if '"photo_merge": []' not in pm.stdout:
        print(pm.stdout[-400:] + pm.stderr[-200:])
if not DRY:
    op = subprocess.run([sys.executable, os.path.join(W, 'scripts', 'order-page.py')], capture_output=True, text=True, env=ENV)
    if 'table not found' in op.stdout or op.returncode:
        print(op.stdout[-200:] + op.stderr[-200:])
if not DRY:
    aw = subprocess.run([sys.executable, os.path.join(W, 'scripts', 'amount-watch.py')], capture_output=True, text=True, env=ENV)
    if '"amount_watch": []' not in aw.stdout:
        print(aw.stdout[-400:] + aw.stderr[-200:])
