#!/bin/zsh
# 회사 메신저 지켜보기(읽기만) — 회사마다 줄 수·바이트·사람마다 줄 수·가장 긴 줄·맞장구 줄·최근 시뮬 1시간 줄 수. MODERATOR 1절 2·3(폭주 없음).
# usage: chat-stats.sh [tail N]     — tail 을 주면 회사마다 마지막 N줄도
# 건드리지 않는 것: 메신저 파일(읽기만).
REH=${SIM_ROOT:?SIM_ROOT 를 판 폴더로}
python3 -I - "$REH" "${1:-}" "${2:-5}" <<'PY'
import os, re, sys, collections
reh, mode, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
ACK = re.compile(r':\s*(고마워|감사|확인|ㅇㅋ|OK|ok|Ok|👍|네[.!]?$|cảm ơn|ok ạ|danke|Danke|alles klar|passt|thanks|Thanks|noted|Noted|了解|ありがとう|obrigad[oa]|valeu|merci)\s*[.!]*\s*$')
for co in ('f', 'g', 'w', 'i', 'b', 'c', 'm', 'v', 'k'):
    f = f'{reh}/chat/{co}.md'
    if not os.path.exists(f):
        print(co, '없음'); continue
    L = [l for l in open(f, encoding='utf-8').read().splitlines() if l.startswith('- ')]
    who = collections.Counter(re.match(r'- [^·]*· ([^:]+):', l).group(1) if re.match(r'- [^·]*· ([^:]+):', l) else '?' for l in L)
    hours = collections.Counter(re.match(r'- (\S+ \d\d):', l).group(1) if re.match(r'- (\S+ \d\d):', l) else re.match(r'- (\S+)', l).group(1) for l in L)
    longest = max((len(l) for l in L), default=0)
    acks = sum(1 for l in L if ACK.search(l))
    links = sum(1 for l in L if 'http' in l)
    print(f"chat/{co}.md  줄 {len(L)} · {os.path.getsize(f)}B · 가장 긴 줄 {longest}자 · 링크 {links} · 맞장구 {acks}")
    print('   사람:', dict(who))
    print('   시(시뮬):', dict(sorted(hours.items())))
    if mode == 'tail':
        for l in L[-n:]:
            print('   |', l[:160])
PY
