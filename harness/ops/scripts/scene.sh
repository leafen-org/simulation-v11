#!/bin/zsh
# 운영자가 글감(블로그 거리)으로 본 순간을 표시 — ops/director-events.jsonl 에 kind '장면'(scripted:true, 결과에 손대지 않음).
# usage: scene.sh '<무엇 — 누가·어디·왜 글감인가 한 줄>'
source "${SIM_ROOT:?SIM_ROOT 를 판 폴더로 — harness/RUNNING.md}/ops/scripts/lib.sh"
event 장면 "${1:?무엇}" "" "" "운영자 표시"; print "장면 표시: $1"
