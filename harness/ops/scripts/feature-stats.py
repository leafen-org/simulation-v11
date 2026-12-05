#!/usr/bin/env python3
"""기능 쓴 횟수 — v10 본판. 10명 판 SUMMARY 4절의 갈래를 그대로 쓴다(decisions.md 10절: 끝 요약에서 기능별 쓴 횟수).

읽음: <root>/persons/*/events.jsonl. 갈래는 "feature" 칸 먼저(문자열 또는 목록), 없으면 summary·page의 낱말로 짐작(=keyword).
what에서 바로 나오는 것(멘션·댓글·물음·답·공유·폼 제출 등)은 늘 what으로 센다.
쓰는 곳: <out>/features.md, <out>/features.json (기본 out = <root>/evidence)
쓰는 법: python3 -I feature-stats.py [--root M] [--out DIR]
"""
import argparse, collections, csv, datetime as dt, glob, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_ROOT = os.path.dirname(os.path.dirname(HERE))

# (갈래, 표 이름, 낱말 정규식) — '이사회 board'·'달력:' 알림과 헷갈리지 않게 좁게
KW = [
    ('automation', '자동화', r'\bautomations?\b|자동화|\btrigger(?:ed|s)?\b|button (?:action|property)|when (?:a )?(?:form|row|page) .{0,30}(?:then|→)'),
    ('view:board', '보드 보기', r'board view|kanban|status board|보드 보기|보드 뷰|as a board|by-status board'),
    ('view:calendar', '달력 보기', r'calendar view|캘린더 보기|달력 보기|캘린더 뷰|calendar layout|as a calendar'),
    ('view:timeline', '타임라인 보기', r'timeline view|타임라인 보기|타임라인 뷰|gantt|as a timeline'),
    ('view:gallery', '갤러리 보기', r'gallery view|갤러리'),
    ('view:list', '리스트 보기', r'list view|리스트 보기|as a list view'),
    ('view:chart', '차트 보기', r'chart view|차트 보기|as a chart'),
    ('view', '보기 추가(종류 모름)', r'\b(?:new|added|add|created|linked) (?:a )?(?:\w+ )?view\b|보기 추가|linked database view|뷰 추가'),
    ('filter', '필터', r'\bfilter(?:ed|s|ing)?\b|필터'),
    ('sort', '정렬', r'\bsort(?:ed|s|ing)?\b|정렬'),
    ('group', '묶기', r'\bgroup(?:ed|ing)? by\b|\bgrouped\b|묶기|묶어|그룹화'),
    ('formula', '수식', r'\bformulas?\b|수식'),
    ('rollup', '롤업', r'roll-?ups?\b|롤업'),
    ('relation', '관계', r'relation (?:property|column|field)|two-way relation|관계 속성|관계형 속성|related (?:DB|database)'),
    ('template', '템플릿', r'\btemplates?\b|템플릿'),
    ('form', '폼', r'\bforms?\b|폼\b|양식'),
    ('database', 'DB', r'\bdatabases?\b|\bDBs?\b|데이터베이스'),
    ('version-history', '버전 기록', r'version history|버전 기록|page history|revision'),
    ('sql', 'SQL', r'\bSQL\b'),
    ('guest', '손님', r'\bguests?\b|손님|게스트'),
    ('publish-web', '웹 게시', r'publish(?:ed)? (?:to|on) (?:the )?web|public page|웹 게시|공개 page'),
    ('export', '내보내기·PDF', r'\bexport(?:ed|s)?\b|\bPDF\b|내보내'),
    ('approval-app', '결재', r'approval app|결재'),
]
KWC = [(k, n, re.compile(r, re.I)) for k, n, r in KW]
NAME = {k: n for k, n, _ in KW}
WHAT_FEAT = {'mention': '멘션', 'comment': '댓글', 'reply': '답글', 'ask': '묻기', 'answer': '답', 'share': '공유', 'invite': '초대',
             'join': '합류', 'permission': '권한', 'upload': '올림', 'download': '받음', 'export': '내보내기', 'import': '가져오기',
             'publish': '게시', 'submit': '제출', 'register': '등록', 'vote': '표', 'decision': '결정', 'approve': '승인', 'search': '검색',
             'form': '폼(what)', 'agent': '에이전트 연결'}
ORDER = ['automation', 'view:board', 'view:calendar', 'view:timeline', 'view:gallery', 'view:list', 'view:chart', 'view', 'filter', 'sort',
         'group', 'formula', 'rollup', 'relation', 'template', 'form', 'form:created', 'form:submitted', 'form:failed', 'database',
         'database:created', 'guest', 'guest-share', 'publish-web', 'version-history', 'sql', 'export', 'approval-app']
NAME.update({'form:created': '폼 만듦·게시', 'form:submitted': '폼 제출 성공', 'form:failed': '폼 실패(ok=false)',
             'database:created': 'DB 만듦', 'guest-share': '손님 공유·초대·합류'})


def load_cast(root):
    for name in ('cast.tsv', 'roster.tsv'):
        p = os.path.join(root, 'ops', name)
        if os.path.exists(p):
            with open(p, encoding='utf-8') as f:
                return {r['slug']: r for r in csv.DictReader(f, delimiter='\t')}
    return {}


def feats(e):
    """→ (set of features, source 'field'|'keyword')"""
    f = e.get('feature')
    text = f"{e.get('summary', '')} {e.get('page', '')}"
    what = e.get('what', '')
    out, src = set(), 'keyword'
    if f:
        src = 'field'
        for x in (f if isinstance(f, list) else re.split(r'[,\s]+', str(f))):
            x = x.strip().lower()
            if x:
                out.add('view:' + x[5:] if x.startswith('view:') else x)
    else:
        for k, _, rx in KWC:
            if rx.search(text):
                out.add(k)
        if any(o.startswith('view:') for o in out):
            out.discard('view')
    if what == 'form':
        out.add('form')
    if 'form' in out:
        if e.get('ok') is False:
            out.add('form:failed')
        elif what in ('submit', 'register', 'ask'):
            out.add('form:submitted')
        elif what in ('create', 'publish', 'edit', 'form', 'setup'):
            out.add('form:created')
    if 'database' in out and what == 'create':
        out.add('database:created')
    if 'guest' in out and what in ('share', 'invite', 'join', 'permission'):
        out.add('guest-share')
    return out, src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default=DEFAULT_ROOT)
    ap.add_argument('--out')
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    out = os.path.abspath(a.out or os.path.join(root, 'evidence'))
    os.makedirs(out, exist_ok=True)
    cast = load_cast(root)
    cnt, who_f, co_f, srcs = collections.Counter(), collections.defaultdict(set), collections.defaultdict(collections.Counter), collections.Counter()
    whats, vias, bys, okfalse, per_person = collections.Counter(), collections.Counter(), collections.Counter(), [], collections.defaultdict(collections.Counter)
    examples = collections.defaultdict(list)
    n = 0
    for p in sorted(glob.glob(os.path.join(root, 'persons', '*', 'events.jsonl'))):
        slug = os.path.basename(os.path.dirname(p))
        for line in open(p, encoding='utf-8', errors='replace'):
            try:
                e = json.loads(line)
            except Exception:
                continue
            n += 1
            who = e.get('who') or slug
            co = cast.get(who, {}).get('co') or e.get('co') or '?'
            whats[e.get('what', '?')] += 1
            vias[e.get('via', '?')] += 1
            bys[e.get('by', '?')] += 1
            if e.get('ok') is False:
                okfalse.append(e)
            fs, src = feats(e)
            for f in fs:
                cnt[f] += 1
                srcs[(f, src)] += 1
                who_f[f].add(who)
                co_f[f][co] += 1
                per_person[who][f] += 1
                if len(examples[f]) < 3:
                    examples[f].append(f"{who}: {str(e.get('summary', ''))[:110]}")
            w = e.get('what')
            if w in WHAT_FEAT:
                per_person[who]['what:' + w] += 1
    cos = sorted({c for d in co_f.values() for c in d} | set('FGROWIBCMVKANX'))
    feats_all = ORDER + sorted(k for k in cnt if k not in ORDER)
    stamp = dt.datetime.now().astimezone().isoformat(timespec='seconds')
    json.dump(dict(generated=stamp, root=root, events=n, features={f: dict(count=cnt[f], people=sorted(who_f[f]), by_company=dict(co_f[f]),
                                                                           field=srcs[(f, 'field')], keyword=srcs[(f, 'keyword')]) for f in feats_all},
                   what=dict(whats), via=dict(vias), by=dict(bys), ok_false=len(okfalse),
                   per_person={k: dict(v) for k, v in per_person.items()}),
              open(os.path.join(out, 'features.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    L = [f'# 기능 쓴 횟수 — {stamp}', '',
         f'- events.jsonl {n}줄. "feature" 칸이 있으면 그것(field), 없으면 summary·page 낱말 짐작(keyword) — keyword는 넘치거나 모자랄 수 있어 보기 줄로 확인.',
         '- 갈래는 10명 판 SUMMARY 4절과 같다(자동화·보기·필터/정렬/묶기·수식/롤업·템플릿·폼·DB·멘션/댓글·공유/손님·버전 기록/SQL/폰).', '',
         '## 기능별', '', '| 기능 | 횟수 | field/keyword | 사람 수 | 회사별 | 보기 |', '|---|---|---|---|---|---|']
    for f in feats_all:
        L.append(f"| {NAME.get(f, f)} (`{f}`) | {'**0**' if not cnt[f] else cnt[f]} | {srcs[(f, 'field')]}/{srcs[(f, 'keyword')]} | {len(who_f[f])} "
                 f"| {' '.join(f'{c}{co_f[f][c]}' for c in cos if co_f[f][c]) or '-'} | {' / '.join(examples[f][:2]).replace('|', '¦')} |")
    L += ['', '## what (멘션·댓글·물음·답·공유 등)', '', '| what | 줄 |', '|---|---|'] + [f'| {w} | {c} |' for w, c in whats.most_common()]
    L += ['', f"## via · by · ok=false", '', '- via: ' + ' · '.join(f'{k} {v}' for k, v in vias.most_common()),
          '- by: ' + ' · '.join(f'{k} {v}' for k, v in bys.most_common()), f'- ok=false: {len(okfalse)}']
    L += [f"  - {e.get('who')} {e.get('what')}: {str(e.get('summary', ''))[:140]}" for e in okfalse[:25]]
    L += ['', '## 회사 × 기능', '', '| 기능 | ' + ' | '.join(cos) + ' |', '|---|' + '---|' * len(cos)]
    for f in feats_all:
        if cnt[f]:
            L.append(f'| {NAME.get(f, f)} | ' + ' | '.join(str(co_f[f][c] or '') for c in cos) + ' |')
    L += ['', '## 사람별 (기능만)', '', '| 사람 | 회사 | 기능 |', '|---|---|---|']
    for who in sorted(per_person):
        fs = ', '.join(f'{NAME.get(k, k)} {v}' for k, v in sorted(per_person[who].items()) if not k.startswith('what:'))
        L.append(f"| {who} | {cast.get(who, {}).get('co', who[:1].upper())} | {fs or '-'} |")
    L += ['', '## 아무도 안 쓴 기능', '', ', '.join(NAME.get(f, f) for f in ORDER if not cnt[f]) or '없음']
    open(os.path.join(out, 'features.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print(f'features: 사건 {n}줄 · ' + ' · '.join(f'{f} {cnt[f]}' for f in ORDER if cnt[f]))
    print('  0:', ', '.join(f for f in ORDER if not cnt[f]))
    print('→', os.path.join(out, 'features.md'))


if __name__ == '__main__':
    main()
