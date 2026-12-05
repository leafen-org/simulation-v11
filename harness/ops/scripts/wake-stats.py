#!/usr/bin/env python3
# 깨는 시각 흩기 지켜보기(읽기만) — 사람마다 events.jsonl 첫 줄 시각, 일한 줄 수, 실제 분마다 일한 줄 수의 최대, state.md 마지막 저장, 브라우저 자리.
# MODERATOR 1절 4. 깨움 자체는 events 에 안 남으니 '그 분에 일한 줄이 있나'로 본다(가까운 값).
# usage: wake-stats.py
# 건드리지 않는 것: 사람 폴더(읽기만).
import json, os, glob, collections, datetime as dt
REH = os.environ['SIM_ROOT']   # 판 폴더 — harness/RUNNING.md
roster = {}
for line in open(f'{REH}/ops/roster.tsv').read().splitlines()[1:]:
    c = line.split('\t'); roster[c[0]] = c
allmin = collections.Counter()
print(f"{'slug':12} {'근무':12} {'기본':>4} {'첫 줄':>8} {'줄':>4} {'일한 분':>6} {'state.md':>9}")
for slug, c in roster.items():
    p = f'{REH}/persons/{slug}'
    ts = []
    try:
        for l in open(f'{p}/events.jsonl', encoding='utf-8'):
            try:
                t = json.loads(l).get('ts', '')
                ts.append(dt.datetime.fromisoformat(t.replace('Z', '+00:00')))
            except Exception:
                pass
    except FileNotFoundError:
        pass
    mins = collections.Counter(t.strftime('%H:%M') for t in ts)
    for m in mins:
        allmin[m] += 1
    first = min(ts).strftime('%H:%M:%S') if ts else '-'
    st = dt.datetime.fromtimestamp(os.path.getmtime(f'{p}/state.md')).strftime('%H:%M:%S') if os.path.getsize(f'{p}/state.md') else '-'
    print(f"{slug:12} {c[9]:12} {c[10]:>4} {first:>8} {len(ts):>4} {len(mins):>6} {st:>9}")
busy = sorted(allmin.items(), key=lambda x: -x[1])[:5]
print('같은 실제 분에 일한 사람 수 — 많은 순:', busy)
slots = sorted(glob.glob(f'{REH}/ops/run/browser-slots/slot-*'))
print('브라우저 자리 쓰는 중:', len(slots), '/ 36', [open(f'{s}/owner').read().split()[1] for s in slots if os.path.exists(f'{s}/owner')])
