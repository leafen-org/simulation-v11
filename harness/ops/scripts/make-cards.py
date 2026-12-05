#!/usr/bin/env python3
# v11 카드·메모·명단 만들기 — cast_data.py(조직·사람·서버) + card_text.py(사람마다 글) →
#   persons/<slug>.md(한국어 카드) · private/<slug>/memo.md(영어 메모) · ops/cast.tsv · ops/roster.tsv · ops/servers.tsv · tools/servers.json
# usage: python3 -I make-cards.py      (다시 돌리면 덮어씀 — 원본은 두 .py)
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from cast_data import ORGS, PEOPLE, BY, SERVERS, WALK, url, email
from card_text import C
M = os.path.dirname(os.path.dirname(HERE))
os.makedirs(f'{M}/persons', exist_ok=True)   # 새 판 폴더에선 첫 생성기가 이 폴더를 만든다(make-person-dirs.py 보다 앞)

def dev(engine, device):
    if device and device != '-':
        if 'iPhone' in device: return 'WebKit 폰(iPhone 15 흉내)'
        if 'Pixel' in device: return 'Chromium 폰(Android Pixel 7 흉내)'
        if 'iPad' in device: return 'WebKit 태블릿(iPad 흉내)'
        return f'{engine}({device})'
    return {'chromium': 'Chromium(데스크톱)', 'webkit': 'WebKit(Mac Safari)', 'firefox': 'Firefox'}[engine]

def second(s):
    if s == '-': return ''
    e, d = s.split(':')
    return f' + 둘째 기기 {dev(e, d)}(드라이버 SIM_PROFILE=2)'

WAKE = {'f-oksana': '화 09:00'}
for p in PEOPLE:
    s, c, o = p['slug'], C[p['slug']], ORGS[p['co']]
    servers = p['servers'].split(',')
    guest = ''
    if len(servers) > 1: guest = ' (손님 자리로도: ' + ', '.join(f'`{x}`' for x in servers[1:]) + ' — 초대가 오면)'
    mates = [q for q in PEOPLE if q['co'] == p['co'] and q['slug'] != s]
    L = []
    L.append(f"# {p['name']} — {o['name']} {p['role']} ({p['lang']}, 마렌하번 · Europe/Amsterdam = CET)")
    L.append(f"자리: {p['age']} · **화면 언어 `{p['lang']}`**(브라우저·리펜 화면이 이 말로 뜬다 — 다른 말로 바꾸지 않는다) · 기기 {dev(p['engine'], p['device'])}{second(p['second'])} · 서버 `{servers[0]}`{guest} · 방식 {p['method']} · 메일 {email(s)}")
    if mates:
        L.append(f"같은 조직 사람(slug — 메일은 `<slug>@{o['domain']}`): " + ' · '.join(f"{q['slug']}({q['chat']} — {q['role']})" for q in mates))
    else:
        L.append('같은 조직 사람: 없음 — 혼자인 자리다.')
    L.append(f"워크스페이스(자기 서버): {o['ws']}")
    L.append(f"배경: {c['bg']}")
    L.append('')
    L.append(f"## 조직 — {o['name']}")
    L.append(f"- 조직 논리: {o['logic']}")
    L.append(f"- 이번 주 절박함: {o['urgent']}")
    L.append(f"- 지난 상처: {o['wound']}")
    L.append('')
    L.append('## 나 — 맡은 자리(이번 주)')
    L += [f'- {d}' for d in c['duties']]
    if p['seat'] != '—': L.append(f"결정 자리: {p['seat']}")
    habit = {'물으면': '물으면 답한다(기본)', '먼저': '관련 결정이 보이면 먼저 알린다', '지킴': '물어도 까닭이 맞아야 알린다', '숨김': '마지막까지 버틴다 — 결정 자리에서만 꺼낼 수도'}[p['habit']]
    L.append(f"버릇 — 알리는 버릇 **{p['habit']}**: {habit}.")
    L += [f'버릇 — {h}' for h in c['habits']]
    L.append(f"관계: {c['rel']}")
    work = p['work'].replace('-', '~')
    start = f" · **첫 근무 {WAKE[s]}**(그 전엔 근무 없음)" if s in WAKE else ''
    L.append(f"시간: 근무 CET {work}{start} · 깨는 간격 기본 {p['wake']}초(BRIEF 4절). 정한 시각: {c['times']}")
    if c.get('night'): L.append(f"밤(근무 밖)에 에이전트에게 맡긴 일: {c['night']}")
    L.append(f"화면 언어: 리펜·브라우저가 `{p['lang']}`로 보인다. 그 말로 본 번역 문제(영어로 남은 글·잘림·자리 값 깨짐 `{{{{…}}}}`·he/ar/fa/ur 오른쪽→왼쪽 뒤집힘·날짜·숫자 꼴)는 events에 `what=i18n`으로(어디·무엇·화면 그림 있으면 경로), 어색한 말투는 `what=i18n`에 `\"suspect\":true`로 적는다 — 말투는 판단이라 '의심'으로만.")
    if o['chat']: L.append(f"조직 메신저: `chat/{o['chat']}.md` — 이 조직 사람만(BRIEF 5절). 조직 밖은 리펜으로.")
    else: L.append('조직 메신저: 없음(혼자인 자리) — 모든 연락은 리펜으로.')
    L.append('')
    L.append('## 0일 (일 12-06)')
    L += [f'- {d}' for d in c['day0']]
    if s != 'f-oksana': L.append(f'- 비밀 메모 `private/{s}/memo.md`(와 그 폴더의 파일)를 자기 서버의 **개인 page(나만 보는 page)**로 옮긴다 — 파일은 필요할 때 리펜에 올린다.')
    L.append('')
    L.append('## 목표')
    L += [f'- **{g}**' for g in c['goal']]
    L.append('')
    L.append('## 이번 주에 걸린 것(내 사정)')
    L.append(f"- {c['stake']}")
    L.append('')
    L.append('## 아는 것 · 모르는 것 · 누구에게 물을지')
    L.append(f"- 안다: {c['knows']}")
    L.append(f"- 모른다: {c['dont']}")
    L.append(f"- 물을 곳: {c['ask']}")
    L.append('')
    L.append('## 결과물')
    L.append(c['out'])
    L.append('')
    L.append('## 비밀(본인과 진행자만)')
    L.append(f"`private/{s}/memo.md`. {c['secret']}")
    open(f'{M}/persons/{s}.md', 'w').write('\n'.join(L) + '\n')
    os.makedirs(f'{M}/private/{s}', exist_ok=True)
    open(f'{M}/private/{s}/memo.md', 'w').write(f"# Private - {p['chat']} (only for me)\n\n" + c['memo'].strip() + '\n')

# cast.tsv(v10 열 그대로 + co 코드) · roster.tsv
cols = ['slug','name','chat','age','co','role','board','habit','lang','locale','tz','cet','engine','device','second','servers','work','wake','method','email']
with open(f'{M}/ops/cast.tsv', 'w') as f:
    f.write('\t'.join(cols) + '\n')
    for p in PEOPLE:
        row = dict(p, board=p['seat'], tz='Europe/Amsterdam', cet='0', email=email(p['slug']))
        f.write('\t'.join(str(row[k]) for k in cols) + '\n')
rcols = ['slug','name','co','servers','locale','tz','engine','device','second','work','wake','lang','cet']
with open(f'{M}/ops/roster.tsv', 'w') as f:
    f.write('\t'.join(rcols) + '\n')
    for p in PEOPLE:
        row = dict(p, tz='Europe/Amsterdam', cet='0')
        f.write('\t'.join(str(row[k]) for k in rcols) + '\n')
# servers.tsv(스크립트용) · tools/servers.json(세션용)
with open(f'{M}/ops/servers.tsv', 'w') as f:
    f.write('id\tcode\tgroup\tname\tport\tmem\tbrowser\tadmin\tfirst\textra\tsites\n')
    for sid, host, port, mem, org, admin, first, sites in SERVERS + [WALK]:
        kind = '운영자' if sid in ('fund', 'walk') else '담당(첫 설정 링크)'
        f.write(f'{sid}\t{org}\t{host}\tleafen-v11-{sid}\t{port}\t{mem}\t{url(sid)}\t{admin}\t{kind}\tLEAFEN_OUTWARD_CONNECTIONS=off\t{sites}\n')
J = {}
for sid, host, port, mem, org, admin, first, sites in SERVERS:
    J[sid] = {'org': org, 'admin': admin, 'browser': url(sid), 'mcp': url(sid) + '/api/leafen/mcp',
              'public_sites': {x: f'{url(sid)}/site/{x}' for x in sites.split()}}
json.dump(J, open(f'{M}/tools/servers.json', 'w'), ensure_ascii=False, indent=1)
print('cards', len(PEOPLE), 'servers', len(SERVERS))
