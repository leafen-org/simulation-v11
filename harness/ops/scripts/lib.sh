# v11(30명) 공용 설정 — 이 폴더의 스크립트가 source 한다. 스스로는 아무것도 띄우거나 끄지 않는다.
# 공개판: 판 폴더는 환경 변수 SIM_ROOT(BRIEF.md·persons/·private/·public/·ops/·tools/·days/ 가 있는 곳 — harness/RUNNING.md).
#   도커 컨텍스트를 따로 쓰면 DOCKER_CONTEXT. 원래 판은 macOS + colima 에서 돌렸다.
# 건드리지 않는 것: 이름이 leafen-v11- 로 시작하지 않는 컨테이너·볼륨·이미지, 도커 컨텍스트 설정, 운영자 기계의 다른 서비스.
REH=${SIM_ROOT:?SIM_ROOT 를 판 폴더로 — harness/RUNNING.md}
SIM=${REH:h}
OPS=$REH/ops
RUN=$OPS/run
SEC=$OPS/secrets
TSV=$OPS/servers.tsv
D=(docker); [[ -n "${DOCKER_CONTEXT:-}" ]] && D+=(--context "$DOCKER_CONTEXT")
NET=leafen-v11-net
mkdir -p "$RUN" "$SEC"; chmod 700 "$SEC"   # secrets 는 setup-own.sh 가 쓴다 — 새 판 폴더에선 아직 없다

# servers.tsv 의 한 칸: srv <id> <열 이름>
srv() { awk -F'\t' -v id="$1" -v col="$2" 'NR==1{for(i=1;i<=NF;i++)h[$i]=i;next} $1==id{print $(h[col])}' "$TSV"; }
ts() { date '+%Y-%m-%dT%H:%M:%S%z'; }

# 진행자 기록: event <kind> <what> [id] [받는 slug,…] [why] → ops/director-events.jsonl (모두 scripted:true)
# kind: 시계·달력·안·준비·장면(v11엔 편지·사건 없음 — 진행자는 시계·달력만)(운영자가 글감으로 본 순간 — `zsh scene.sh '<무엇>'`)
event() {
  python3 -I - "$1" "$2" "${3:-}" "${4:-}" "$REH/days/current.txt" "${5:-스크립트}" >> "$OPS/director-events.jsonl" <<'PY'
import json, os, sys, time
kind, what, rid, to, cur, why = sys.argv[1:7]
sim = open(cur).readline().strip() if os.path.exists(cur) else ''
print(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "kind": kind, "what": what, "id": rid or None, "sim": sim,
                  "to": [x for x in to.split(',') if x], "scripted": True, "why": why}, ensure_ascii=False))
PY
}

# v11 이름만 다룬다 — 다른 이름이면 멈춤
v11_only() { [[ "$1" == leafen-v11-* ]] || { print -u2 "거절: '$1'은 v11 이름이 아님"; exit 9; }; }
