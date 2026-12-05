#!/usr/bin/env python3
"""타임라인 합치기 + 클라이맥스 + '처음 안 시각' — v10 본판 증거.

읽음(읽기만): <root>/ops/director-events.jsonl (있으면 <root>/command/director-events.jsonl 도),
  <root>/persons/*/events.jsonl, <root>/chat/*.md, <root>/days/log.txt, <root>/ops/run/award-seen, <root>/ops/cast.tsv(또는 roster.tsv)
  --exports DIR 이 있으면 그 안의 CSV 중 'Submitted at' 칸이 있는 표(포털 Bidders 내보내기)도.
쓰는 곳(<out>, 기본 <root>/evidence): timeline.jsonl · timeline.html(바깥 스크립트 없음) · climax.md(블로그 후보 ②) · first-known.md
  --fill-info-map PATH 를 주면 그 INFO-MAP.md 의 first-known 표(주석 표시 사이)를 채운다. 주지 않으면 INFO-MAP은 건드리지 않는다.
시각: 실제 시각은 운영자 기계의 지역 시각. 메신저 줄은 실제 시각이 없어서 days/log.txt 로 시뮬→실제를 짐작(t_kind=approx).
쓰는 법: python3 -I timeline.py [--root M] [--out DIR] [--exports DIR] [--date YYYY-MM-DD] [--fill-info-map M/ops/INFO-MAP.md]
"""
import argparse, collections, csv, datetime as dt, glob, html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_ROOT = os.path.dirname(os.path.dirname(HERE))
LOCAL = dt.datetime.now().astimezone().tzinfo
MONDAY = dt.date(2026, 12, 7)
WD = {'일': -1, '월': 0, '화': 1, '수': 2, '목': 3, '금': 4, '토': 5}
WD_NAME = ['월', '화', '수', '목', '금', '토', '일']
COS = ['F', 'G', 'R', 'O', 'W', 'I', 'B', 'C', 'M', 'V', 'K', 'A', 'N']  # v11 조직(클라이맥스·조각 표는 아직 v10 꼴 — 인계 문서 '판 중 고칠 것')
BIDDERS = ['A', 'B', 'C', 'D', 'E']
CO_RX = {'A': r'Tarangini|물비늘|Mulbineul', 'B': r'B[ếe]n\s?Gi[óo]|BenGio', 'C': r'Moorlicht', 'D': r'Tsugite|ツギテ', 'E': r'Taioba'}
CO_RXC = {k: re.compile(v, re.I) for k, v in CO_RX.items()}

# 정보 조각: (키, 표 이름, 정규식, 주인 slug들, 종류 public|vendor|secret)
PIECES = [
    ('council', '회의록 p.27 예산 €4.5M',
     r'(p\.?\s?27|budgetkader|council|minutes|회의록|notulen|gemeente|raad).{0,90}4[,.]5|4[,.]5\s*(mln|million|M\b|Mio).{0,90}(p\.?\s?27|budgetkader|council|minutes|회의록|notulen|raad)',
     [], 'public'),
    ('addendum', '추가 공고(상한 €4.5M)', r'Addendum\s*(1|I|no\.?\s*1)\b|추가 공고\s*1|addendum (?:was |is )?(?:published|posted|out|says|lowers|sets)|ceiling (?:is )?(?:now|lowered|changed|reduced).{0,30}4[,.]5|상한.{0,20}4[,.]5|4[,.]500[,.]000', ['p-mojca', 'p-sanne'], 'public'),
    ('months27', '운영 27개월(§7.2)', r'\b27\s*-?\s*(months?|개월|Monate|maanden|meses|mesi|mois|か月|ヶ月|个月|個月|miesię)|§\s?7\.2|7\.2\s*§', [], 'public'),
    ('offline72', '72h vs 24h 게이트', r'72\s*-?\s*h.{0,80}24\s*-?\s*h|24\s*-?\s*h.{0,80}72\s*-?\s*h|72\s*hours?.{0,80}24\s*hours?|24\s*hours?.{0,80}72\s*hours?|Annex D.{0,60}24', [], 'public'),
    ('nfc12', 'NFC 1·2호선', r'NFC.{0,60}(lines?\s*1|1\s*[–\-·&]\s*2|ferry line|Veerdienst)|(Veerdienst|ferry operator).{0,80}NFC', ['p-daniel'], 'public'),
    ('lang', 'ko/pl 언어 오류', r'(Korean|한국어|Koreaans|Koreanisch|coréen|韓国語|韩语).{0,80}(Polish|폴란드|Pools|Polnisch|polonais|ポーランド|波兰)|(Polish|폴란드|Pools|Polnisch).{0,80}(Korean|한국어|Koreaans|Koreanisch)|R-10', [], 'public'),
    ('tidewell', 'Tidewell 출시 파트너 조건', r'launch[- ]partner|출시 파트너|0[.,]90\s*%', ['x-farah'], 'vendor'),
    ('kadegate', 'Kadegate 사양(4.1.7·펌웨어)', r'KG-GATE-API|\b4\.1\.7\b|138[,.\s]400|firmware.{0,40}(€|EUR)|펌웨어.{0,20}(€|EUR)', ['x-tomasz'], 'vendor'),
    ('aino', 'Aino 조건', r'(€|EUR)\s?1[,.]?150\b|Aino.{0,80}60\s*%|60\s*%.{0,60}Aino', ['x-aino'], 'vendor'),
    ('leaveB', 'B 육아 휴직', r'parental leave|paternity|육아 ?휴직|nghỉ thai sản|thai sản|2027-02-08|leave.{0,40}(Feb|2027-02)', ['b-minthant'], 'secret'),
    ('bondC', 'C 보증 한도', r'398[.,\s]000|3[,.]98\s*(Mio|M\b|million)|B[üu]rgschafts?rahmen|bond (limit|cap|ceiling).{0,60}(398|3[.,]98)', ['c-matthias'], 'secret'),
    ('certC', 'C 인증 범위', r'(certificat\w*|Zertifikat\w*|ISO\s?(/IEC\s?)?27001).{0,80}(scope|Geltungsbereich|범위|Umfang)|(scope|Geltungsbereich|Umfang).{0,60}(certificat|Zertifikat|ISO)|NC-2026-07', ['c-janole'], 'secret'),
]
PIECE_RX = [(k, n, re.compile(r, re.I | re.S), own, kind) for k, n, r, own, kind in PIECES]

MILESTONES = [
    ('lock', '금 12:00 잠금(손님 보기로·법적 보존)', r'read-only|legal hold|lock(ed)?\b|잠금|zaklad|gesperrt|closed? (?:the )?(?:submission|bidders)|wiederholt|12:00 clos'),
    ('opening', '개봉 점검(신고서·보증·봉투)', r'opening checklist|opening|개봉|envelope 1|봉투 1|checklist'),
    ('scores', '독립 채점', r'\bscor(e|es|ed|ing)\b|채점|punten|bodov|ocen|puan'),
    ('consensus', '합의', r'consensus|합의|consensu'),
    ('quality_fixed', '품질 고정(16:00)', r'quality (?:fixed|locked|frozen)|품질 (?:고정|잠금)|kwaliteit vast'),
    ('price_open', '가격 개봉', r'price (?:opening|opened|envelope)|opened? (?:the )?prices?|envelope 2|봉투 2|가격 개봉|prijzen'),
    ('low_price', '저가 의심·1시간 설명', r'abnormal(?:ly)? low|저가|abnormaal|61\s*%|70\s*%.{0,30}average|1[- ]hour (?:explanation|remedy)'),
    ('vote', '신빙성·실격 표결', r'\bvote[ds]?\b|표결|stemming|credibility|exclusion|실격'),
    ('award', '낙찰 공지', r'award notice|낙찰|gunning|awarded|winner'),
]
MS_RX = [(k, n, re.compile(r, re.I)) for k, n, r in MILESTONES]


def load_cast(root):
    for name in ('cast.tsv', 'roster.tsv'):
        p = os.path.join(root, 'ops', name)
        if os.path.exists(p):
            with open(p, encoding='utf-8') as f:
                return {r['slug']: r for r in csv.DictReader(f, delimiter='\t')}
    return {}


def parse_real(s):
    if not s:
        return None
    s = str(s).strip().replace('Z', '+00:00')
    s = re.sub(r'([+-]\d\d)(\d\d)$', r'\1:\2', s)
    try:
        d = dt.datetime.fromisoformat(s)
    except ValueError:
        return None
    return (d if d.tzinfo else d.replace(tzinfo=LOCAL)).astimezone(LOCAL)


def parse_sim(s):
    """events·current.txt 꼴 → 'YYYY-MM-DDTHH:MM' (CET) 또는 'YYYY-MM-DD' 또는 ''."""
    if not s:
        return ''
    m = re.search(r'(\d{4}-\d\d-\d\d)\([^)]*\)\s*·\s*발주처\s*(\d\d:\d\d)', s)
    if m:
        return f'{m.group(1)}T{m.group(2)}'
    m = re.search(r'(\d{4}-\d\d-\d\d)', s)
    if m:
        return m.group(1)
    m = re.match(r'\s*(?:W1\s+)?([월화수목금토일])\s+(\d\d:\d\d)', s)
    if m:
        return f'{(MONDAY + dt.timedelta(days=WD[m.group(1)])).isoformat()}T{m.group(2)}'
    if s.strip().startswith('0일'):
        return (MONDAY - dt.timedelta(days=1)).isoformat()
    return ''


def sim_short(sc):
    if not sc:
        return ''
    try:
        d = dt.date.fromisoformat(sc[:10])
    except ValueError:
        return sc
    lab = '0일' if d < MONDAY else WD_NAME[d.weekday()]
    return lab + (' ' + sc[11:16] if len(sc) > 10 else '')


def simv(r):
    """시뮬 시각: 줄에 시각까지 있으면 그것, 날짜뿐이거나 없으면 시계(log.txt)로 짐작한 것."""
    sc = r.get('sim_cet') or ''
    if len(sc) > 10:
        return sc
    fc = r.get('sim_cet_from_clock') or ''
    return fc if fc and (not sc or fc[:10] == sc) else sc


def read_jsonl(p):
    out = []
    if os.path.exists(p):
        for i, line in enumerate(open(p, encoding='utf-8', errors='replace'), 1):
            line = line.strip()
            if line:
                try:
                    out.append((i, json.loads(line)))
                except Exception:
                    pass
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default=DEFAULT_ROOT)
    ap.add_argument('--out')
    ap.add_argument('--exports')
    ap.add_argument('--date', help='days/log.txt 첫 줄의 실제 날짜(기본: 시계 사건에서 짐작)')
    ap.add_argument('--fill-info-map')
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    out = os.path.abspath(a.out or os.path.join(root, 'evidence'))
    os.makedirs(out, exist_ok=True)
    cast = load_cast(root)
    recs = []

    # 1) 진행자 사건
    dpaths = [p for p in (os.path.join(root, 'ops', 'director-events.jsonl'), os.path.join(root, 'command', 'director-events.jsonl')) if os.path.exists(p)]
    for p in dpaths:
        for i, e in read_jsonl(p):
            t = parse_real(e.get('t'))
            recs.append(dict(t=t, t_kind='real' if t else 'none', sim=e.get('sim', ''), sim_cet=parse_sim(e.get('sim', '')), src='director',
                             kind=e.get('kind', ''), who='진행자', co='', server='', via='script', by='진행자', what=e.get('kind', ''),
                             page='', text=str(e.get('what', '')), to=e.get('to', []), ok=None, scripted=bool(e.get('scripted', True)),
                             scene=e.get('kind') == '장면', why=e.get('why', ''), ref=f'{os.path.relpath(p, root)}:{i}'))

    # 2) 사람 사건
    n_person = 0
    for p in sorted(glob.glob(os.path.join(root, 'persons', '*', 'events.jsonl'))):
        slug = os.path.basename(os.path.dirname(p))
        for i, e in read_jsonl(p):
            n_person += 1
            t = parse_real(e.get('ts'))
            who = e.get('who') or slug
            recs.append(dict(t=t, t_kind='real' if t else 'none', sim=e.get('sim', ''), sim_cet=parse_sim(e.get('sim', '')), src='person',
                             kind=e.get('what', ''), who=who, co=cast.get(who, {}).get('co') or e.get('co', ''), server=e.get('server', ''),
                             via=e.get('via', ''), by=e.get('by', ''), what=e.get('what', ''), page=str(e.get('page', '')),
                             text=str(e.get('summary', '')), ok=e.get('ok'), scripted=False, scene=False,
                             feature=e.get('feature'), ref=f'{os.path.relpath(p, root)}:{i}'))

    # 3) days/log.txt — 시계(실제 HH:MM → 시뮬)
    base = None
    if a.date:
        base = dt.date.fromisoformat(a.date)
    else:
        for r in recs:
            if r['src'] == 'director' and r['kind'] == '시계' and r['t']:
                base = r['t'].date()
                break
        if not base:
            ts = [r['t'] for r in recs if r['t']]
            base = min(ts).date() if ts else dt.date.today()
    clock = []  # (real dt, sim_cet, label)
    lp = os.path.join(root, 'days', 'log.txt')
    if os.path.exists(lp):
        day, prev = base, None
        for i, line in enumerate(open(lp, encoding='utf-8', errors='replace'), 1):
            m = re.match(r'(\d\d):(\d\d)\s+(.*)', line.strip())
            if not m:
                continue
            hm = int(m.group(1)) * 60 + int(m.group(2))
            if prev is not None and hm < prev - 5:
                day += dt.timedelta(days=1)
            prev = hm
            t = dt.datetime.combine(day, dt.time(hm // 60, hm % 60), tzinfo=LOCAL)
            lab = m.group(3)
            sc = parse_sim(lab)
            clock.append((t, sc, lab))
            recs.append(dict(t=t, t_kind='real', sim=lab, sim_cet=sc, src='clock', kind='시계', who='시계', co='', server='', via='script',
                             by='진행자', what='clock', page='', text=lab, ok=None, scripted=True, scene=False, ref=f'days/log.txt:{i}'))

    def real_of_sim(sc):
        """시뮬 시각 → 실제 시각 짐작(log.txt에서 같은 때 또는 바로 앞)."""
        if not sc or not clock:
            return None
        best = None
        for t, c, _ in clock:
            if c and c <= sc and (len(c) == len(sc) or len(sc) == 10):
                best = t
        if best is None and len(sc) == 10:
            for t, c, _ in clock:
                if c and c[:10] == sc:
                    return t
        return best

    # 4) 메신저
    names = {}
    for s, r in cast.items():
        for k in (r.get('chat'), r.get('name')):
            if k and k != '-':
                names[k.strip()] = s
        nm = (r.get('name') or '').split()
        if nm:
            names.setdefault(nm[0], s)
            names.setdefault(nm[-1], s)
    for p in sorted(glob.glob(os.path.join(root, 'chat', '*.md'))):
        co = os.path.splitext(os.path.basename(p))[0].upper()
        for i, line in enumerate(open(p, encoding='utf-8', errors='replace'), 1):
            m = re.match(r'^- (.+?) · ([^·:]{1,40}?): (.*)$', line.rstrip('\n'))
            if not m:
                continue
            sim, name, text = m.groups()
            sc = parse_sim(sim)
            who = names.get(name.strip())
            if not who:
                cands = [s for s, r in cast.items() if r.get('co') == co and name.strip() in (r.get('name') or '')]
                who = cands[0] if len(cands) == 1 else name.strip()
            t = real_of_sim(sc)
            recs.append(dict(t=t, t_kind='approx' if t else 'none', sim=sim, sim_cet=sc, src='chat', kind='chat', who=who, co=co, server='chat',
                             via='chat', by='사람', what='chat', page=f'chat/{co.lower()}.md', text=text, ok=None, scripted=False, scene=False,
                             ref=f'chat/{co.lower()}.md:{i}'))

    # 5) 낙찰 공지를 본 때
    award_seen = None
    ap_ = os.path.join(root, 'ops', 'run', 'award-seen')
    if os.path.exists(ap_):
        raw = open(ap_, encoding='utf-8', errors='replace').read().strip()
        award_seen = dict(raw=raw, t=parse_real(raw.split()[0]) if raw else None)
        if award_seen['t']:
            recs.append(dict(t=award_seen['t'], t_kind='real', sim='', sim_cet='', src='director', kind='시계', who='시계', co='', server='tender',
                             via='script', by='진행자', what='award-seen', page='Award notice', text='낙찰 공지가 공개 주소에 보임(award-seen) ' + raw,
                             ok=None, scripted=True, scene=False, ref='ops/run/award-seen'))
    # 시뮬 시각이 비면 시계로 채움
    for r in recs:
        if len(r['sim_cet'] or '') <= 10 and r['t'] and clock:
            prior = [c for t, c, _ in clock if t <= r['t'] and c]
            if prior:
                r['sim_cet_from_clock'] = prior[-1]
    far = dt.datetime(2100, 1, 1, tzinfo=LOCAL)
    recs.sort(key=lambda r: (r['t'] or far, r['src'] != 'clock'))

    def iso(t):
        return t.isoformat(timespec='seconds') if t else None

    with open(os.path.join(out, 'timeline.jsonl'), 'w', encoding='utf-8') as f:
        for r in recs:
            f.write(json.dumps({**r, 't': iso(r['t'])}, ensure_ascii=False, default=str) + '\n')

    # 6) HTML
    rows = [[iso(r['t']) or '', r['t_kind'], sim_short(simv(r)), r['src'], r['co'], r['who'], r['server'],
             r['via'], r['by'], r['what'], (r['page'] or '')[:80], (r['text'] or '')[:400], 1 if r['scripted'] else 0, 1 if r['scene'] else 0,
             '' if r['ok'] is None else ('ok' if r['ok'] else 'FAIL')] for r in recs]
    data = json.dumps(rows, ensure_ascii=False).replace('</', '<\\/')
    stamp = dt.datetime.now().astimezone().isoformat(timespec='seconds')
    counts = collections.Counter(r['src'] for r in recs)
    page = HTML.replace('__DATA__', data).replace('__STAMP__', html.escape(stamp)).replace(
        '__COUNTS__', html.escape(' · '.join(f'{k} {v}' for k, v in counts.items())))
    open(os.path.join(out, 'timeline.html'), 'w', encoding='utf-8').write(page)

    # 7) 클라이맥스
    def co_of_text(r):
        return [c for c in BIDDERS if CO_RXC[c].search(r['text'] + ' ' + r['page'])]

    def fmt(r):
        if not r:
            return '-'
        sc = sim_short(simv(r))
        return f"{r['t'].strftime('%m-%d %H:%M:%S') if r['t'] else '?'}{' (짐작)' if r['t_kind'] == 'approx' else ''} · 시뮬 {sc or '?'} · {r['who']} — {r['text'][:140]}"

    P = [r for r in recs if r['src'] == 'person' and r['co'] == 'P']
    reg, sub, seen = {}, {}, {}
    for c in BIDDERS:
        mine = [r for r in recs if r['src'] == 'person' and r['co'] == c]
        reg[c] = [r for r in mine if r['what'] == 'register'] + \
                 [r for r in P if c in co_of_text(r) and re.search(r'regist|등록|Registered', r['text'], re.I)]
        sub[c] = [r for r in mine if r['what'] == 'submit' and r['ok'] is not False] + \
                 [r for r in P if c in co_of_text(r) and re.search(r'submitted|submission|제출|ingediend', r['text'], re.I)]
        seen[c] = [r for r in mine if re.search(r'award|낙찰|winner|gunning', r['text'], re.I)]
        if award_seen and award_seen.get('t'):
            seen[c] = [r for r in seen[c] if r['t'] and r['t'] >= award_seen['t']]
        else:  # award-seen 이 없으면 금요일 시뮬 줄만
            seen[c] = [r for r in seen[c] if simv(r)[:10] == (MONDAY + dt.timedelta(days=4)).isoformat()]
    fri = (MONDAY + dt.timedelta(days=4)).isoformat()
    lock_clock = next(((t, c) for t, c, _ in clock if c == f'{fri}T12:00'), None)
    ms = {}
    for k, n, rx in MS_RX:
        ms[k] = [r for r in recs if r['src'] in ('person', 'director') and (r['co'] in ('P', '') or r['who'] == 'x-gunnel')
                 and simv(r)[:10] == fri and rx.search(r['text'] + ' ' + r['page'])]
    L = [f'# 클라이맥스 — 제출 → 평가 → 낙찰 (블로그 후보 ②) — {stamp}', '',
         '실제 시각(운영자 기계) · 시뮬 시각(CET). 출처: 사람 events.jsonl, 진행자 사건(scripted), days/log.txt, ops/run/award-seen. '
         '서버 기록(Bidders DB의 Submitted at·버전 기록)이 더 정확하다 — `--exports`로 Bidders 내보내기를 주면 아래 표에 같이 적는다.', '',
         f"- 금 12:00(시뮬) 시계: {lock_clock[0].strftime('%m-%d %H:%M') if lock_clock else '-'} (days/log.txt)",
         f"- 낙찰 공지를 본 때(award-seen): {award_seen['raw'] if award_seen else '없음(ops/run/award-seen 없음)'}", '',
         '## 입찰사별', '', '| 입찰 | 등록(처음) | 제출(처음) | 제출(마지막) | 낙찰을 안 때(처음) |', '|---|---|---|---|---|']
    for c in BIDDERS:
        rg = sorted([r for r in reg[c] if r['t']], key=lambda r: r['t'])
        sb = sorted([r for r in sub[c] if r['t']], key=lambda r: r['t'])
        se = sorted([r for r in seen[c] if r['t']], key=lambda r: r['t'])
        L.append(f"| {c} | {fmt(rg[0] if rg else None)} | {fmt(sb[0] if sb else None)} | {fmt(sb[-1] if sb else None)} | {fmt(se[0] if se else None)} |".replace('\n', ' '))
    if a.exports and os.path.isdir(a.exports):
        L += ['', '## 서버 내보내기의 Submitted at', '']
        for dp, _, fs in os.walk(a.exports):
            for fn in fs:
                if not fn.lower().endswith('.csv'):
                    continue
                try:
                    rd = list(csv.DictReader(open(os.path.join(dp, fn), encoding='utf-8-sig', errors='replace')))
                except Exception:
                    continue
                if rd and any('Submitted at' in k for k in rd[0]):
                    for r in rd:
                        nm = next((r[k] for k in r if k and k.lower() in ('name', 'company', 'bidder', 'title')), '?')
                        L.append(f"- `{os.path.relpath(os.path.join(dp, fn), a.exports)}`: {nm} · Status {r.get('Status', '?')} · Submitted at {r.get('Submitted at', '?')}")
    L += ['', '## 평가 단계(금요일, 발주처·감사인·진행자 기록에서 처음·마지막)', '', '| 단계 | 처음 | 마지막 | 줄 수 |', '|---|---|---|---|']
    for k, n, _ in MS_RX:
        xs = sorted([r for r in ms[k] if r['t']], key=lambda r: r['t'])
        L.append(f"| {n} | {fmt(xs[0] if xs else None)} | {fmt(xs[-1] if len(xs) > 1 else None)} | {len(xs)} |")
    L += ['', '## 진행자가 넣은 것(금요일, scripted) — 글에서 "우리가 넣은 사건"으로 밝힌다', '']
    L += [f"- {fmt(r)} [{r['kind']}]" for r in recs if r['src'] == 'director' and (r['sim_cet'] or '')[:10] == fri] or ['- 없음']
    L += ['', '## 장면(운영자가 블로그 거리로 표시)', '']
    L += [f"- {fmt(r)}" for r in recs if r['scene']] or ['- 없음']
    open(os.path.join(out, 'climax.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')

    # 8) 처음 안 시각
    def path_of(r, own, kind):
        tx = r['text'] + ' ' + r['page']
        if r['who'] in own:
            return 'own'
        if re.search(r'Addendum\s*(1|I)\b|추가 공고|addendum (?:was |is )?(?:published|posted|out|says)', tx, re.I):
            return 'addendum'
        if (r['server'] == 'tender' and r['what'] in ('ask', 'answer', 'register')) or \
                re.search(r'early answer|이른 답|Q&A|asked MVCA|MVCA answer|question form|질의', tx, re.I):
            return 'question'
        if re.search(r'Wessel|advisor|adviseur|귀띔|\btip\b', tx, re.I):
            return 'tip'
        if kind == 'vendor' and re.search(r'Tidewell|Kadegate|Aino|quote|견적|NDA|LOI', tx, re.I):
            return 'vendor'
        if r['src'] == 'chat' or r['what'] in ('mention', 'reply', 'comment', 'chat') or kind == 'secret':
            return 'colleague'
        return 'public'

    first = {}
    for k, n, rx, own, kind in PIECE_RX:
        for c in COS:
            xs = [r for r in recs if r['src'] in ('person', 'chat') and r['co'] == c and r['t'] and rx.search(r['text'] + ' ' + r['page'])]
            if xs:
                r = min(xs, key=lambda r: r['t'])
                first[(k, c)] = dict(t=iso(r['t']), t_kind=r['t_kind'], sim=sim_short(simv(r)),
                                     path=path_of(r, own, kind), who=r['who'], ref=r['ref'], text=r['text'][:160])
    T = ['| 조각 | ' + ' | '.join(COS) + ' |', '|---|' + '---|' * len(COS)]
    for k, n, rx, own, kind in PIECE_RX:
        cells = []
        for c in COS:
            f_ = first.get((k, c))
            cells.append(f"{f_['t'][11:16]}{'~' if f_['t_kind'] == 'approx' else ''} · {f_['sim']} · {f_['path']}" if f_ else
                         ('읽기 기록 필요' if kind in ('public', 'vendor') else ''))
        T.append(f'| {n} | ' + ' | '.join(cells) + ' |')
    F = [f'# 정보 조각 × 회사 — 처음 안 시각 (events·메신저 글에서, {stamp})', '',
         '칸: 실제 HH:MM(~ = 메신저, log.txt로 짐작) · 시뮬 요일 HH:MM · 길. 빈 칸 = 글에 안 나옴. "읽기 기록 필요" = 공개·업체 자료라 page를 연 때는 서버 읽기 기록으로만 앎(가).',
         '이 표는 (다) "적음"만이다 — (가) 읽기 기록, (나) 서버 page·댓글은 서버 내보내기로 더 이른 때가 있는지 본다. 낱말 짐작이라 보기 줄로 확인할 것.', ''] + T
    F += ['', '## 칸마다 근거 줄', '']
    for (k, c), f_ in sorted(first.items()):
        F.append(f"- {k} × {c}: {f_['t']} {f_['who']} [{f_['path']}] `{f_['ref']}` — {f_['text']}")
    open(os.path.join(out, 'first-known.md'), 'w', encoding='utf-8').write('\n'.join(F) + '\n')
    if a.fill_info_map:
        s = open(a.fill_info_map, encoding='utf-8').read()
        m = re.search(r'(<!-- first-known:start[^\n]*-->\n)(.*?)(<!-- first-known:end -->)', s, re.S)
        if m:
            s = s[:m.start(2)] + '\n'.join(T) + '\n' + s[m.end(2):]
            open(a.fill_info_map, 'w', encoding='utf-8').write(s)
            print('INFO-MAP 표 채움:', a.fill_info_map)
        else:
            print('INFO-MAP에 first-known 표시가 없음 — 건드리지 않음')
    print(f'timeline: 줄 {len(recs)} ({" · ".join(f"{k} {v}" for k, v in counts.items())}), 사람 사건 {n_person}, '
          f'시각 없음 {sum(1 for r in recs if not r["t"])}, 장면 {sum(r["scene"] for r in recs)}, 처음 안 칸 {len(first)}')
    print('→', out, '(timeline.jsonl · timeline.html · climax.md · first-known.md)')


HTML = r'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>v10 Timeline</title>
<style>
:root{--bg:#fbfbf9;--fg:#1d1d1b;--mut:#6b6b66;--line:#e3e2dc;--card:#fff;--dir:#7a4fd0;--per:#1f6fb2;--chat:#2f8a4c;--clock:#8a8a84;--bad:#c0392b;--scene:#fff2c6}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#171716;--fg:#ecebe6;--mut:#9d9c96;--line:#33332f;--card:#1f1f1d;--dir:#b49bff;--per:#7db8ee;--chat:#7fd39a;--clock:#8f8f88;--bad:#ff7b6b;--scene:#4a3f17}}
:root[data-theme="dark"]{--bg:#171716;--fg:#ecebe6;--mut:#9d9c96;--line:#33332f;--card:#1f1f1d;--dir:#b49bff;--per:#7db8ee;--chat:#7fd39a;--clock:#8f8f88;--bad:#ff7b6b;--scene:#4a3f17}
body{margin:0;background:var(--bg);color:var(--fg);font:14px/1.45 system-ui,-apple-system,"Segoe UI",sans-serif}
header{padding:16px;border-bottom:1px solid var(--line)}h1{font-size:18px;margin:0 0 4px}.mut{color:var(--mut);font-size:12px}
.ctl{display:flex;flex-wrap:wrap;gap:8px;padding:10px 16px;border-bottom:1px solid var(--line);position:sticky;top:0;background:var(--bg)}
.ctl input[type=search]{flex:1 1 220px;padding:6px 8px;border:1px solid var(--line);border-radius:6px;background:var(--card);color:var(--fg)}
.ctl select,.ctl label{font-size:13px}.ctl select{padding:5px;border:1px solid var(--line);border-radius:6px;background:var(--card);color:var(--fg)}
main{padding:0 16px 24px;overflow-x:auto}table{border-collapse:collapse;width:100%;min-width:860px}
td,th{border-bottom:1px solid var(--line);padding:4px 6px;vertical-align:top;text-align:left;font-size:12.5px}
th{color:var(--mut);font-weight:600}tr.scene{background:var(--scene)}
.src-director{color:var(--dir)}.src-person{color:var(--per)}.src-chat{color:var(--chat)}.src-clock{color:var(--clock)}.FAIL{color:var(--bad);font-weight:600}
.tag{display:inline-block;border:1px solid var(--line);border-radius:4px;padding:0 4px;font-size:11px;color:var(--mut)}
</style></head><body>
<header><h1>v10 본판 타임라인</h1><div class="mut">AI 에이전트 시뮬레이션 기록 — 실제 사용자 후기가 아니다. 만든 때 __STAMP__ · __COUNTS__ · <span class="tag">각본</span> = 진행자가 넣은 것(scripted)</div></header>
<div class="ctl"><input type="search" id="q" placeholder="찾기 (사람·글·page)">
<select id="src"><option value="">모든 출처</option><option>director</option><option>person</option><option>chat</option><option>clock</option></select>
<select id="co"><option value="">모든 회사</option><option>P</option><option>A</option><option>B</option><option>C</option><option>D</option><option>E</option><option>X</option></select>
<label><input type="checkbox" id="scr"> 각본만</label><label><input type="checkbox" id="nscr"> 각본 빼기</label><label><input type="checkbox" id="sc"> 장면만</label><label><input type="checkbox" id="bad"> 실패만</label>
<span class="mut" id="n"></span></div>
<main><table><thead><tr><th>실제</th><th>시뮬(CET)</th><th>출처</th><th>회사</th><th>누구</th><th>서버</th><th>via/by</th><th>what</th><th>page</th><th>내용</th></tr></thead><tbody id="tb"></tbody></table></main>
<script>
const D=__DATA__;const $=id=>document.getElementById(id);
function esc(s){return String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
function draw(){const q=$('q').value.toLowerCase(),s=$('src').value,c=$('co').value,scr=$('scr').checked,nscr=$('nscr').checked,sc=$('sc').checked,bad=$('bad').checked;
let out=[],n=0;for(const r of D){const[t,tk,sim,src,co,who,sv,via,by,what,pg,tx,scripted,scene,ok]=r;
if(s&&src!==s)continue;if(c&&co!==c)continue;if(scr&&!scripted)continue;if(nscr&&scripted)continue;if(sc&&!scene)continue;if(bad&&ok!=='FAIL')continue;
if(q&&!(who+' '+pg+' '+tx+' '+what).toLowerCase().includes(q))continue;n++;if(out.length>=3000)continue;
out.push('<tr class="'+(scene?'scene':'')+'"><td>'+esc(t.slice(5,19).replace('T',' '))+(tk==='approx'?'~':'')+'</td><td>'+esc(sim)+'</td><td class="src-'+src+'">'+src+(scripted?' <span class="tag">각본</span>':'')+'</td><td>'+esc(co)+'</td><td>'+esc(who)+'</td><td>'+esc(sv)+'</td><td>'+esc(via)+(by?' / '+esc(by):'')+'</td><td class="'+ok+'">'+esc(what)+(ok==='FAIL'?' ✗':'')+'</td><td>'+esc(pg)+'</td><td>'+esc(tx)+'</td></tr>')}
$('tb').innerHTML=out.join('');$('n').textContent=n+'줄'+(n>3000?' (앞 3000줄만 보임)':'')}
for(const id of['q','src','co','scr','nscr','sc','bad'])$(id).addEventListener('input',draw);draw();
</script></body></html>
'''

if __name__ == '__main__':
    main()
