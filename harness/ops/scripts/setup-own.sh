#!/bin/zsh
# 운영자가 첫 설정하는 서버(fund·walk): 에이전트 첫 실행 길로 첫 관리자를 만들고(이메일·비밀번호 없음 — 화면 로그인은 `leafen account device-code`),
# 바깥 주소 단계는 '나중에', 에이전트 키를 ops/secrets/<id>-ops.json(600)에 — 값은 출력하지 않는다.
# usage: setup-own.sh <id> '<첫 관리자 이름>' [language=en]
#   fund 'Fund setup account' · walk 'Walk Operations'
# '첫 관리자 이름'을 확인하는 물음(setup start 가 사람에게 물으라는 것)은 이 합성 서버를 맡은 운영자의 지시로 갈음한다.
set -e
source "${SIM_ROOT:?SIM_ROOT 를 판 폴더로 — harness/RUNNING.md}/ops/scripts/lib.sh"
id=${1:?id}; who=${2:?이름}; lang=${3:-en}; name=$(srv $id name); v11_only "$name"
out=$("${D[@]}" exec "$name" leafen setup start --name "$who" --language $lang 2>&1)
conf=$(print -r -- "$out" | grep -oE 'lss_[0-9A-Za-z]+' | head -1)
if [[ -n "$conf" ]]; then "${D[@]}" exec "$name" leafen setup start --name "$who" --language $lang --confirmation "$conf" | head -1
else print -r -- "$out" | head -2; fi
"${D[@]}" exec "$name" leafen setup skip address >/dev/null 2>&1 || true
f="$SEC/$id-ops.json"
if [[ ! -s "$f" ]]; then
  ( umask 077; "${D[@]}" exec "$name" leafen connect --name "$who agent" --approved --claude-code-json > "$f" 2>/dev/null )
fi
python3 -I -c "import json,sys;d=json.load(open(sys.argv[1]));print('key ok', d['url'])" "$f"
event 준비 "$id 첫 설정(운영자) — 첫 관리자 '$who', 에이전트 키 secrets/${f:t}"
