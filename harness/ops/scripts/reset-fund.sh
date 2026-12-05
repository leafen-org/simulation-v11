#!/bin/zsh
# fund 서버를 새로(걷기·잘못된 뼈대 뒤) — 컨테이너·볼륨을 지우고 다시 띄워 첫 설정(운영자 'Fund setup account')·뼈대·넘김 초대까지. 약 2분.
# 다른 서버(city … press, walk)는 건드리지 않는다. 지우는 대상은 아래 글자 그대로: 컨테이너 leafen-v11-fund, 볼륨 leafen-v11-fund-data·-backups,
#   키 ops/secrets/fund-ops.json(.session), 상태 ops/fund-state.json·ops/fund-urls.json, 초대 invites/f-ingrid-from-operator-fund.txt·f-layla-from-operator-fund.txt.
# usage: V11_RESET_OK=yes zsh reset-fund.sh      (없이 돌리면 목록만)
set -e
source "${SIM_ROOT:?SIM_ROOT 를 판 폴더로 — harness/RUNNING.md}/ops/scripts/lib.sh"
print "지울 것(글자 그대로): 컨테이너 leafen-v11-fund; 볼륨 leafen-v11-fund-data leafen-v11-fund-backups; 키 ops/secrets/fund-ops.json(.session); 상태 ops/fund-state.json ops/fund-urls.json; 초대 invites/f-ingrid-from-operator-fund.txt invites/f-layla-from-operator-fund.txt"
[[ "${V11_RESET_OK:-}" == yes ]] || { print "목록만 — 지우려면 V11_RESET_OK=yes"; exit 0; }
"${D[@]}" rm -f leafen-v11-fund >/dev/null 2>&1 || true
"${D[@]}" volume rm leafen-v11-fund-data leafen-v11-fund-backups >/dev/null 2>&1 || true
rm -f "${SIM_ROOT:?}/ops/secrets/fund-ops.json" "${SIM_ROOT:?}/ops/secrets/fund-ops.json.session" \
      "${SIM_ROOT:?}/ops/fund-state.json" "${SIM_ROOT:?}/ops/fund-urls.json" \
      "${SIM_ROOT:?}/invites/f-ingrid-from-operator-fund.txt" "${SIM_ROOT:?}/invites/f-layla-from-operator-fund.txt"
event 안 "fund 되돌리기 — 컨테이너·볼륨 지우고 다시 만듦"
zsh $OPS/scripts/servers-up.sh fund
zsh $OPS/scripts/setup-own.sh fund 'Fund setup account'
python3 -I $OPS/scripts/fund-skeleton.py --probe
python3 -I $OPS/scripts/handover-invites.py fund
print "fund 새로 — 뼈대·probe·넘김 초대 끝"
