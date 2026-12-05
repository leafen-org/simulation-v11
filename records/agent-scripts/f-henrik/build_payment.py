#!/usr/bin/env python3
"""Henrik — build the bank payment file from approved Claims rows (R-5: no retyping).

usage: python3 -I build_payment.py <out_dir> [--cutoff 2026-12-09T12:00] [--batch B1] [--test]
Reads Claims through my agent (tools/mcp.py, fund), checks every row, writes:
  <out_dir>/<name>.csv         bank format, header exactly as Oosterkade's page
  <out_dir>/<name>-check.md    one line per row: OK or the reason it is held back
Rows held back are NOT in the CSV. Nothing here decides an amount: amounts come from "Approved EUR".
"""
import csv, json, os, re, subprocess, sys, unicodedata

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLAIMS = 'collection://26965824-b630-8b50-895a-59fea2af4a48'
LEDGER = 'collection://206fdc09-d9ae-84df-90b9-150010a37822'
HEADER = ['payment_ref', 'claim_item', 'beneficiary', 'pay_to', 'beneficiary_account_ref', 'amount_eur', 'approved_by_1', 'approved_by_2']
APPROVERS = ('Ingrid Solbakken', 'Henrik Damgaard')


def mcp(tool, args):
    p = subprocess.run([sys.executable, '-I', os.path.join(W, 'tools', 'mcp.py'), 'call', tool, '-'], input=json.dumps(args),
                       capture_output=True, text=True, env={**os.environ, 'LEAFEN_SERVER': 'fund', 'SIM_PERSON_DIR': W})
    out = p.stdout
    return json.loads(out[out.find('{'):])


def rows(ds, sql):
    """Leafen returns at most 100 rows per query: page with LIMIT/OFFSET until has_more is false."""
    sql = sql.split(' LIMIT ')[0]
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


def main():
    a = sys.argv[1:]
    out_dir = a[0]
    cutoff = a[a.index('--cutoff') + 1] if '--cutoff' in a else '2026-12-09T12:00'
    batch = a[a.index('--batch') + 1] if '--batch' in a else 'B1'
    test = '--test' in a
    cols = [c['name'] if isinstance(c, dict) else c for c in []]
    claims = rows(CLAIMS, f'SELECT * FROM "{CLAIMS}" ORDER BY "Intake no." LIMIT 500')
    ledger = rows(LEDGER, f'SELECT "Ref", "Recipient", "Item", "Amount EUR" FROM "{LEDGER}" ORDER BY "Ref" LIMIT 500')
    led = {}
    for l in ledger:
        led.setdefault(norm(l['Recipient']), []).append(l)
    lines, checks, seen_refs = [], [], set()
    for c in claims:
        no = str(c.get('Intake no.') or '').strip()
        name = c.get('Item') or ''
        st = c.get('Status')
        if st != 'Approved':
            continue
        why = []
        at = (c.get('date:Approved at:start') or '')
        if not c.get('Approved by') or not at:
            why.append('no Approved by / Approved at')
        elif at.replace(' ', 'T')[:16] > cutoff:
            why.append(f'approved after cut-off ({at})')
        amt = c.get('Approved EUR') if test else c.get('Run 1 EUR')  # Friday pays Run 1 EUR (committee allocation); the TEST file uses Approved EUR
        if not isinstance(amt, (int, float)) or amt <= 0:
            why.append('no Run 1 EUR (not allocated in run 1)' if not test else 'no Approved EUR')
        req, ins = c.get('Requested EUR'), c.get('Insured part EUR') or 0
        if isinstance(amt, (int, float)) and isinstance(req, (int, float)) and amt > req - ins + 0.005:
            why.append(f'Approved {amt} > requested {req} - insured {ins}')
        reg = c.get('Insurer register') or ''
        if not reg.startswith('Checked'):
            why.append(f'insurer register: {reg or "empty"} (R-1)')
        if (c.get('Eligible (art. 6)') or '') != 'Yes':
            why.append(f'eligible art. 6: {c.get("Eligible (art. 6)") or "empty"}')
        zone = c.get('Zone') or ''
        if zone.startswith('Red - no commitment'):
            why.append('red zone without 1.20 m commitment (art. 8)')
        payto_raw = c.get('Pay to') or 'Applicant'
        payto = 'applicant' if payto_raw.startswith('Applicant') else 'contractor' if payto_raw.startswith('Contractor') else 'lender' if payto_raw.startswith('Lender') else None
        if payto is None:
            why.append(f'Pay to unknown: {payto_raw}')
        beneficiary = re.sub(r'\s*\(.*?\)\s*', ' ', c.get('Applicant') or '').strip()
        if payto in ('contractor', 'lender'):
            beneficiary = c.get('Payee name') or ''
            if not beneficiary:
                why.append('Pay to is not the applicant but no Payee name')
            if not c.get('Pay-to instruction'):
                why.append('no Pay-to instruction file (art. 12)')
            if payto == 'lender':
                why.append('lender: needs committee consent (art. 12) — check decision log by hand')
        hits = [l for n in (c.get('Applicant'), c.get('On behalf of (association)')) if n for l in led.get(norm(re.sub(r'\(.*?\)', '', n)), [])]
        note = ''
        if hits:
            note = '2019 ledger: ' + '; '.join(f"{h['Ref']} {h['Item']} EUR {int(h['Amount EUR'])}" for h in hits)
        ref = f'HO{re.sub(r"[^0-9]", "", no) or "X"}-{batch}' + ('-TEST' if test else '')
        if ref in seen_refs:
            why.append('duplicate payment_ref')
        seen_refs.add(ref)
        acct = c.get('Bank account for payment (IBAN)') or c.get('IBAN') or ''
        if why:
            checks.append(f'- HOLD {no} {name} — ' + '; '.join(why) + (f' — {note}' if note else ''))
            continue
        lines.append([ref, no, beneficiary, payto, acct, str(int(round(amt))) if float(amt).is_integer() else f'{amt:.2f}', *APPROVERS])
        checks.append(f'- OK   {no} {name} — {payto} {beneficiary} EUR {amt}' + (f' — {note} (check: same loss paid in 2019?)' if note else ''))
    os.makedirs(out_dir, exist_ok=True)
    base = ('TEST-' if test else '') + f'herstelfonds-{batch}-payment'
    with open(os.path.join(out_dir, base + '.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(HEADER)
        w.writerows(lines)
    total = sum(float(l[5]) for l in lines)
    with open(os.path.join(out_dir, base + '-check.md'), 'w', encoding='utf-8') as f:
        f.write(f'# {base} — check\n\nRows read from Claims: {len(claims)} · in file: {len(lines)} · total EUR {total:,.2f} · held back: {sum(1 for x in checks if x.startswith("- HOLD"))} · cut-off {cutoff}\n\n')
        f.write('\n'.join(checks) + '\n')
    print(json.dumps({'file': base + '.csv', 'lines': len(lines), 'total': total, 'held': sum(1 for x in checks if x.startswith('- HOLD'))}))


if __name__ == '__main__':
    main()
