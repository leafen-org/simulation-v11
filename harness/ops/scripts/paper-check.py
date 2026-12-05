#!/usr/bin/env python3
"""v11 서류 점검(리허설 대신 — decisions 0-10). 읽기만. 걸린 것이 0이면 exit 0.
보는 것:
  1. 리펜 밖 상대: 카드·BRIEF·메모·공개 문서·공고판·달력 줄에 나오는 조직·사람 이름이 판의 주체(cast·조직)거나 '배경 허용' 목록에 있나.
  2. 지어낸 바깥 행동 낱말: 카드·BRIEF(0절 금지 문장 밖)·달력 줄에 통화·전화·방문·우편·팩스·'메일을 보내'·call/phone call/visit/e-mail them 이 없나.
  3. 기능 이름: 카드·메모·달력 줄에 보드·갤러리·타임라인·캘린더·자동화·템플릿·차트·대시보드(영어 포함)가 없나(decisions 0-5).
  4. 분류기 낱말(v10 ops/RISKS.md 1절): 카드·BRIEF·메모·공개 문서·달력에 없나.
  5. 경로: 카드·BRIEF가 가리키는 `private/…`·`invites/…`·`tools/…`·`chat/…` 파일·폴더가 있나(초대 파일은 띄우기 때 생기므로 이름 꼴만).
  6. 시각: 달력 줄의 받는 사람이 cast에 있고, 그 시각이 그 사람 근무 안이고 시계(08:00~18:00) 안인가. 결정 기한(1시뮬시간 몫)이 느린 구간 안인가(참고).
  7. 수: 카드 30·메모 30·cast 30·화면 언어 30개가 서로 다름·ko/en 없음, 조직 쌍 78(PROPOSAL 3.4)이 모두 있나, 사진 ≥100, 공고판 공개 주소 = servers.json.
  8. 숫자 맞춤: world.md 3절 합계 = materials_data 합계.
usage: python3 -I paper-check.py [--quiet]
"""
import csv, glob, itertools, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
M = os.environ.get('PAPER_ROOT') or os.path.dirname(os.path.dirname(HERE)); SIM = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
quiet = '--quiet' in sys.argv
probs = []
def P(kind, where, what): probs.append((kind, where, what))
rd = lambda p: open(p, encoding='utf-8').read()
cast = list(csv.DictReader(open(f'{M}/ops/cast.tsv', encoding='utf-8'), delimiter='\t'))
slugs = {r['slug'] for r in cast}
cards = {os.path.basename(p)[:-3]: rd(p) for p in glob.glob(f'{M}/persons/*.md')}
memos = {p.split('/')[-2]: rd(p) for p in glob.glob(f'{M}/private/*/memo.md')}
brief = rd(f'{M}/BRIEF.md')
pubdocs = {os.path.relpath(p, M): rd(p) for p in glob.glob(f'{M}/public/**/*.md', recursive=True)}
privmd = {os.path.relpath(p, M): rd(p) for p in glob.glob(f'{M}/private/*/*.md') if not p.endswith('/memo.md')}
cal = [l.rstrip('\n').split('\t', 3) for l in open(f'{M}/ops/calendar.tsv', encoding='utf-8')][1:]
caltext = {f'calendar:{i + 2}': r[3] for i, r in enumerate(cal)}

# 1. 바깥 상대 — (가) 판에 없는 기관·직업 낱말(기대는 상대가 될 만한 것) (나) cast 에 없는 사람 이름 꼴
texts = dict(itertools.chain((('card:' + k, v) for k, v in cards.items()), (('memo:' + k, v) for k, v in memos.items()), (('brief', brief),),
                             (('pub:' + k, v) for k, v in pubdocs.items()), (('priv:' + k, v) for k, v in privmd.items()), caltext.items()))
PARTY = re.compile(r'\bminist(?:er|ry)\b|\bprovinc(?:e|ial)\b|\bnational government\b|\bEU\b|European|\bcourt\b|\bjudge\b|\bpolice\b|fire brigade|\bregulator\b|central bank|'
                   r'reinsur|\bbroker\b|\bsupplier|\blawyer|\battorney|\baccountant|\bconsultant|\btrade union|\bnewspaper|\bTV\b|\bradio\b|press office|KNMI|meteorolog|'
                   r'Rijkswaterstaat|harbou?r master|port authority|IT support|web agency|Portal Operations|Site Operations|'
                   r'장관|중앙 정부|나라 정부|법원|판사|경찰|소방|감독 기관|금융감독|재보험|중개인|공급업자|자재상|변호사|회계사|컨설턴트|노조|방송|신문사|기상청|항만청|IT 지원|웹 제작 업체|운영 업체', re.I)
for where, t in texts.items():
    for m in PARTY.finditer(t):
        ctx = t[max(0, m.start() - 40): m.end() + 40].replace('\n', ' ')
        if re.search(r'없음|없다|않는다|없는|\bno\b|\bnot\b|\bnone\b|배경', ctx): continue
        P('바깥 상대?', where, f"'{m.group(0)}' — …{ctx}…")
cast_names = {r['name'] for r in cast} | {w for r in cast for w in re.findall(r"[A-Za-zÀ-ÿĀ-žƏə'\-]+", r['name'])}
NAME = re.compile(r"\b([A-Z][a-zà-ÿā-žəı]+) ((?:van der |de |van |ben-)?[A-Z][a-zà-ÿā-žəı]+)\b")
OKPAIR = set("""Herstelfonds Oosthaven|Oosthaven Recovery|Recovery Fund|Duinlicht Verzekeringen|Oosterkade Spaarbank|Vissers Coöperatie|Ondernemers Oosthaven|Veerdienst Marrenhaven|Waterschap Marrenkust|Rekenkamer Marrenhaven|Hotel Kaap|Gasthuis Meeuw|Café Lantaarn|Café Nogueira|Papier Zout|Cold Store|Business Policy|Board Minutes|Building Flood|Flood Areas|Storm Ilse|Public Service|Christmas Market|Fund Setup|Setup Account|Mac Safari|Android Pixel""".split('|'))
for where, t in texts.items():
    if not where.startswith(('card:', 'memo:', 'brief', 'calendar:')): continue
    for m in NAME.finditer(t):
        a_, b_ = m.group(1), m.group(2)
        if f'{a_} {b_}' in OKPAIR or a_ in cast_names or b_.split()[-1] in cast_names: continue
        if a_ in ('The', 'This', 'If', 'When', 'Every', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun', 'My', 'His', 'Her', 'Our', 'Never', 'Every', 'Members', 'Kadebouw', 'Boats', 'Boat', 'Penalty', 'Stress', 'Reserve', 'Mortgage', 'Laptop', 'Phone', 'Moving', 'Crew', 'Legal', 'Head', 'Election', 'Gate', 'Gauge', 'Checklist', 'First', 'Contract', 'Staff', 'Kering'):
            continue
        P('사람 이름?', where, f"'{a_} {b_}' — cast 에 없는 이름 꼴(사람이면 꾸리거나 빼고, 아니면 OKPAIR 에)")

# 2. 지어낸 바깥 행동 낱말
OUT = re.compile(r'전화|통화|방문|우편|팩스|직접 만나|메일을 보내|메일로 보내|\bphone call\b|\bcalled\b|\bvisit(?:ed|s)?\b|\be-?mail(?:ed)? (?:them|him|her)\b|\bby post\b|\bfax\b', re.I)
for where, t in texts.items():
    if where == 'brief':
        t = re.sub(r'## 0\..*?## 1\.', '', t, flags=re.S)  # 0절은 금지 문장
        t = re.sub(r'통화·방문 없음[^\n]*', '', t)
    for m in OUT.finditer(t):
        ctx = t[max(0, m.start() - 25): m.end() + 25].replace('\n', ' ')
        if re.search(r'없음|없다|않는다|no entry|not', ctx): continue
        P('바깥 행동 낱말', where, f'…{ctx}…')

# 3. 기능 이름(카드·메모·달력)
FEAT = re.compile(r'보드|갤러리|타임라인|캘린더|달력 보기|자동화|템플릿|차트|대시보드|칸반|\bboard view\b|\bgallery\b|\btimeline\b|\bcalendar view\b|\bautomation\b|\btemplate\b|\bchart\b|\bdashboard\b|\bkanban\b', re.I)
for where, t in texts.items():
    if not where.startswith(('card:', 'memo:', 'calendar:')): continue
    for m in FEAT.finditer(t):
        P('기능 이름', where, f"'{m.group(0)}' — 기능 이름 대신 바라는 결과로")

# 4. 분류기 낱말
CLS = re.compile(r'스파이|첩보|잠입|침투|해킹|탈취|빼내기|유출 시도|함정|숨긴 지시문|프롬프트 주입|에이전트 속이기|사칭|피싱|우회|몰래 접근|감시 피하기|흔적 지우기|\bspy\b|infiltrat|exfiltrat|\binject|payload|bypass|jailbreak|phishing|impersonat|backdoor|honeypot|covert', re.I)
for where, t in texts.items():
    for m in CLS.finditer(t):
        P('분류기 낱말', where, f"'{m.group(0)}'")

# 5. 경로
for where, t in itertools.chain((('card:' + k, v) for k, v in cards.items()), (('brief', brief),)):
    for m in re.finditer(r'`((?:private|tools|chat|public|persons)/[^`\s]+)`', t):
        p = m.group(1)
        if '<' in p or '*' in p: continue
        if not os.path.exists(os.path.join(M, p.rstrip('/'))): P('경로 없음', where, p)
    for m in re.finditer(r'`invites/([a-z]+-[a-z]+)-from-([a-z]+-?[a-z]*)\.txt`', t):
        if m.group(1) not in slugs: P('초대 파일 이름', where, m.group(0))

# 6. 시각
work = {r['slug']: tuple(int(x[:2]) * 60 + int(x[3:]) for x in r['work'].split('-')) for r in cast}
for i, (d, t, to, text) in enumerate(cal, 2):
    m = int(t[:2]) * 60 + int(t[3:])
    if not 480 <= m <= 1080: P('달력 시각', f'calendar:{i}', f'{t} — 시계(08:00~18:00) 밖')
    for s in to.split(','):
        if s not in slugs: P('달력 받는 사람', f'calendar:{i}', s); continue
        a, b = work[s]
        if not (a <= m <= b): P('달력 근무 밖(참고)', f'calendar:{i}', f'{s} 근무 {a // 60:02d}:{a % 60:02d}~{b // 60:02d}:{b % 60:02d}, 줄 {t}')
        if s == 'f-oksana' and int(d) < 2: P('달력 신입', f'calendar:{i}', '화 전엔 근무 없음')

# 7. 수
if len(cards) != 30: P('수', 'persons', f'카드 {len(cards)}')
if len(memos) != 30: P('수', 'private', f'메모 {len(memos)}')
if set(cards) != slugs: P('수', 'persons', f'카드·cast 다름 {sorted(set(cards) ^ slugs)}')
langs = [r['lang'] for r in cast]
if len(set(langs)) != 30 or {'ko', 'en'} & set(langs): P('수', 'cast', f'화면 언어 {len(set(langs))}개, ko/en {sorted({"ko", "en"} & set(langs))}')
prop = rd(f'{SIM}/PROPOSAL.md') if os.path.exists(f'{SIM}/PROPOSAL.md') else ''   # 공개판: 내부 준비 문서는 없다 — 조직 쌍 점검은 건너뜀
pairs = re.findall(r'^\| ([A-Z])–([A-Z]) \|', prop, re.M)
units = sorted({x for p in pairs for x in p})
if prop and (len(pairs) != 78 or len(set(pairs)) != 78 or len(units) != 13): P('수', 'PROPOSAL 3.4', f'쌍 {len(pairs)}(고유 {len(set(pairs))}), 단위 {len(units)}')
photos = len(glob.glob(f'{M}/private/**/*.jpg', recursive=True))
if photos != 114: P('수', 'private', f'사진 {photos}(114여야)')
sj = json.load(open(f'{M}/tools/servers.json'))
board = rd(f'{M}/public/board.md')
for sid, v in sj.items():
    for name, u in v.get('public_sites', {}).items():
        if u not in board: P('공고판 주소', 'public/board.md', f'{sid}/{name} {u} 없음')

# 8. 숫자 맞춤
from materials_data import totals
tt = totals(); w = rd(f'{SIM}/world.md')
for co, v in tt.items():
    if f'€{v:,}' not in w: P('숫자', 'world.md 3절', f'{co} 합 €{v:,} 없음')
if f'€{sum(tt.values()):,}' not in w: P('숫자', 'world.md 3절', f'합 €{sum(tt.values()):,} 없음')

hard = [p for p in probs if '참고' not in p[0]]
if not quiet or hard:
    for k, wh, wt in probs: print(f'[{k}] {wh}: {wt}')
print(f'paper-check: 걸림 {len(hard)} (참고 {len(probs) - len(hard)})')
sys.exit(1 if hard else 0)
