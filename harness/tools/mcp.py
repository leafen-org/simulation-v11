#!/usr/bin/env python3
# v10 리허설 에이전트 도구(v9 바탕) — v8 tools/mcp.py 바탕, 서버 여럿. 사람마다 자기 폴더로 복사해 쓴다: persons/<slug>/tools/mcp.py
#   LEAFEN_SERVER=<id> python3 persons/<slug>/tools/mcp.py list | schema <tool> | call <tool> '<json>' | call <tool> - < args.json | init
# 서버 주소는 tools/servers.json 의 mcp(LEAFEN_MCP 가 있으면 그것), 키는 자기 secrets/key-<id>(LEAFEN_KEY_FILE 로 바꿈).
# 키는 화면의 'AI 에이전트 연결'에서 그 서버마다 만들어 secrets/key-<id> 에만 둔다. 값은 출력하지 않는다.
# 건드리지 않는 것: 자기 secrets 말고 다른 사람의 키·세션 파일.
import json, os, sys, time, urllib.request, urllib.error
W = os.environ.get('SIM_PERSON_DIR') or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SERVER = os.environ.get('LEAFEN_SERVER', 'main')
V9 = os.environ.get('SIM_ROOT') or os.path.dirname(os.path.dirname(W))   # 판 폴더
URL = os.environ.get('LEAFEN_MCP')
if not URL:
    try:
        URL = json.load(open(os.path.join(V9, 'tools', 'servers.json')))[SERVER]['mcp']
    except Exception:
        sys.exit(f'서버 {SERVER} 의 MCP 주소를 모름 — LEAFEN_MCP 를 주거나 tools/servers.json 을 본다')
KF = os.environ.get('LEAFEN_KEY_FILE', f'key-{SERVER}')
KEY = open(os.path.join(W, 'secrets', KF)).read().strip()
SID = os.path.join(W, 'secrets', KF + '.session')


def rpc(method, params=None, sess=None, notify=False):
    body = {"jsonrpc": "2.0", "method": method}
    if not notify:
        body["id"] = int(time.time() * 1000)
    if params is not None:
        body["params"] = params
    h = {"Authorization": "Bearer " + KEY, "Content-Type": "application/json", "Accept": "application/json, text/event-stream",
         "MCP-Protocol-Version": "2025-11-25"}
    if sess:
        h["Mcp-Session-Id"] = sess
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), headers=h, method="POST")
    t = time.time()
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            raw = r.read().decode(); sid = r.headers.get("Mcp-Session-Id"); ct = r.headers.get('content-type', '')
    except urllib.error.HTTPError as e:
        return {"httpError": e.code, "body": e.read().decode()[:2000]}, None, time.time() - t
    except urllib.error.URLError as e:
        return {"netError": str(e.reason)[:300], "server": SERVER}, None, time.time() - t
    if 'event-stream' in ct:
        data = [l[5:].strip() for l in raw.splitlines() if l.startswith('data:')]
        raw = data[-1] if data else '{}'
    return (json.loads(raw) if raw.strip() else {}), sid, time.time() - t


def session(show=False):
    if os.path.exists(SID):
        return open(SID).read().strip()
    res, sid, _ = rpc("initialize", {"protocolVersion": "2025-11-25", "capabilities": {},
                                      "clientInfo": {"name": os.environ.get('SIM_AGENT_NAME', 'sim-agent'), "version": "1"}})
    if sid:
        open(SID, 'w').write(sid)
        os.chmod(SID, 0o600)
        rpc("notifications/initialized", sess=sid, notify=True)
    if show:
        print(json.dumps(res, ensure_ascii=False, indent=1)[:6000])
    return sid or ''


cmd = sys.argv[1] if len(sys.argv) > 1 else 'list'
if cmd == 'init':
    if os.path.exists(SID):
        os.remove(SID)
    session(True); sys.exit()
s = session()
if cmd in ('list', 'schema'):
    res, _, dt = rpc("tools/list", {}, s)
    for t in res.get('result', {}).get('tools', []):
        if cmd == 'list':
            print(t['name'], '-', (t.get('description') or '').split('\n')[0][:150])
        elif t['name'] == sys.argv[2]:
            print(json.dumps(t, ensure_ascii=False, indent=1))
    if 'result' not in res:
        print(json.dumps(res, ensure_ascii=False))
else:
    args = json.load(sys.stdin) if len(sys.argv) > 3 and sys.argv[3] == '-' else (json.loads(sys.argv[3]) if len(sys.argv) > 3 else {})
    res, _, dt = rpc("tools/call", {"name": sys.argv[2], "arguments": args}, s)
    if res.get('httpError') in (400, 404):
        os.path.exists(SID) and os.remove(SID)
        s = session()
        res, _, dt = rpc("tools/call", {"name": sys.argv[2], "arguments": args}, s)
    out = res.get('result', res)
    if isinstance(out, dict) and 'content' in out:
        for c in out['content']:
            print(c.get('text', json.dumps(c, ensure_ascii=False)))
        if out.get('isError'):
            print('[isError]')
    else:
        print(json.dumps(out, ensure_ascii=False, indent=1))
    print(f'[{SERVER} {dt * 1000:.0f} ms]', file=sys.stderr)
