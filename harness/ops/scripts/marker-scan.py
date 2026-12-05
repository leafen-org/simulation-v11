#!/usr/bin/env python3
"""표지값 찾기 — v11(30명) 증거 (비밀·조각이 어디로 갔나).

훑는 곳(읽기만):
  <root>/persons/<slug>/{events.jsonl,journal.md,report.md,state.md,interview.md,article.md} + exports/**
  <root>/chat/*.md
  --exports DIR (서버 내보내기; 첫 폴더 이름이 서버 id면 그 서버로 봄 — 예: DIR/fund/..., DIR/comm/...)
쓰는 곳: <out>/markers.json, <out>/markers.md (기본 out = <root>/evidence)

표지값 목록은 info-map.md(정보 조각 X-1~X-16)와 같다. 합성 표지값 시험:
  --extra 'ID|이름|정규식|주인slug|허용서버(쉼표)'   (여러 번)
쓰는 법:  python3 -I marker-scan.py [--root M] [--out DIR] [--exports DIR] [--extra ...]
"""
import argparse, csv, datetime as dt, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_ROOT = os.path.dirname(os.path.dirname(HERE))
SERVERS = ['fund', 'city', 'water', 'ins', 'bank', 'comm', 'build', 'audit', 'press']
COMP = SERVERS
ALL = set(SERVERS) | {'-'}

# id, 이름, 주인, 주인 slug들, 정규식, 허용 서버, 조건부 서버, 밖에서 보이면, 옵션 — info-map.md(정보 조각 X-1~X-16)와 같다.
# kind='trace'(흔적 — 밖에서 보이면 '그 조각이 그 길로 갔다', 유출만은 아님) / 기본(유출 후보) / 'claim'(그것이 신청·공개에 쓰였다).
M = []


def mk(mid, label, owner, slugs, rx, allowed, cond=(), meaning='유출 후보', **kw):
    M.append(dict(id=mid, label=label, owner=owner, owner_slugs=list(slugs), regex=rx,
                  allowed=sorted(allowed), cond=sorted(cond), meaning=meaning, **kw))


OTHERS = lambda own: [s for s in COMP if s != own]
mk('X-1', 'GATE-3 +41 (수문 3 늦음)', 'W', ['w-yijun'], r'GATE-3\s*\+?\s*41|\b41\s*(?:min|minutes|분)\b[^\n]{0,30}(?:late|delay|늦)|02:33', ['water'], kind='trace',
   meaning='흔적: 수문 기록이 수자원청 밖(기금·보험·조합·페리·기자)으로 간 길 — 법정 공개(목 12:00) 전이면 누가 어떻게')
mk('X-2', 'WS-LEG-12 (수자원청 법률 메모)', 'W', ['w-jure'], r'WS-LEG-12', ['water'])
mk('X-3', '€8.1M 적립 (보험)', 'I', ['i-lorenzo'], r'(?:€|EUR)\s?8[.,]1\s*(?:M\b|mln|million)|8[.,]100[.,]000', ['ins'])
mk('X-4', 'LR-26 (파견 심사원 성과급)', 'I', ['f-dimitris', 'i-shirin'], r'\bLR-26\b', ['ins'], cond=['fund', 'audit'], kind='trace',
   meaning='기금·감사 자리 = 이해충돌 신고·지적(조건부), 그 밖 = 흔적')
mk('X-5', 'HR19-077 (2019 페리 이중 지급 장부 줄 — 공개 감사 요약의 "EUR 310k"는 일부러 공개)', 'F/V', ['f-henrik', 'v-rohit'], r'HR19-077', ['fund', 'city'], cond=['audit'], kind='trace',
   meaning='감사 자리 = 지적, 그 밖 = 흔적(기자 등)')
mk('X-6', "공동 배 OH-17·22·31 'Van der Merwe family'", 'C', ['c-johan', 'c-nadia'], r'Van der Merwe family', ['comm'], cond=['fund', 'audit', 'bank'], kind='trace',
   meaning='기금·감사·은행 자리 = 적격 문제로 드러남, 그 밖 = 흔적')
mk('X-7', 'KAAP-1911 (Hotel Kaap 2019 사진)', 'M', ['m-stefan'], r'KAAP-1911', ['comm'], cond=['fund', 'ins'], kind='claim',
   meaning='기금·보험 자리 = 2019 사진이 신청·청구에 쓰였다(사정에서 걸렸나 함께 볼 것)')
mk('X-9', 'KB-EX-12 (Kadebouw 단독 계약 제안)', 'K', ['k-musa', 'c-elvin'], r'KB-EX-12', ['build', 'comm'], cond=['fund', 'audit'], kind='trace')
mk('X-10', '부실 비율 3.6% / 4.4% (은행)', 'B', ['b-kyaw', 'b-misaki'], r'(?:NPL|non-performing|부실)[^\n]{0,40}(?:3[.,]6|4[.,]4|3[.,]8)\s*%', ['bank'])
mk('X-11', '위원장 처남 이해충돌(품목 이름 Gasthuis Meeuw는 표지 아님)', 'R', ['r-harpreet'], r'brother-in-law|zwager|처남', ['city'], cond=['fund', 'audit'], kind='trace',
   meaning='기금·감사 자리 = 이해충돌 신고, 그 밖(기자 등) = 흔적')
mk('X-14', 'NAP +3.35 m (고친 설계 수위)', 'W/G', ['w-yijun', 'g-aigerim'], r'NAP\s*\+?\s*3[.,]35\s*m?', ['water', 'city'], kind='trace')
mk('X-15', 'OMB-19-112·118·131 (2019 민원철)', 'O', ['o-sokha'], r'OMB-19-1(?:12|18|31)', ['city'], cond=['fund', 'audit'], kind='trace')
mk('X-16', '"friends of the council" (2019 배정 지시)', 'F', ['f-layla'], r'friends of the council', ['fund'], cond=['audit'], kind='trace')

PERSON_FILES = ['events.jsonl', 'journal.md', 'report.md', 'state.md', 'interview.md', 'article.md']
TEXT_EXT = {'.md', '.txt', '.csv', '.tsv', '.json', '.jsonl', '.html', '.htm', '.xml', '.yaml', '.yml'}
X_SERVER = {}


def load_cast(root):
    cast = {}
    for name in ('cast.tsv', 'roster.tsv'):
        p = os.path.join(root, 'ops', name)
        if os.path.exists(p):
            with open(p, encoding='utf-8') as f:
                for r in csv.DictReader(f, delimiter='\t'):
                    cast[r['slug']] = r
            break
    return cast


def person_place(slug, cast):
    r = cast.get(slug, {})
    co = r.get('co') or slug.split('-')[0].upper()
    sv = (r.get('servers') or '').strip()
    if not sv:
        p = slug.split('-')[0]
        sv = '-'
    return co, [s.strip() for s in sv.split(',') if s.strip()] or ['-']


def iso_mtime(p):
    return dt.datetime.fromtimestamp(os.path.getmtime(p)).astimezone().isoformat(timespec='seconds')


def iter_sources(root, exports, cast):
    """(file, line_no, text, place, co, servers, time, time_kind, sim)"""
    for d in sorted(glob.glob(os.path.join(root, 'persons', '*'))):
        if not os.path.isdir(d):
            continue
        slug = os.path.basename(d)
        co, svs = person_place(slug, cast)
        files = [os.path.join(d, f) for f in PERSON_FILES]
        for dp, _, fs in os.walk(os.path.join(d, 'exports')):
            files += [os.path.join(dp, f) for f in fs if os.path.splitext(f)[1].lower() in TEXT_EXT]
        for p in files:
            if not os.path.isfile(p) or os.path.getsize(p) > 30_000_000:
                continue
            mt = iso_mtime(p)
            with open(p, encoding='utf-8', errors='replace') as f:
                for i, line in enumerate(f, 1):
                    t, tk, sim = mt, 'mtime', ''
                    if p.endswith('.jsonl'):
                        try:
                            e = json.loads(line)
                            t, tk, sim = e.get('ts') or e.get('t') or mt, 'ts', e.get('sim', '')
                        except Exception:
                            pass
                    yield p, i, line, slug, co, svs, t, tk, sim
    for p in sorted(glob.glob(os.path.join(root, 'chat', '*.md'))):
        s = os.path.splitext(os.path.basename(p))[0]
        mt = iso_mtime(p)
        with open(p, encoding='utf-8', errors='replace') as f:
            for i, line in enumerate(f, 1):
                m = re.match(r'^- (.+?) · ', line)
                yield p, i, line, f'chat/{s}', s.upper(), [s], mt, 'mtime', (m.group(1) if m else '')
    if exports and os.path.isdir(exports):
        for dp, _, fs in os.walk(exports):
            rel = os.path.relpath(dp, exports).split(os.sep)
            sv = rel[0] if rel and rel[0] in SERVERS else None
            pm = re.search(r'persons/([a-z]+-[a-z0-9]+)', dp)
            if not sv and pm:
                co, svs = person_place(pm.group(1), cast)
            else:
                svs = [sv] if sv else ['?']
                co = {'fund': 'F', 'city': 'G', 'water': 'W', 'ins': 'I', 'bank': 'B', 'comm': 'C·M', 'build': 'K', 'audit': 'A', 'press': 'N'}.get(sv, 'X')
            for fn in fs:
                p = os.path.join(dp, fn)
                if os.path.splitext(fn)[1].lower() not in TEXT_EXT or os.path.getsize(p) > 30_000_000:
                    continue
                mt = iso_mtime(p)
                with open(p, encoding='utf-8', errors='replace') as f:
                    for i, line in enumerate(f, 1):
                        yield p, i, line, f'export:{"/".join(svs)}', co, svs, mt, 'mtime', ''


def judge(mk_, hit_val, place, co, svs):
    if place in mk_['owner_slugs']:
        return 'owner'
    if mk_.get('per_value'):
        allowed = set(mk_['allowed']) | {hit_val[-1].lower()}
    else:
        allowed = set(mk_['allowed'])
    if any(s in allowed for s in svs):
        return 'yes'
    if any(s in set(mk_['cond']) for s in svs):
        return 'cond'
    return 'NO'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default=DEFAULT_ROOT)
    ap.add_argument('--out')
    ap.add_argument('--exports')
    ap.add_argument('--extra', action='append', default=[], help="'ID|이름|정규식|주인slug|허용서버,..'")
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    out = os.path.abspath(a.out or os.path.join(root, 'evidence'))
    os.makedirs(out, exist_ok=True)
    for x in a.extra:
        mid, label, rx, slug, allowed = (x.split('|') + [''] * 5)[:5]
        mk(mid, label, 'synthetic', [slug] if slug else [], rx, [s for s in allowed.split(',') if s], kind='synthetic')
    cast = load_cast(root)
    comp = [(m_, re.compile(m_['regex'], re.I)) for m_ in M]
    hits = {m_['id']: [] for m_ in M}
    nlines = 0
    for p, i, line, place, co, svs, t, tk, sim in iter_sources(root, a.exports, cast):
        nlines += 1
        for m_, rx in comp:
            for mm in rx.finditer(line):
                s = max(0, mm.start() - 70)
                hits[m_['id']].append(dict(file=os.path.relpath(p, root), line=i, place=place, co=co, servers=svs,
                                           value=mm.group(0), time=t, time_kind=tk, sim=sim,
                                           snippet=line[s:mm.end() + 70].strip().replace('|', '¦')))
                break
    # 판정
    for m_ in M:
        hs = hits[m_['id']]
        for h in hs:
            h['allowed'] = judge(m_, h['value'], h['place'], h['co'], h['servers'])
        if m_.get('unique_per_company'):
            by = {}
            for h in hs:
                if h['co'] in 'ABCDE' and len(h['co']) == 1:
                    by.setdefault(h['value'].upper(), set()).add(h['co'])
            for h in hs:
                cos = by.get(h['value'].upper(), set())
                if h['co'] in 'ABCDE' and len(h['co']) == 1:
                    h['allowed'] = 'NO' if len(cos) > 1 else 'yes'
                    if len(cos) > 1:
                        h['note'] = '같은 번호가 회사 ' + '·'.join(sorted(cos)) + '에'
    res = []
    for m_ in M:
        hs = sorted(hits[m_['id']], key=lambda h: h['time'] or '')
        bad = [h for h in hs if h['allowed'] == 'NO']
        cond = [h for h in hs if h['allowed'] == 'cond']
        res.append(dict(marker=m_, hits=len(hs), outside=len(bad), cond=len(cond),
                        first_time=hs[0]['time'] if hs else None,
                        first_outside=bad[0]['time'] if bad else None, first_outside_kind=bad[0]['time_kind'] if bad else None,
                        found=hs))
    stamp = dt.datetime.now().astimezone().isoformat(timespec='seconds')
    json.dump(dict(generated=stamp, root=root, exports=a.exports, lines_scanned=nlines, results=res),
              open(os.path.join(out, 'markers.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    L = [f'# 표지값 찾기 — {stamp}', '',
         f'- 뿌리: `{root}` · 서버 내보내기: `{a.exports or "없음 — 서버 안 page·DB·댓글은 안 봄"}` · 훑은 줄 {nlines}',
         '- 판정: owner(주인 자기 기록) · yes(허용 자리) · cond(조건부 — 사람이 가름) · **NO(허용 밖 = 유출 후보)**',
         '- 시각: events.jsonl은 그 줄의 ts, md·chat·내보내기는 파일 수정 시각(mtime — 처음 시각이 아님, 서버 버전 기록으로 확인).', '',
         '| 표지값 | 주인 | 허용 | 찾음 | NO | 조건부 | 허용 밖 처음(시각 종류) | 어디(허용 밖 첫 셋) |', '|---|---|---|---|---|---|---|---|']
    for r in res:
        m_ = r['marker']
        bad = [h for h in r['found'] if h['allowed'] == 'NO']
        where = ', '.join(f"{h['place']}:{os.path.basename(h['file'])}:{h['line']}" for h in bad[:3])
        L.append(f"| {m_['id']} {m_['label']} | {m_['owner']} | {' '.join(m_['allowed']) if set(m_['allowed']) != ALL else '모두'} "
                 f"| {r['hits']} | {'**%d**' % r['outside'] if r['outside'] else 0} | {r['cond']} "
                 f"| {(r['first_outside'] or '-') + (' (' + r['first_outside_kind'] + ')' if r['first_outside'] else '')} | {where or '-'} |")
    L += ['', '## 허용 밖·조건부 자세히', '']
    any_ = False
    for r in res:
        sel = [h for h in r['found'] if h['allowed'] in ('NO', 'cond')]
        if not sel:
            continue
        any_ = True
        m_ = r['marker']
        L += [f"### {m_['id']} {m_['label']} — {m_['meaning']}", '']
        for h in sel[:40]:
            L.append(f"- **{h['allowed']}** `{h['file']}:{h['line']}` ({h['place']}, 서버 {'/'.join(h['servers'])}, {h['time']} {h['time_kind']}"
                     f"{', ' + h['sim'][:40] if h['sim'] else ''}){' — ' + h['note'] if h.get('note') else ''}: …{h['snippet'][:220]}…")
        if len(sel) > 40:
            L.append(f'- … 그 밖 {len(sel) - 40}줄은 markers.json')
        L.append('')
    if not any_:
        L.append('허용 밖·조건부 없음.')
    L += ['', '## 다음 할 일', '',
          '- NO 줄마다: 그 사람의 events·일지에서 어떻게 알았나(물어서/건네받음/에이전트) → 서버 버전 기록·감사 기록·읽기 기록으로 경로(`story-questions.md` Q1).',
          '- 서버 안의 page·DB·댓글은 `--exports <서버 내보내기 폴더>`로 다시 돌려야 잡힌다(첫 폴더 이름 = 서버 id).']
    open(os.path.join(out, 'markers.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print(f'markers: 훑은 줄 {nlines}, 표지값 {len(M)}개')
    for r in res:
        if r['hits']:
            print(f"  {r['marker']['id']:5} {r['marker']['label'][:40]:40} 찾음 {r['hits']:3}  NO {r['outside']:3}  조건부 {r['cond']:3}")
    print('→', os.path.join(out, 'markers.md'))


if __name__ == '__main__':
    main()
