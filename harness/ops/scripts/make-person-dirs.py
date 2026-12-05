#!/usr/bin/env python3
# ops/cast.tsv 에서 사람마다 persons/<slug>/ 자리를 만든다(있는 파일은 덮지 않음 — tools/의 스크립트 사본·env.sh 만 새로 씀):
#   secrets/(700) tools/(driver.mjs·mcp.py·secret.sh·chat.sh·ev.sh·when.sh·wait-until.sh·inbox-watch.sh 사본, env.sh) browser/(700) shots/ exports/, 빈 moderator.md·events.jsonl·state.md.
#   또 chat/<f g w i b c m v k>.md(머리 둘 — 없을 때만). roster.tsv 는 make-cards.py 몫.
# usage: python3 -I make-person-dirs.py
import csv, os, shutil
M = os.environ['SIM_ROOT']   # 판 폴더 — harness/RUNNING.md
rows = list(csv.DictReader(open(f'{M}/ops/cast.tsv'), delimiter='\t'))
assert len(rows) == 30
TOOLS = ('driver.mjs', 'mcp.py', 'secret.sh', 'chat.sh', 'ev.sh', 'when.sh', 'wait-until.sh', 'inbox-watch.sh')
# ops/roster.tsv 는 make-cards.py 가 쓴다(여기서는 읽기만).
for r in rows:
    P = f"{M}/persons/{r['slug']}"
    for d in ('secrets', 'tools', 'browser', 'shots', 'exports'):
        os.makedirs(f'{P}/{d}', exist_ok=True)
    os.chmod(f'{P}/secrets', 0o700); os.chmod(f'{P}/browser', 0o700)
    for t in TOOLS:
        shutil.copy2(f'{M}/tools/{t}', f'{P}/tools/{t}')
    for f in ('events.jsonl', 'moderator.md', 'state.md'):
        if not os.path.exists(f'{P}/{f}'):
            open(f'{P}/{f}', 'w').close()
    first = r['servers'].split(',')[0]
    co = r['co']
    chat = r['chat'] if r['chat'] != '-' else ''
    open(f'{P}/tools/env.sh', 'w').write(
        f"# {r['name']} ({r['co']}) — source 해서 쓴다(비밀 없음). 둘째 기기는 SIM_PROFILE=2 로 드라이버를 하나 더(소켓 driver-2.sock, 프로필 browser/profile-2/).\n"
        f"export SIM_PERSON_DIR={P} SIM_SLUG={r['slug']} SIM_LANG={r['lang']} SIM_LOCALE={r['locale']} SIM_TZ={r['tz']} SIM_CET_OFF={r['cet']}\n"
        f"export SIM_ENGINE={r['engine']} SIM_DEVICE='{r['device']}' SIM_SECOND='{r['second']}'\n"
        f"export SIM_SERVERS={r['servers']} LEAFEN_SERVER={first} SIM_AGENT_NAME='{r['slug']} agent'\n"
        f"export SIM_CO={co} SIM_CHAT_NAME='{chat}' SIM_WORK={r['work']} SIM_WAKE_BASE={r['wake']} SIM_FIRST_DAY={2 if r['slug'] == 'f-oksana' else 1}\n"
        f"export BROWSER_SLOTS=36 IDLE_SEC=300\n")
os.makedirs(f'{M}/chat', exist_ok=True)
NAMES = {'f': 'Herstelfonds Oosthaven', 'g': 'Stadhuis (mayor and permits)', 'w': 'Waterschap Marrenkust', 'i': 'Duinlicht Verzekeringen', 'b': 'Oosterkade Spaarbank',
         'c': 'Vissers Coöperatie Oosthaven', 'm': 'Ondernemers Oosthaven', 'v': 'Veerdienst Marrenhaven', 'k': 'Kadebouw'}
for c, n in NAMES.items():
    p = f'{M}/chat/{c}.md'
    if not os.path.exists(p):
        open(p, 'w').write(f'# {n} — 조직 메신저(이 조직 사람만)\n<!-- tools/chat.sh say 로만 덧붙인다. 한 줄 = 시뮬 시각 · 이름: 말 -->\n')
print(len(rows), '자리 ·', ', '.join(TOOLS))
