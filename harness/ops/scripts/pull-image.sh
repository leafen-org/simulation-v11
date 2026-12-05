#!/bin/zsh
# 리펜 출시 이미지를 받아 ops/image.txt 에 적는다(servers-up.sh·preflight.sh 가 읽음).
# usage: LEAFEN_IMAGE=ghcr.io/leafen-org/leafen:<판> zsh pull-image.sh
#   원래 판(2026-12-05)은 0.7.3 무렵의 개발 판 소스로 운영자가 이미지를 직접 만들어 썼다(공개판에서 그 빌드 스크립트는 뺐다).
#   다시 돌릴 때는 최신 출시 이미지를 쓴다 — 그 뒤 고친 결함은 다시 나오지 않으므로 결과가 원래 판과 같지 않다(harness/RUNNING.md).
set -e
source "${SIM_ROOT:?SIM_ROOT 를 판 폴더로 — harness/RUNNING.md}/ops/scripts/lib.sh"
IMG=${LEAFEN_IMAGE:?LEAFEN_IMAGE=ghcr.io/leafen-org/leafen:<판> — 리펜 출시 이미지}
"${D[@]}" pull "$IMG"
print -r -- "$IMG" > "$OPS/image.txt"
print "$IMG ok"
