#!/bin/zsh
# v11 날 시계(day-clock.py)를 배경으로 띄우고 다룬다 — 자기 pid 로만.
# usage: day-clock.sh day0                          — 시계 없이 '0일' 한 줄(세션 띄우기 전)
#        day-clock.sh start [DAY0_MIN=28] [HOUR_MIN=3.3] — 0일 28분 → 월~금 CET 08~18(기본 1시간 = 3.3분, 느린 구간 아홉 = 7분, 밤 1.5분)
#                      → 금 18:00 뒤 30시뮬분 → 마무리 5분 → '끝'. 시계 약 263분. 환경: SLOW_MIN NIGHT_MIN AFTER_MIN RETRO_MIN CLOCK_TICK (day-clock.py 머리)
#        day-clock.sh pause ['사유'] | resume | hourmin <분>(기본 빠르기만) | stop | status
# 건드리지 않는 것: main-30/days/·ops/run/·persons/*/moderator.md(달력 줄 덧붙이기) 말고는 아무것도.
source "${SIM_ROOT:?SIM_ROOT 를 판 폴더로 — harness/RUNNING.md}/ops/scripts/lib.sh"
DAYS=$REH/days; PF=$RUN/day-clock.pid; mkdir -p $DAYS
running() { local P=$(cat $PF 2>/dev/null); [[ -n "$P" ]] && kill -0 "$P" 2>/dev/null; }
case "$1" in
day0)
  running && { print "시계가 이미 돎"; exit 1; }
  print "0일 · 2026-12-06(일) — 공고판 읽기·첫 설정·연결·메모 옮기기 (시계 출발 전)" > "$DAYS/current.txt"; print "$(date +%H:%M:%S) 0일(시계 전)" >> "$DAYS/log.txt"
  print -r -- '{"state":"day0","day":0,"label":"0일"}' > "$DAYS/clock.json"; event 시계 "0일(시계 전)"; cat "$DAYS/current.txt";;
start)
  running && { print "이미 돎 $(cat $PF)"; exit 0; }
  rm -f "${DAYS:?}/stop" "${DAYS:?}/pause" "${DAYS:?}/hour-min.txt"
  nohup python3 -I "$OPS/scripts/day-clock.py" "${2:-28}" "${3:-3.3}" > "$RUN/day-clock.out" 2>&1 &
  print $! > $PF; sleep 1; cat "$DAYS/current.txt";;
pause)   print -r -- "${2:-멈춤(진행자)}" > "$DAYS/pause"; event 시계 "시계 멈춤 ${2:-}"; print 멈춤;;
resume)  rm -f "${DAYS:?}/pause"; event 시계 "시계 다시 감"; print 다시;;
hourmin) print -r -- "${2:?분}" > "$DAYS/hour-min.txt"; event 시계 "기본 빠르기 시뮬 1시간 = 실제 $2분으로(느린 구간은 그대로)"; print "기본 1시간 $2분";;
stop)    touch "$DAYS/stop"; print "끝으로(5초 안에 current.txt 가 '끝')";;
status)  cat "$DAYS/current.txt"; running && print "pid $(cat $PF)" || print "시계 안 돎"
         python3 -I -c "import json;d=json.load(open('$DAYS/schedule.json'));[print('  ',s['label'],s['from'],'→',s['to'],'실제',s['real_from_hm'],s.get('note','')) for s in d['segments'][:14]]" 2>/dev/null;;
*) print "usage: day-clock.sh day0|start [0일 분=28] [기본 1시간 분=3.3]|pause ['사유']|resume|hourmin <분>|stop|status"; exit 2;;
esac
