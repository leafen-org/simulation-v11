#!/bin/zsh
# v11(30명) 멈춤·지우기. NAMES는 글자 그대로(지우는 대상 규칙) — preflight.sh 가 servers.tsv 와 같은지 맞춘다(v10 8-8: 낡은 목록).
# usage: stop-all.sh clock    — 날 시계를 '끝'으로(세션들이 보고를 마무리) — 세션에 '정리' 메시지와 함께
#        stop-all.sh reports  — 사람마다 report.md 마지막 저장 시각
#        stop-all.sh servers  — v11 서버를 멈춤(docker stop — 컨테이너·볼륨은 남음)
#        stop-all.sh delete   — 지울 것 목록만. V11_DELETE_OK=yes 일 때만 지움(사용자 '지워' 뒤에만). 이름은 글자 그대로.
# 건드리지 않는 것: leafen-v11- 가 아닌 컨테이너·볼륨, 도커 컨텍스트 설정, 운영자 기계의 다른 서비스, 이미지(다른 판이 쓸 수 있음 — 따로).
source "${SIM_ROOT:?SIM_ROOT 를 판 폴더로 — harness/RUNNING.md}/ops/scripts/lib.sh"
NAMES=(leafen-v11-fund leafen-v11-city leafen-v11-water leafen-v11-ins leafen-v11-bank leafen-v11-comm leafen-v11-build leafen-v11-audit leafen-v11-press leafen-v11-walk)
case "$1" in
clock)
  zsh "$OPS/scripts/day-clock.sh" stop; event 시계 "정리 — 시계 끝" "" all;;
reports)
  for d in $REH/persons/*(N/); do
    r=$d/report.md; [[ -f $r ]] && print "$(stat -f '%Sm' -t '%m-%d %H:%M' $r)  ${d:t}" || print "없음         ${d:t}"
  done | sort;;
servers)
  for c in $NAMES; do v11_only $c; "${D[@]}" inspect $c >/dev/null 2>&1 && "${D[@]}" stop $c >/dev/null && print "멈춤 $c"; done
  P=$(cat $RUN/day-clock.pid 2>/dev/null); [[ -n "$P" ]] && kill -0 "$P" 2>/dev/null && kill "${P:?}" && print "시계 끔 $P"
  event 사 "v11 서버 멈춤(지우지 않음)";;
delete)
  print "지울 것(colima, 글자 그대로): 컨테이너 ${NAMES[*]}; 볼륨 각 -data·-backups; 망 $NET"
  [[ "${V11_DELETE_OK:-}" == yes ]] || { print "목록만 — 지우려면 사용자 '지워' 뒤 V11_DELETE_OK=yes"; exit 0; }
  for c in $NAMES; do v11_only $c
    "${D[@]}" inspect $c >/dev/null 2>&1 && "${D[@]}" rm -f "${c:?}" >/dev/null && print "지움 $c"
    "${D[@]}" volume rm "${c:?}-data" "${c:?}-backups" >/dev/null 2>&1 && print "지움 볼륨 $c-data·$c-backups"
  done
  "${D[@]}" network rm leafen-v11-net >/dev/null 2>&1 && print "지움 망 leafen-v11-net"
  event 사 "v11 서버 지움(사용자 '지워')";;
*) print "usage: stop-all.sh clock|reports|servers|delete"; exit 2;;
esac
