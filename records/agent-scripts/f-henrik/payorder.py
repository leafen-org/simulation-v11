#!/usr/bin/env python3
"""Henrik — payment order (R-4, R-5) from the approved Claims rows, and the bank CSV from the payment order.

  python3 -I payorder.py populate [--cutoff 2026-12-09T12:00] [--include HO-20]  (--include only on a committee decision-log row)   add a Draft line for each payable Claims row that has none
  python3 -I payorder.py export <out_dir> [--test]               write the bank CSV + check from the payment order lines

populate: a Claims row is payable when Status = Approved, Approved by + Approved at (by the cut-off) are set, Eligible (art. 6) = Yes,
          and its Pre-payment check Result is "Clear to pay" or "Deduct insured part". Each Claims row gets at most one line.
export:   only lines with Line status "Approved (R-4)" and both approvers (two different people) go into the file.
          Refuses to write anything if a Claims row is linked twice, a line has no claim, or the amount is missing.
          Amount = "Run 1 EUR (from claim)"; with --test = "Approved EUR (from claim)". Nothing is typed.
"""
import csv, json, os, re, subprocess, sys

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLAIMS = 'collection://26965824-b630-8b50-895a-59fea2af4a48'
CHECKS = 'collection://2fadb7e0-bc68-842d-893b-bac7e3643b6a'
ORDER = 'collection://24b7aaed-016f-8b0c-af08-18fdd618dcb8'
HEADER = ['payment_ref', 'claim_item', 'beneficiary', 'pay_to', 'beneficiary_account_ref', 'amount_eur', 'approved_by_1', 'approved_by_2']
NAMES = {'1db00c5b-30d0-83cf-bbbb-020b8c26bbb5': 'Henrik Damgaard', '10c1b7b0-4417-85a6-9c4f-01c865ea4643': 'Ingrid Solbakken',
         '1a750281-84d3-8eec-8471-f5971834e080': 'Layla Haddad'}  # the authorised list posted on the bank page (Layla = substitute)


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


ACCOUNTS = 'collection://2c4fdc7d-7dda-8b36-913b-942a0281feca'  # Layla's account form (applicants enter it themselves; nobody at the fund types it)


def account_for(no, applicant, accts):
    """rows naming this intake number win over an 'ALL' row of the same applicant; returns (iban or '', note)"""
    norm = lambda x: re.sub(r'\s+', '', str(x or '')).upper()
    mine = [a for a in accts if re.search(rf'\b{re.escape(no)}\b', a.get('t') or '')]
    if not mine:
        base = re.sub(r'\s*\(.*?\)\s*', ' ', applicant or '').strip().lower()
        mine = [a for a in accts if (a.get('t') or '').strip().upper() == 'ALL' and base and base in (a.get('ap') or '').lower()]
    # only a real IBAN counts; a note such as "held by Oosterkade — match by name" means: empty account, bank matches the payee by name
    ibans = sorted({norm(a.get('iban')) for a in mine if re.fullmatch(r'[A-Z]{2}\d{2}[A-Z0-9]{10,30}', norm(a.get('iban')))})
    if len(ibans) > 1:
        return None, f'{len(ibans)} different accounts given for {no} — hold, ask the contact'
    return (ibans[0] if ibans else ''), ''


def rows_mode(ds):
    """rollups cannot be read by SQL in Leafen — rows mode returns them; page with start_cursor"""
    out, cur = [], None
    while True:
        a = {'data': {'mode': 'rows', 'data_source_url': ds, 'limit': 100}}
        if cur:
            a['data']['start_cursor'] = cur
        r = mcp('notion-query-data-sources', a)
        if 'results' not in r:
            sys.exit(f'rows query failed: {str(r)[:300]}')
        out += r['results']
        cur = r.get('next_cursor')
        if not r.get('has_more') or not cur:
            return out


def ids(v):
    """relation / person / rollup values come back as JSON text lists or plain values"""
    if v is None:
        return []
    if isinstance(v, list):
        return v
    try:
        x = json.loads(v)
        return x if isinstance(x, list) else [x]
    except Exception:
        return [v]


def one(v):
    l = [x for x in ids(v) if x not in (None, '')]
    return l[0] if len(l) == 1 else (None if not l else l)


def pid(u):
    m = re.search(r'([0-9a-f]{32}|[0-9a-f-]{36})', str(u))
    return m.group(1).replace('-', '') if m else None


def populate(cutoff, include=()):
    """include: intake numbers the committee put into run 1 by a decision-log row although approved after the cut-off (e.g. item E, HO-20)."""
    claims = q(CLAIMS, f'SELECT id, url, "Intake no." AS no, "Status" AS st, "Approved by" AS ab, "date:Approved at:start" AS at, "Eligible (art. 6)" AS el FROM "{CLAIMS}" ORDER BY "Intake no."')
    checks = {c['no']: c for c in q(CHECKS, f'SELECT id, url, "Intake no." AS no, "Result" AS r FROM "{CHECKS}" ORDER BY "Intake no."')}
    lines = q(ORDER, f'SELECT "Claim" AS c FROM "{ORDER}" ORDER BY "payment_ref"')
    have = {pid(u) for l in lines for u in ids(l['c'])}
    new, skipped = [], []
    for c in claims:
        if pid(c['url']) in have:
            continue
        why = []
        if c['st'] != 'Approved': continue
        if not ids(c['ab']) or not c['at']: why.append('no Approved by/at')
        elif c['at'].replace(' ', 'T')[:16] > cutoff and c['no'] not in include: why.append('after cut-off')
        if c['el'] != 'Yes': why.append(f"eligible: {c['el']}")
        ck = checks.get(c['no'])
        if not ck or ck['r'] not in ('Clear to pay', 'Deduct insured part'): why.append(f"pre-payment check: {ck and ck['r']}")
        if why:
            skipped.append(f"{c['no']}: " + '; '.join(why)); continue
        new.append({'properties': {'payment_ref': f"HO{re.sub(r'[^0-9]', '', c['no'])}-R1", 'Claim': json.dumps([c['url']]),
                                   'Pre-payment check': json.dumps([ck['url']]), 'Line status': 'Draft'}})
    if new:
        r = mcp('notion-create-pages', {'parent': {'data_source_id': ORDER}, 'pages': new})
        print('added', [p['properties'].get('payment_ref') for p in r.get('pages', [])], r.get('error', ''))
    print(json.dumps({'added': len(new), 'skipped': skipped}, ensure_ascii=False))


MEMBER_CODE = '--member-code' in sys.argv
PREPARER = 'Henrik Damgaard'  # prepares the payment order; not an approver from the 16 Dec run


def export(out_dir, test, preview=False):
    """preview: Friday's real amounts (Run 1 EUR) and all real checks except R-4, for Ingrid to check before 10:00. Never sent to the bank."""
    lines = sorted(rows_mode(ORDER), key=lambda l: l.get('payment_ref') or '')
    accts = q(ACCOUNTS, f'SELECT "Intake numbers (HO-…, or ALL)" AS t, "Applicant (business, co-op or association)" AS ap, "IBAN" AS iban FROM "{ACCOUNTS}" ORDER BY "Intake numbers (HO-…, or ALL)"')
    stop, rows, held, seen = [], [], [], {}
    for l in lines:
        ref = l.get('payment_ref')
        cl = ids(l.get('Claim'))
        if len(cl) != 1:
            stop.append(f'{ref}: {len(cl)} claims linked'); continue
        if l.get('Line status') == 'Held':  # held lines are not payment lines: not in the file, not in the duplicate check
            held.append(f"{ref}: held by the fund — {(l.get('Bank result') or '')[:120]}"); continue
        k = pid(cl[0])
        split = l.get('Split') or ''
        key = (k, split)
        if key in seen or (k, '') in seen and split or (not split and any(s[0] == k for s in seen)):
            stop.append(f'{ref}: claim already on line {seen.get(key) or [v for s, v in seen.items() if s[0] == k]}'); continue
        seen[key] = ref
        if test or preview:  # TEST/PREVIEW file = format check only (bank never pays it): Draft lines go in, approvers are the two authorised names
            a1, a2 = 'Ingrid Solbakken', 'Layla Haddad'  # from 16 Dec (R-4 audit finding): approvers other than the preparer
        else:
            if l.get('Line status') != 'Approved (R-4)':
                held.append(f"{ref}: line status {l.get('Line status')}"); continue
            a1, a2 = [NAMES.get(pid(x) and re.sub(r'(.{8})(.{4})(.{4})(.{4})(.{12})', r'\1-\2-\3-\4-\5', pid(x))) for x in (one(l.get('Approved by 1')), one(l.get('Approved by 2')))]
        if not a1 or not a2 or a1 == a2:
            held.append(f'{ref}: approvers not two different authorised people'); continue
        if not test and not preview and PREPARER in (a1, a2):  # audit finding R-4, Fri 11 Dec 15:00: from the 16 Dec run the preparer does not approve
            held.append(f'{ref}: approved by the preparer ({PREPARER}) — R-4 from 16 Dec: two approvers other than the preparer (Ingrid + Layla)'); continue
        amt = one(l.get('Approved EUR (from claim)' if test and not preview else 'Run 1 EUR (from claim)'))
        if split and isinstance(amt, (int, float)):
            adv = min(int(amt), int((one(l.get('Approved EUR (from claim)')) or 0) * 0.2))  # 20% of the accepted quote (= Approved EUR), never above the run amount
            amt = adv if split.startswith('contractor') else int(amt) - adv
        if not isinstance(amt, (int, float)) or amt <= 0:
            held.append(f'{ref}: no amount ({"Approved" if test else "Run 1"} EUR)'); continue
        payto_raw = one(l.get('Pay to (from claim)')) or 'Applicant'
        if split.startswith('contractor'):
            payto_raw = 'Contractor - split advance'
        elif split.startswith('applicant'):
            payto_raw = 'Applicant'
        payto = 'contractor' if str(payto_raw).startswith('Contractor') else 'lender' if str(payto_raw).startswith('Lender') else 'applicant'
        if str(payto_raw).startswith('Member business'):
            # Mon 7 Dec (Misaki): code 'contractor' for a member paid on the association's signed instruction (used 11 and 16 Dec).
            # Fri 11 Dec (Misaki, bank rule 10b): from the 18 Dec run the bank accepts 'member' — export with --member-code.
            payto = 'member' if MEMBER_CODE else 'contractor'
        if payto != 'applicant' and not ids(l.get('Pay-to instruction (from claim)')) and not test:
            held.append(f'{ref}: pay_to {payto} but no signed instruction on the claim row (art. 12)'); continue
        bene = one(l.get('Payee name (from claim)')) if not str(payto_raw).startswith('Applicant') else re.sub(r'\s*\(.*?\)\s*', ' ', str(one(l.get('Applicant (from claim)')) or '')).strip()
        if not bene:
            held.append(f'{ref}: no beneficiary name'); continue
        no = re.match(r'HO(\d+)', ref)
        iban, why = account_for(f'HO-{no.group(1)}' if no else '', one(l.get('Applicant (from claim)')), accts)
        if iban is None:
            held.append(f'{ref}: {why}'); continue
        checked = re.sub(r'\s+', '', str(one(l.get('Account as checked (from check)')) or '')).upper()
        if iban and iban != checked:
            held.append(f'{ref}: account from the form not yet checked by a person, or changed since it was checked — ask the contact again (Nusrat point 4)'); continue
        rows.append([ref + ('-PREVIEW' if preview else '-TEST' if test else ''), f'HO-{no.group(1)}' if no else '', bene, payto, iban, str(int(amt)), a1, a2])
    os.makedirs(out_dir, exist_ok=True)
    base = ('PREVIEW-' if preview else 'TEST-' if test else '') + 'herstelfonds-run1-payment'
    report = os.path.join(out_dir, base + '-check.md')
    if stop:
        open(report, 'w', encoding='utf-8').write('# STOPPED — no file written\n\n' + '\n'.join('- ' + s for s in stop) + '\n')
        print(json.dumps({'stopped': stop})); sys.exit(2)
    with open(os.path.join(out_dir, base + '.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(HEADER); w.writerows(rows)
    total = sum(int(r[5]) for r in rows)
    pairs = {}
    for r in rows:
        pairs.setdefault(r[1], []).append(int(r[5]))
    split_note = '; '.join(f"{k}: {len(v)} lines = EUR {sum(v):,}" for k, v in pairs.items() if len(v) > 1)
    with open(report, 'w', encoding='utf-8') as f:
        f.write(f'# {base} — check\n\nLines in the payment order: {len(lines)} · in file: {len(rows)} · total EUR {total:,} · held: {len(held)} · each claim once: yes\n\n')
        f.write('\n'.join('- held ' + h for h in held) + '\n')
        f.write(f"\nSplit claims (two lines, one claim; total must equal its Run 1 EUR): {split_note or 'none'}\n")
        empty = [r[1] for r in rows if not r[4]]
        f.write(f"\nLines without an account reference (bank matches by name — please check these first): {', '.join(empty) or 'none'}\n")
    print(json.dumps({'file': base + '.csv', 'lines': len(rows), 'total': total, 'held': len(held)}))


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'populate':
        populate(a[a.index('--cutoff') + 1] if '--cutoff' in a else '2026-12-09T12:00',
                 tuple(a[a.index('--include') + 1].split(',')) if '--include' in a else ())
    elif a[0] == 'export':
        export(a[1], '--test' in a, '--preview' in a)
