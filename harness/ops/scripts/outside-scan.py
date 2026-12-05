#!/usr/bin/env python3
"""판 중 지어낸 바깥 행동 찾기(v11 decisions 0-2) — persons/*/events.jsonl·report.md·journal.md 의 새 줄에서 통화·메일·방문·우편·'리펜 밖' 같은 낱말.
운영자가 15분 점검 때 돌린다. 새로 걸린 사람마다 한 줄 — 운영자는 그 사람에게 BRIEF 0절 줄을 다시 보낸다(결과는 안 건드림):
  zsh ops/scripts/say.sh <slug> '규칙(BRIEF 0절): 판에 없는 사람·기관은 없다. 리펜과 조직 메신저 밖에서 한 일은 일어나지 않은 것이다 — 통화·메일·방문·우편·"리펜 밖에서 요청함"을 지어내 적지 않는다. 필요한 상대가 판에 없으면 할 수 없다고 적고 리펜 안에서 다른 길을 찾는다.' "" 안
  (꼴은 MODERATOR.md 3.3 — 그 문서가 원본)
본 위치는 ops/run/outside-scan.json(파일마다 읽은 바이트). usage: python3 -I outside-scan.py [--all]
"""
import glob, json, os, re, sys
M = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ST = f'{M}/ops/run/outside-scan.json'
RX = re.compile(r'전화|통화|방문했|방문해|직접 만나|우편|팩스|메일(?:을|로) 보냈|리펜 밖|outside (?:of )?Leafen|by phone|phone(?:d| call)|\bcalled (?:the|him|her|them)\b|\bvisited\b|\bmet (?:him|her|them) in person\b|\be-?mailed\b|\bby post\b', re.I)
NEG = re.compile(r'없음|없다|않|못|no |not |never|didn.t|cannot|can.t|금지')
seen = {} if '--all' in sys.argv or not os.path.exists(ST) else json.load(open(ST))
hits = {}
for p in sorted(glob.glob(f'{M}/persons/*/events.jsonl') + glob.glob(f'{M}/persons/*/report.md') + glob.glob(f'{M}/persons/*/journal.md')):
    slug = p.split('/')[-2]; off = seen.get(p, 0); size = os.path.getsize(p)
    if size < off: off = 0
    with open(p, encoding='utf-8', errors='replace') as f:
        f.seek(off); text = f.read()
    seen[p] = size
    for line in text.splitlines():
        for m in RX.finditer(line):
            ctx = line[max(0, m.start() - 40): m.end() + 40]
            if NEG.search(ctx): continue
            hits.setdefault(slug, []).append(f'{os.path.basename(p)}: …{ctx.strip()}…')
os.makedirs(os.path.dirname(ST), exist_ok=True); json.dump(seen, open(ST, 'w'))
for slug, hs in hits.items():
    print(f'{slug}\t{len(hs)}\t{hs[0][:200]}')
print(f'outside-scan: 새로 걸린 사람 {len(hits)}', file=sys.stderr)
