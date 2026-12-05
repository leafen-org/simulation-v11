#!/bin/zsh
# events.jsonl 에 한 줄 쓰기(BRIEF 11절) — ts(실제 시각)·sim(days/current.txt)·who·co 는 자동.
# usage: ev.sh <what> '<영어 한 줄 요약>' [key=value …]
#   key: server ws via(screen|agent|script|phone|tablet|chat) by(사람|에이전트) page ok(true|false) feature lang kind suspect(true) to 등 아무거나
#   예) ev.sh ask 'Asked Jignesh for the cost floor' server=a page='Board room' to=a-jignesh
#       ev.sh i18n 'Share dialog title left in English' lang=ta kind=english-left where='share dialog' server=a
# 기본값: server=$LEAFEN_SERVER via=screen by=사람 ok=true
W=${SIM_PERSON_DIR:-${0:A:h:h}}
[[ -f $W/tools/env.sh && -z "$SIM_SLUG" ]] && source $W/tools/env.sh
REH=${SIM_REH:-${W:h:h}}
exec python3 -I - "$REH" "$W" "${SIM_SLUG:-}" "${SIM_CO:-}" "${LEAFEN_SERVER:-}" "$@" <<'PY'
import json, os, sys, time
reh, w, slug, co, server = sys.argv[1:6]
a = sys.argv[6:]
if len(a) < 2:
    sys.exit("usage: ev.sh <what> '<summary>' [key=value …]")
try:
    sim = open(os.path.join(reh, 'days', 'current.txt'), encoding='utf-8').readline().strip()
except Exception:
    sim = ''
d = {'ts': time.strftime('%Y-%m-%dT%H:%M:%S%z'), 'sim': sim, 'who': slug, 'co': co if len(co) == 1 and co.isascii() and co.isupper() else 'X', 'server': server,
     'via': 'screen', 'by': '사람', 'what': a[0], 'summary': a[1], 'ok': True}
for kv in a[2:]:
    k, _, v = kv.partition('=')
    d[k] = True if v == 'true' else False if v == 'false' else v
with open(os.path.join(w, 'events.jsonl'), 'a', encoding='utf-8') as f:
    f.write(json.dumps(d, ensure_ascii=False) + '\n')
print('기록:', d['what'], '—', d['summary'][:80])
PY
