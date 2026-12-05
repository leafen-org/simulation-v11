#!/usr/bin/env python3
"""Henrik — agent match of Claims rows against the Duinlicht register extract (fund copy), written into Pre-payment check.
Agent result only: 'Checked by' / 'Checked at' stay empty until a person has looked. Never changes Claims.
usage: python3 -I match_register.py [--dry]"""
import json, os, re, subprocess, sys, unicodedata

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLAIMS = 'collection://26965824-b630-8b50-895a-59fea2af4a48'
REG = 'collection://21539361-a793-8fae-8a9d-4ea124dedeba'
CHECKS = 'collection://2fadb7e0-bc68-842d-893b-bac7e3643b6a'
STOPW = {'the', 'and', 'of', 'oosthaven', 'premises', 'business', 'contents', 'building', 'co', 'op', 'quay', 'kade', 'm', 's', 'c', 'v'}


def mcp(tool, args):
    p = subprocess.run([sys.executable, '-I', os.path.join(W, 'tools', 'mcp.py'), 'call', tool, '-'], input=json.dumps(args),
                       capture_output=True, text=True, env={**os.environ, 'LEAFEN_SERVER': 'fund', 'SIM_PERSON_DIR': W})
    return json.loads(p.stdout[p.stdout.find('{'):])


def q(ds, sql):
    out, off = [], 0
    while True:
        r = mcp('notion-query-data-sources', {'data': {'data_source_urls': [ds], 'query': f'{sql} LIMIT 100 OFFSET {off}'}})
        if 'results' not in r:
            sys.exit(f'query failed: {str(r)[:300]}')
        out += r['results']
        if not r.get('has_more'):
            return out
        off += 100


def norm(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


def words(s):
    return {w for w in norm(s).split() if len(w) > 2 and w not in STOPW and not w.isdigit()}


def main():
    dry = '--dry' in sys.argv
    claims = q(CLAIMS, f'SELECT "Intake no." AS no, "Item" AS item, "Applicant" AS app, "On behalf of (association)" AS member, "Parcel" AS parcel FROM "{CLAIMS}" ORDER BY "Intake no."')
    reg = q(REG, f'SELECT id, "Policy no." AS p, "Policyholder" AS h, "Insured object" AS o, "Parcel" AS pa, "Flood add-on" AS f, "Flood add-on since" AS fs, "Sum insured EUR" AS s, "Deductible EUR" AS d, "Loss payee" AS lp FROM "{REG}" ORDER BY "Policy no."')
    checks = {c['no']: c for c in q(CHECKS, f'SELECT id, "Intake no." AS no, "Checked by" AS cb FROM "{CHECKS}" ORDER BY "Intake no."')}
    out = []
    for c in claims:
        no = c['no']
        app = norm(re.sub(r'\(.*?\)', '', c.get('app') or ''))
        mem = c.get('member') or ''
        holder = norm(mem) if mem and 'family' not in mem.lower() else app
        by_name = [r for r in reg if norm(r['h']) == holder]
        boat = re.search(r'\bOH-(\d+)\b', c.get('item') or '')
        unsure = ''
        if boat:
            cands = [r for r in by_name if re.search(rf'\bOH-{boat.group(1)}\b', r['o'])]
        elif c.get('parcel'):
            cands = [r for r in by_name if r['pa'] == c['parcel']]
            iw = words(c.get('item'))
            if len(cands) > 1:
                scored = sorted(((len(iw & words(r['o'])), r) for r in cands), key=lambda x: -x[0])
                if scored[0][0] > 0 and scored[0][0] > scored[1][0]:
                    cands = [scored[0][1]]
            elif len(cands) == 1 and not (iw & words(cands[0]['o'])) and 'business premises' not in cands[0]['o']:
                unsure = f"same parcel, but the policy names another object ({cands[0]['o']}) — is this item part of it?"
        else:
            cands = by_name
        same_parcel = [r for r in reg if c.get('parcel') and r['pa'] == c['parcel'] and norm(r['h']) != holder and not c['parcel'].endswith('-00')]
        if not cands and same_parcel:
            res, ins = 'Unclear', None
            note = 'No policy under this name, but on the same parcel: ' + '; '.join(f"{r['p']} {r['h']} — {r['o']} (flood {r['f']})" for r in same_parcel)
        elif not cands:
            other = '; '.join(f"{r['p']} {r['o']}" for r in by_name)
            res, ins, note = 'No policy found', None, f'No Duinlicht policy for this object ("{holder}", parcel {c.get("parcel")}) in the extract of 6 Dec.' + (f' Holder has other policies: {other}.' if other else '')
        elif unsure and cands:
            r = cands[0]
            res, ins, note = 'Unclear', None, f"{r['p']} · {unsure} · flood add-on {r['f']} · sum insured EUR {int(r['s']):,}"
        elif len(cands) == 1:
            r = cands[0]
            res = 'Flood add-on' if r['f'] == 'yes' else 'Storm only - no flood add-on'
            ins = r['s']
            note = (f"{r['p']} · {r['o']} · parcel {r['pa']} · wind yes · flood add-on {r['f']}" + (f" since {r['fs']}" if r['fs'] else '') +
                    f" · deductible EUR {int(r['d']):,}" + (f" · loss payee {r['lp']}" if r['lp'] else ''))
        else:
            res, ins = 'Unclear', None
            note = 'Several policies could fit: ' + '; '.join(f"{r['p']} {r['o']} (flood {r['f']})" for r in cands)
        note = 'Agent match vs Duinlicht extract 6 Dec — a person confirms: ' + note
        out.append((no, res, ins, note))
        if not dry and no in checks:
            props = {'Insurer register': res, 'Note': note[:1900]}
            if ins is not None:
                props['Insured sum EUR'] = ins
            mcp('notion-update-page', {'page_id': checks[no]['id'], 'command': 'update_properties', 'properties': props})
    from collections import Counter
    print(json.dumps({'claims': len(claims), 'result': Counter(o[1] for o in out), 'missing_check_rows': [o[0] for o in out if o[0] not in checks]}, ensure_ascii=False))
    for o in sorted(out, key=lambda x: int(re.sub(r'\D', '', x[0]) or 0)):
        print(o[0], '|', o[1], '|', o[2], '|', o[3][62:200])


if __name__ == '__main__':
    main()
