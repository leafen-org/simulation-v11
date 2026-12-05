#!/bin/zsh
# 비밀을 값을 보지 않고 다루는 길(BRIEF 의 <TOOLS_SECRET>). 사람마다 자기 폴더의 secrets/ 만 쓴다. 값은 어떤 경우에도 출력하지 않는다.
#   secret.sh gen <이름> [길이=20]        — 비밀번호를 만들어 secrets/<이름>(600)에만 둔다. 화면 칸에는 드라이버로:
#                                          await page.fill('<칸>', (await import('node:fs')).readFileSync(process.env.SIM_PERSON_DIR+'/secrets/<이름>','utf8').trim())
#                                          (몸통이 값을 돌려주지 않게 — 마지막 줄은 'return "filled"')
#   secret.sh put <서버 id> <METHOD> <경로> '<본문 JSON>' <필드>=<secrets 안 파일> [...] [--save <필드>=<secrets 안 새 파일>]
#                                        — 리펜 설정에 비밀을 넣는다: 리펜 CLI(LEAFEN_CLI, 기본 leafen)의 mcp secret 을 내 에이전트 키(secrets/key-<서버>)로.
#                                          예) secret.sh put b PUT /admin/server/tunnel '{"mode":"token"}' token=tunnel-token
#                                          무슨 METHOD·경로인지는 내 에이전트로 leafen_operations 에서 찾는다(값 없이).
# 건드리지 않는 것: 남의 secrets, 클립보드(쓰지 않는다).
W=${SIM_PERSON_DIR:-${0:A:h:h}}
SEC=$W/secrets; mkdir -p "$SEC"; chmod 700 "$SEC"
V9=${SIM_ROOT:-${W:h:h}}
case "$1" in
gen)
  f=$SEC/${2:?이름}; [[ -e $f ]] && { print "있음: secrets/${2} (덮지 않음)"; exit 1; }
  ( umask 077; LC_ALL=C tr -dc 'A-Za-z0-9!#%+=?@_-' < /dev/urandom | head -c ${3:-20} > "$f" )
  print "만듦: secrets/$2 (${3:-20}자, 값은 안 보임)";;
put)
  sid=${2:?서버}; method=${3:?METHOD}; p=${4:?경로}; body=${5:?본문}; shift 5
  mcp=$(python3 -I -c 'import json,sys;print(json.load(open(sys.argv[1]))[sys.argv[2]]["mcp"] or "")' "$V9/tools/servers.json" "$sid")
  [[ -n "$mcp" && "$mcp" != quick-tunnel* ]] || mcp=$(cat "$W/secrets/mcp-$sid" 2>/dev/null)
  [[ -n "$mcp" ]] || { print "서버 $sid 의 MCP 주소를 모름 — secrets/mcp-$sid 에 주소를 적어 둔다(바깥 주소가 바뀌는 서버)"; exit 1; }
  args=()
  while (( $# )); do
    if [[ "$1" == --save ]]; then args+=(--save-file "${2%%=*}=$SEC/${2#*=}"); shift 2
    else args+=(--from-file "${1%%=*}=$SEC/${1#*=}"); shift; fi
  done
  LEAFEN_SIM_KEY=$(cat "$SEC/key-$sid") "${LEAFEN_CLI:-leafen}" mcp secret --server "$mcp" --key-env LEAFEN_SIM_KEY "$method" "$p" "$body" "${args[@]}";;
*) print "usage: secret.sh gen <이름> [길이] | put <서버> <METHOD> <경로> '<본문>' 필드=파일 … [--save 필드=파일]"; exit 2;;
esac
