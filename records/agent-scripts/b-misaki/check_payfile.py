#!/usr/bin/env python3
"""Misaki's payment-file check (Oosterkade Spaarbank format for public schemes).
usage: python3 -I check_payfile.py <payfile.csv> [--attachments 'payment_ref,...'] [--substitute-out 'Ingrid Solbakken']
Prints one line per payment: OK or RETURN <reason>, then totals. Never changes the file.
"""
import csv, sys, re, argparse, unicodedata

def norm(n):
    n = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower()
    n = re.sub(r'\b(b\.?v\.?|v\.?o\.?f\.?|n\.?v\.?)\b', ' ', n)
    return re.sub(r'[^a-z0-9]+', ' ', n).strip()

COLS = ['payment_ref', 'claim_item', 'beneficiary', 'pay_to', 'beneficiary_account_ref',
        'amount_eur', 'approved_by_1', 'approved_by_2']
APPROVERS = {'Ingrid Solbakken', 'Henrik Damgaard'}
SUBSTITUTE = 'Layla Haddad'
LOAN_BOOK = '$SIM_ROOT/private/b-misaki/loan-book.csv'

ap = argparse.ArgumentParser()
ap.add_argument('file')
ap.add_argument('--attachments', default='', help='payment_refs whose instruction/deed+consent is attached in the row')
ap.add_argument('--substitute-out', default='', help='approver who is out today (row says so)')
ap.add_argument('--from-16dec', action='store_true', help='approver list from Wed 16 Dec: Ingrid Solbakken + Layla Haddad, no substitute')
a = ap.parse_args()
if a.from_16dec:
    APPROVERS = {'Ingrid Solbakken', 'Layla Haddad'}
    a.substitute_out = ''
attached = {x.strip() for x in a.attachments.split(',') if x.strip()}

customers = {}
try:
    for r in csv.DictReader(open(LOAN_BOOK, encoding='utf-8')):
        customers.setdefault(norm(r['borrower']), []).append(r['loan_id'])
except Exception:
    pass

raw = open(a.file, encoding='utf-8-sig').read()
rows = list(csv.reader(raw.splitlines()))
if not rows:
    sys.exit('EMPTY FILE')
head = [h.strip() for h in rows[0]]
if head != COLS:
    print('FILE RETURN header does not match the format:', head)
    sys.exit(1)

seen, ok_n, ok_sum, ret = set(), 0, 0, []
for i, r in enumerate(rows[1:], start=2):
    if not any(c.strip() for c in r):
        continue
    if len(r) != len(COLS):
        ret.append((f'line{i}', f'{len(r)} columns, expected {len(COLS)}')); continue
    d = dict(zip(COLS, [c.strip() for c in r]))
    ref, why = d['payment_ref'] or f'line{i}', []
    if not d['payment_ref']: why.append('payment_ref empty')
    elif d['payment_ref'] in seen: why.append('payment_ref not unique')
    seen.add(d['payment_ref'])
    if not d['claim_item']: why.append('claim_item empty')
    if not d['beneficiary']: why.append('beneficiary empty')
    if d['pay_to'] not in ('applicant', 'contractor', 'lender', 'member'):
        why.append(f"pay_to '{d['pay_to']}' not applicant/contractor/lender/member")
    elif d['pay_to'] in ('contractor', 'lender', 'member') and d['payment_ref'] not in attached:
        why.append(f"pay_to {d['pay_to']} without the required attachment in the row")
    if not re.fullmatch(r'\d+(\.\d{1,2})?', d['amount_eur']):
        why.append(f"amount_eur '{d['amount_eur']}' not a plain number (no separators)")
    elif float(d['amount_eur']) <= 0:
        why.append('amount_eur not positive')
    a1, a2 = d['approved_by_1'], d['approved_by_2']
    if a1 == a2: why.append('approved_by_1 and approved_by_2 are the same person')
    allowed = set(APPROVERS)
    if a.substitute_out:
        allowed.add(SUBSTITUTE)
    for n in (a1, a2):
        if n not in allowed:
            why.append(f"approver '{n}' not on the confirmed list" + ('' if a.substitute_out or n != SUBSTITUTE else ' (substitute only when the row says who is out)'))
    if a1 == SUBSTITUTE and a2 == SUBSTITUTE:
        why.append('two substitutes')
    if a.substitute_out and a.substitute_out in (a1, a2) and SUBSTITUTE in (a1, a2):
        why.append(f'{a.substitute_out} is out today but approved this line')
    known = norm(d['beneficiary']) in customers or norm(d['beneficiary'].split(',')[0]) in customers
    if not d['beneficiary_account_ref'] and not known and d['pay_to'] != 'lender':
        why.append('no account reference and beneficiary not found in our customer file')
    if why:
        ret.append((ref, '; '.join(why)))
    else:
        ok_n += 1; ok_sum += float(d['amount_eur'])
        print(f"OK      {ref}  {d['claim_item']}  {d['beneficiary']}  {d['pay_to']}  {d['amount_eur']}")
for ref, why in ret:
    print(f'RETURN  {ref}  — {why}')
print(f'\nlines OK: {ok_n}  total EUR {ok_sum:.2f}  · returned: {len(ret)}')
