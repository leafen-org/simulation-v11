#!/bin/zsh
# 조직 안 메신저(v11 — 두 사람 이상인 조직 아홉) — 조직마다 파일 하나 chat/<f|g|w|i|b|c|m|v|k>.md, 그 조직 사람만 읽고 쓴다. 밀어서 깨우지 않는다(깰 때 읽는다).
#   chat.sh say '<짧은 말>'   — 한 줄 덧붙임: "- <시뮬 날·CET 시각> · <이름>: <말>" (줄바꿈은 빈칸으로, 링크(http…)를 뺀 글이 200자 넘으면 거절 — 긴 글은 리펜 page에 두고 링크)
#   chat.sh read [N]          — N번째 줄 뒤의 새 줄만 보여 주고 끝에 'chat 읽은 줄: M'을 알려 준다(그 값을 state.md에 적는다).
#                               N을 안 주면 state.md의 'chat 읽은 줄: N'을 쓰고, 그것도 없으면 처음부터.
#   chat.sh where             — 내 메신저 파일과 줄 수
# 누가·어느 회사인지는 tools/env.sh(SIM_SLUG·SIM_CO·SIM_CHAT_NAME). 혼자인 자리(R·O·A·N)는 메신저가 없다 — 리펜으로.
# 건드리지 않는 것: 다른 회사의 메신저 파일, 자기 폴더 밖의 다른 파일(읽기: days/current.txt 의 시각, 자기 state.md).
W=${SIM_PERSON_DIR:-${0:A:h:h}}
[[ -f $W/tools/env.sh && -z "$SIM_SLUG" ]] && source $W/tools/env.sh
REH=${SIM_REH:-${W:h:h}}
exec python3 -I - "$REH" "$W" "${SIM_SLUG:-}" "${SIM_CO:-}" "${SIM_CHAT_NAME:-}" "$@" <<'PY'
import os, re, sys, time
reh, w, slug, co, name = sys.argv[1:6]
args = sys.argv[6:]
cmd = args[0] if args else 'read'
if co not in ('F', 'G', 'W', 'I', 'B', 'C', 'M', 'V', 'K'):
    sys.exit('이 자리엔 조직 메신저가 없다(혼자인 자리) — 연락은 리펜(멘션·댓글·공유)으로.')
f = os.path.join(reh, 'chat', co.lower() + '.md')
if not os.path.exists(f):
    sys.exit(f'메신저 파일이 없음: chat/{co.lower()}.md (리펜으로 계속)')
lines = open(f, encoding='utf-8').read().splitlines()


def sim_now():
    try:
        cur = open(os.path.join(reh, 'days', 'current.txt'), encoding='utf-8').readline().strip()
    except Exception:
        return time.strftime('실제 %H:%M')
    if cur.startswith('0일'):
        return '0일'
    m = re.match(r'W1 (\S)\s.*?CET (\d\d:\d\d)', cur)
    if m:
        return f'{m.group(1)} {m.group(2)} CET'
    m = re.match(r'밤 · W1 (\S) 18:00', cur)
    if m:
        return f'{m.group(1)} 밤'
    return cur.split('·')[0].strip() or time.strftime('실제 %H:%M')


if cmd == 'say':
    text = ' '.join(args[1:]).replace('\r', ' ').replace('\n', ' ').strip()
    text = re.sub(r'\s+', ' ', text)
    if not text:
        sys.exit("usage: chat.sh say '<짧은 말>'")
    plain = re.sub(r'https?://\S+', '', text).strip()
    if len(plain) > 200:
        sys.exit(f'거절 — 메신저는 짧은 말만(링크 빼고 {len(plain)}자 > 200). 문서·결정·근거는 리펜 page에 두고 여기엔 링크와 한 줄.')
    line = f'- {sim_now()} · {name or slug}: {text}'
    lock = f + '.lock'
    for _ in range(300):
        try:
            os.mkdir(lock); break
        except FileExistsError:
            try:
                if time.time() - os.path.getmtime(lock) > 30:  # 주인이 죽은 잠금
                    os.rmdir(lock)
            except OSError:
                pass  # 그사이 다른 사람이 풀었음
            time.sleep(0.05)
    try:
        with open(f, 'a', encoding='utf-8') as fh:
            fh.write(line + '\n')
    finally:
        try: os.rmdir(lock)
        except Exception: pass
    n = len(open(f, encoding='utf-8').read().splitlines())
    print(f'보냄 (chat/{co.lower()}.md {n}번째 줄): {line}')
elif cmd == 'read':
    if len(args) > 1:
        start = int(args[1])
    else:
        start = 0
        try:
            m = re.search(r'chat 읽은 줄\s*[:=]\s*(\d+)', open(os.path.join(w, 'state.md'), encoding='utf-8').read())
            start = int(m.group(1)) if m else 0
        except Exception:
            pass
    new = [(i + 1, l) for i, l in enumerate(lines) if i + 1 > start and l.startswith('- ')]
    for i, l in new:
        print(f'{i}: {l}')
    print(f'(새 줄 {len(new)}개) chat 읽은 줄: {len(lines)}  ← state.md에 이 줄을 적어 둔다')
elif cmd == 'where':
    print(f'chat/{co.lower()}.md — {len(lines)}줄')
else:
    sys.exit("usage: chat.sh say '<짧은 말>' | read [N] | where")
PY
