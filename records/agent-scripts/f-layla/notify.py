#!/usr/bin/env python3
# Layla's agent — tells each applicant association, on its status page, which claims need more information (new or changed text),
# with an @mention of the association's contact when that person has joined; fills "Applicant told" on each row. Run at each wake.
import json, os, re, subprocess, sys, hashlib
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MCP = os.path.join(W, 'tools', 'mcp.py'); ENV = dict(os.environ, LEAFEN_SERVER='fund')
CLAIMS = 'collection://26965824-b630-8b50-895a-59fea2af4a48'
STATE = os.path.join(W, 'scripts', 'notify.json')
CFG = os.path.join(W, 'scripts', 'contacts.json')   # {assoc: {"page": id, "users": [user ids], "names": "Lan"}}
DRY = '--dry' in sys.argv
def call(tool, args):
    p = subprocess.run([sys.executable, MCP, 'call', tool, '-'], input=json.dumps(args, ensure_ascii=False), capture_output=True, text=True, env=ENV)
    try: return json.loads(p.stdout.strip())
    except Exception: raise SystemExit(f'{tool} failed: {p.stdout[:300]}')
cfg = json.load(open(CFG))
st = json.load(open(STATE)) if os.path.exists(STATE) else {}
cur = open(os.path.join(W, '..', '..', 'days', 'current.txt'), encoding='utf-8').readline()
m = re.search(r'W1 (\S)\s.*?CET (\d\d:\d\d)', cur)
now = f"{({'월':'Mon 7','화':'Tue 8','수':'Wed 9','목':'Thu 10','금':'Fri 11'})[m.group(1)]} Dec {m.group(2)} CET" if m else cur.split('·')[0].strip()
rows = call('notion-query-data-sources', {'data': {'data_source_urls': [CLAIMS], 'query': f'SELECT url, "Intake no.", "Item", "Applicant", "Missing info" FROM "{CLAIMS}" WHERE ("Status" = \'More info needed\' OR "Status" = \'Held — closed zone\') AND "Missing info" IS NOT NULL AND "Missing info" != \'\''}}).get('results', [])
num = lambda r: int((r.get('Intake no.') or 'HO-0').split('-')[-1] or 0)
out = {}
for assoc, c in cfg.items():
    mine = sorted([r for r in rows if (r.get('Applicant') or '').lower().startswith(assoc.lower()[:12])], key=num)
    todo = [r for r in mine if st.get(r['Intake no.']) != hashlib.sha1((r.get('Missing info') or '').encode()).hexdigest()[:12]]
    if not todo: continue
    rt = []
    for u in c.get('users', []):
        rt += [{'type': 'mention', 'mention': {'user': {'id': u}}}, {'type': 'text', 'text': {'content': ' '}}]
    who = c.get('names', 'board')
    intro = (f"{len(todo)} of your claims need more information (new, or the request changed since my last note). "
             f"Each line below and the table above say what is missing. The first payment (Fri 11 Dec) is closed; these are for the second payment (Fri 18 Dec) — "
             f"items keep their place. Answer here with an @-mention of Layla (photos through 'Add photos to a claim'). Please do not send the claim form again for an item you already filed.")
    rt.append({'type': 'text', 'text': {'content': intro}})
    for r in todo:
        rt.append({'type': 'text', 'text': {'content': f"\n• {r['Intake no.']} {r.get('Item') or ''}: "}, 'annotations': {'bold': False}})
        rt.append({'type': 'text', 'text': {'content': (r.get('Missing info') or '').strip()}})
    rt.append({'type': 'text', 'text': {'content': f"\n— Layla, fund intake ({now})"}})
    if not DRY:
        res = call('notion-create-comment', {'page_id': c['page'], 'rich_text': rt})
        if 'success' not in json.dumps(res):
            out[assoc] = {'error': str(res)[:200]}; continue
        told = f"{now} — status page + comment" + (f" to @{who}" if c.get('users') else ' (contact not joined yet)') + " · Layla's agent"
        for r in todo:
            call('notion-update-page', {'page_id': r['url'].rsplit('/', 1)[-1], 'command': 'update_properties', 'properties': {'Applicant told': told}})
            st[r['Intake no.']] = hashlib.sha1((r.get('Missing info') or '').encode()).hexdigest()[:12]
    out[assoc] = [r['Intake no.'] for r in todo]
json.dump(st, open(STATE, 'w'))
print(json.dumps({'notified': out}, ensure_ascii=False))
