#!/usr/bin/env python3
# v11 운영자용 MCP 부르기 — 키 파일은 ops/secrets/<name>.json(leafen connect --approved --claude-code-json 꼴). 값은 출력하지 않는다.
# usage: mcp.py <secret-name> list | schema <tool> | call <tool> '<json>' | call <tool> - < args.json
import json, os, sys, time, urllib.request, urllib.error
SEC = os.path.join(os.environ['SIM_ROOT'], 'ops', 'secrets')
name = sys.argv[1]
E = json.load(open(f'{SEC}/{name}.json'))
URL, AUTH = E['url'], E['headers']['Authorization']
SID = f'{SEC}/{name}.session'


def rpc(method, params=None, sess=None, notify=False):
    body = {"jsonrpc": "2.0", "method": method}
    if not notify:
        body["id"] = int(time.time() * 1000)
    if params is not None:
        body["params"] = params
    h = {"Authorization": AUTH, "Content-Type": "application/json", "Accept": "application/json, text/event-stream",
         "MCP-Protocol-Version": "2025-11-25"}
    if sess:
        h["Mcp-Session-Id"] = sess
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), headers=h, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            raw = r.read().decode(); sid = r.headers.get("Mcp-Session-Id"); ct = r.headers.get('content-type', '')
    except urllib.error.HTTPError as e:
        return {"httpError": e.code, "body": e.read().decode()[:3000]}, None
    if 'event-stream' in ct:
        data = [l[5:].strip() for l in raw.splitlines() if l.startswith('data:')]
        raw = data[-1] if data else '{}'
    return (json.loads(raw) if raw.strip() else {}), sid


def session():
    if os.path.exists(SID):
        return open(SID).read().strip()
    res, sid = rpc("initialize", {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "v11-ops", "version": "1"}})
    if sid:
        with open(SID, 'w') as f:
            f.write(sid)
        os.chmod(SID, 0o600)
        rpc("notifications/initialized", sess=sid, notify=True)
    return sid or ''


cmd = sys.argv[2] if len(sys.argv) > 2 else 'list'
s = session()
if cmd in ('list', 'schema'):
    res, _ = rpc("tools/list", {}, s)
    for t in res.get('result', {}).get('tools', []):
        if cmd == 'list':
            print(t['name'], '-', (t.get('description') or '').split('\n')[0][:160])
        elif t['name'] == sys.argv[3]:
            print(json.dumps(t, ensure_ascii=False, indent=1))
    if 'result' not in res:
        print(json.dumps(res, ensure_ascii=False)[:3000])
else:
    args = json.load(sys.stdin) if len(sys.argv) > 4 and sys.argv[4] == '-' else (json.loads(sys.argv[4]) if len(sys.argv) > 4 else {})
    res, _ = rpc("tools/call", {"name": sys.argv[3], "arguments": args}, s)
    if res.get('httpError') in (400, 404) and os.path.exists(SID):
        os.remove(SID)
        s = session(); res, _ = rpc("tools/call", {"name": sys.argv[3], "arguments": args}, s)
    out = res.get('result', res)
    if isinstance(out, dict) and 'content' in out and not os.environ.get('RAW'):
        for c in out['content']:
            print(c.get('text', json.dumps(c, ensure_ascii=False)))
        if out.get('isError'):
            sys.exit(1)
    else:
        print(json.dumps(out, ensure_ascii=False, indent=1))
