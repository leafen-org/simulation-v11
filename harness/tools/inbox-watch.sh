#!/bin/zsh
# 알림이 오면 깨우기(v11 decisions 1절 7 (나)) — 백그라운드로 걸면 내 리펜 알림함(카드의 서버들)에 새 알림이 올 때 끝나며 세션을 깨운다.
#   20초마다 서버마다 leafen_inbox(자기 키 secrets/key-<서버>)를 읽어, 지난번 본 것(tools/.inbox-<서버>.seen)과 다르면 끝난다.
#   깸 상한: 지난번 끝난 뒤 60초 안에는 끝나지 않는다(.inbox-last). 근무 밖(env.sh 의 SIM_WORK, CET)이면 걸지 않고 바로 끝난다.
#   MAX_MIN(기본 15) 분 동안 새 것이 없으면 '새 알림 없음'으로 끝난다 — 그때 다시 걸지는 그 사람이 정한다.
# usage: inbox-watch.sh [MAX_MIN=15]          (키가 없는 서버는 건너뜀 — 키는 BRIEF 8절)
# 끝날 때 한 줄: "inbox-watch: <서버> 새 알림 — 알림함을 본다" / "inbox-watch: 새 알림 없음(N분)" / "inbox-watch: 근무 밖 — 걸지 않음".
# 건드리지 않는 것: 자기 폴더의 .inbox-* 말고는 아무것도. 알림을 읽음으로 바꾸지 않는다(읽기만).
W=${SIM_PERSON_DIR:-${0:A:h:h}}
[[ -f $W/tools/env.sh && -z "$SIM_SLUG" ]] && source $W/tools/env.sh
T=$W/tools; max=${1:-15}
exec python3 -I - "$W" "$T" "${SIM_SERVERS:-}" "${SIM_WORK:-08:00-18:00}" "$max" <<'PY'
import hashlib, json, os, subprocess, sys, time
w, t, servers, work, mx = sys.argv[1], sys.argv[2], [s for s in sys.argv[3].split(',') if s], sys.argv[4], float(sys.argv[5])
reh = os.path.dirname(os.path.dirname(w))
def state():
    try: return json.load(open(os.path.join(reh, 'days', 'clock.json')))
    except Exception: return {}
def at_work():
    c = state()
    if c.get('state') not in ('running', 'paused'): return c.get('state') == 'day0'
    hm = lambda x: int(x[:2]) * 60 + int(x[3:5])
    a, b = work.split('-'); return hm(a) <= hm(c.get('cet', '00:00')) < hm(b)
last = os.path.join(t, '.inbox-last')
try: since = time.time() - float(open(last).read())
except Exception: since = 999
if not at_work(): print('inbox-watch: 근무 밖 — 걸지 않음'); sys.exit(0)
if since < 60: time.sleep(60 - since)
def snap(sv):
    if not os.path.exists(os.path.join(w, 'secrets', f'key-{sv}')): return None
    try:
        r = subprocess.run(['python3', '-I', os.path.join(t, 'mcp.py'), 'call', 'leafen_inbox', '{"page_size": 10}'],
                           env=dict(os.environ, LEAFEN_SERVER=sv), capture_output=True, text=True, timeout=40)
        return hashlib.sha256(r.stdout.encode()).hexdigest() if r.returncode == 0 and r.stdout.strip() else None
    except Exception: return None
seen = {}
for sv in servers:
    p = os.path.join(t, f'.inbox-{sv}.seen')
    seen[sv] = open(p).read().strip() if os.path.exists(p) else None
end = time.time() + mx * 60
while time.time() < end:
    if not at_work(): print('inbox-watch: 근무 밖이 됨 — 멈춤'); break
    for sv in servers:
        h = snap(sv)
        if h is None: continue
        p = os.path.join(t, f'.inbox-{sv}.seen')
        if seen[sv] is None: seen[sv] = h; open(p, 'w').write(h); continue
        if h != seen[sv]:
            open(p, 'w').write(h); open(last, 'w').write(str(time.time()))
            print(f'inbox-watch: {sv} 새 알림 — 알림함을 본다'); sys.exit(0)
    time.sleep(20)
else:
    print(f'inbox-watch: 새 알림 없음({mx:g}분)')
open(last, 'w').write(str(time.time()))
PY
