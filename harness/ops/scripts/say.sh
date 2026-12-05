#!/bin/zsh
# 진행자 글 — persons/<slug>/moderator.md 에 '## <days/current.txt 그대로>' 머리와 글을 덧붙이고 ops/director-events.jsonl 에 한 줄(scripted:true).
# usage: say.sh <slug[,slug…]> '<글>' [id] [kind=진]      걷기: CLOCK_REH=<걷기 폴더> 면 그 아래 persons/·days/·ops/ 에만 쓴다.
# 건드리지 않는 것: 사람의 다른 파일(moderator.md 에 덧붙이기만).
source "${SIM_ROOT:?SIM_ROOT 를 판 폴더로 — harness/RUNNING.md}/ops/scripts/lib.sh"
R=${CLOCK_REH:-$REH}
to=${1:?slug}; text=${2:?글}; id=${3:-}; kind=${4:-진}
sim=$(head -1 "$R/days/current.txt" 2>/dev/null)
for slug in ${(s:,:)to}; do
  mkdir -p "$R/persons/$slug"
  print -l "" "## ${sim:-$(date '+%m-%d %H:%M') 실제}" "$text" >> "$R/persons/$slug/moderator.md"
done
mkdir -p "$R/ops"
python3 -I - "$kind" "$text" "$id" "$to" "$sim" >> "$R/ops/director-events.jsonl" <<'PY'
import json, sys, time
kind, what, rid, to, sim = sys.argv[1:6]
print(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "kind": kind, "what": what, "id": rid or None, "sim": sim,
                  "to": [x for x in to.split(',') if x], "scripted": True, "why": "사건표(MODERATOR 3절)"}, ensure_ascii=False))
PY
print "보냄 → $to"
