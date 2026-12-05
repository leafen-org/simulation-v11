#!/bin/zsh
# v11(30명) 서버를 colima 에 띄운다(없으면 만들고, 멈춰 있으면 start). 첫 설정은 하지 않는다.
# usage: servers-up.sh fund city water ins bank comm build audit press [walk]      (ops/servers.tsv 의 id, 이미지는 ops/image.txt — pull-image.sh)
#   first 칸이 '담당'인 서버는 첫 설정 링크를 invites/<admin slug>-from-operator-<id>.txt 에 적는다(첫 줄 링크, 둘째 줄 영어 한 줄.
#    링크는 한 번 쓰는 것 — 다시 돌리면 새 링크로 다시 씀, 첫 설정이 끝난 서버는 '링크 없음'으로 파일을 그대로 둔다).
#   운영자가 첫 설정하는 서버(fund walk)는 setup-own.sh 가 이어서 한다.
# 새 컨테이너를 만들기 전 그 포트를 lsof 로 보고, 누가 듣고 있으면 만들지 않는다.
# 같은 주소를 사람(브라우저)과 에이전트(MCP)가 함께 쓴다: http://<이름>.localhost:<포트> — 운영자 기계의 크로미움·curl·python 이 모두 루프백으로 푼다.
# 건드리지 않는 것: leafen-v11- 로 시작하지 않는 컨테이너, 도커 컨텍스트 설정, 운영자 기계의 다른 서비스·포트.
set -e
source "${SIM_ROOT:?SIM_ROOT 를 판 폴더로 — harness/RUNNING.md}/ops/scripts/lib.sh"
IMG=$(cat "$OPS/image.txt")
[[ -n "$IMG" ]] || { print "ops/image.txt 비어 있음 — pull-image.sh 먼저"; exit 2; }
"${D[@]}" network inspect $NET >/dev/null 2>&1 || "${D[@]}" network create $NET >/dev/null

for id in "$@"; do
  name=$(srv $id name); port=$(srv $id port); mem=$(srv $id mem); url=$(srv $id browser); extra=$(srv $id extra); admin=$(srv $id admin)
  [[ -n "$name" ]] || { print "모르는 id: $id"; exit 2; }
  v11_only "$name"
  if "${D[@]}" inspect "$name" >/dev/null 2>&1; then "${D[@]}" start "$name" >/dev/null; else
    if lsof -nP -iTCP:$port -sTCP:LISTEN >/dev/null 2>&1; then print "포트 $port 를 이미 누가 씀 — $name 만들지 않음"; exit 3; fi
    envs=(-e LEAFEN_PUBLISHED_PORT=$port -e LEAFEN_PUBLIC_URL=$url)
    [[ "$extra" == "-" || -z "$extra" ]] || envs+=(-e "$extra")
    "${D[@]}" run -d --name "$name" --network $NET -p 127.0.0.1:$port:8090 "${envs[@]}" \
      -v $name-data:/data -v $name-backups:/backups --memory $mem --memory-swap $mem --restart unless-stopped \
      "$IMG" serve --http=0.0.0.0:8090 --dir=/data >/dev/null
  fi
  for t in {1..60}; do curl -fsS -m 2 "$url/api/leafen/v1/health" >/dev/null 2>&1 && break; sleep 1; done
  h=$(curl -sS -m 3 -o /dev/null -w '%{http_code}' "$url/api/leafen/v1/health")
  print "$id $name $url health $h"
  if [[ "$admin" != "-" && "$(srv $id first)" == 담당* ]]; then
    mkdir -p "$REH/invites"; f="$REH/invites/$admin-from-operator-$id.txt"
    link=$("${D[@]}" exec "$name" leafen setup link 2>&1 | grep -m1 -oE 'https?://[^ ]+' || true)
    if [[ -n "$link" ]]; then
      org=$(srv $id group); org=${org#번역가 }; [[ "$org" == [A-Z]\ * ]] && org=${org#? }
      { print -r -- "$link"
        print -r -- "First setup of the $org Leafen server ($url) — it is installed; only creating the first administrator (you) is left. One-time link. $(date '+%m-%d %H:%M') IT"; } > "$f"
      print "  첫 설정 링크 → ${f:t}"; event 준비 "$(srv $id group) 서버 띄움(첫 설정 전) — 링크 ${f:t}" "" "$admin"
    else print "  첫 설정 링크 없음(이미 설정됨?)"; fi
  fi
done
