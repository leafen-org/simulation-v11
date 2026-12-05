#!/usr/bin/env python3
# v11 (갈래 B v2, 2026-12-03) — 2019 기금 지침 docx(f-selin)와 어민조합 옛 위키 Notion 내보내기 꼴 zip(c-nadia). 합성 자료.
# zip 꼴: Notion "Markdown & CSV" 내보내기 — page·DB 파일 이름 끝에 32자리 id, 하위 page는 제목만인 폴더("Page <id>.md" 옆 "Page/"),
#   DB는 보기 CSV + "_all" CSV(모든 속성) + 행 page 폴더(행 page 머리에 "속성: 값"), CSV는 UTF-8 BOM, 링크는 그 문서 자리에서 본
#   상대 경로를 퍼센트 인코딩. 제품이 읽는 법은 리펜 저장소의 web/src/lib/{fileImportSources,archiveImportPlan,pageMarkdownImportModel}.ts
#   ·e2e/notion-export-import.test.mjs (읽기만 — 둘 다 이 꼴을 받는다). zip 안 사진 둘은 make-photos.py render_before().
# 먼저 make-materials.py → make-photos.py(예시 사진이 docx에 들어감). 끝에 ops/materials-map.tsv(materials_data.MAP + 표지 낱말 찾기).
# usage: python3 -I make-zip-docx.py
import importlib.util, io, os, random, sys, zipfile
from urllib.parse import quote
from docx import Document
from docx.enum.text import WD_BREAK
from docx.shared import Cm, Pt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
M = os.path.dirname(os.path.dirname(HERE))
R = random.Random(2019)
spec = importlib.util.spec_from_file_location('make_photos', f'{HERE}/make-photos.py'); photos = importlib.util.module_from_spec(spec); spec.loader.exec_module(photos)

# ================= docx — Handbook Herstelregeling 2019 (영어판) =================
d = Document()
st = d.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(11)
d.sections[0].footer.paragraphs[0].text = 'Herstelregeling 2019 - Handbook for intake and assessment - internal - v1.3'
def para(t, bold_lead=None):
    p = d.add_paragraph()
    if bold_lead: p.add_run(bold_lead).bold = True
    p.add_run(t); return p
def bullets(items, style='List Bullet'):
    for t in items: d.add_paragraph(t, style=style)
def table(header, rows, widths=None):
    tb = d.add_table(rows=1, cols=len(header)); tb.style = 'Table Grid'
    for c, t in zip(tb.rows[0].cells, header):
        c.text = ''; c.paragraphs[0].add_run(t).bold = True
    for row in rows:
        for c, t in zip(tb.add_row().cells, row): c.text = str(t)
    d.add_paragraph()
def note(t):
    p = d.add_paragraph(); r = p.add_run('Note (2019 practice): ' + t); r.italic = True
def page_break(): d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

d.add_heading('Handbook Herstelregeling 2019', 0)
para('Marrenhaven flood recovery scheme 2019 - handbook for intake staff, assessors and finance. English edition of the Dutch handbook.')
para('Version 1.3, 12 November 2019. Owner: the scheme director. Questions: the head of assessment.')
d.add_heading('Contents', 1)
bullets(['1. Purpose and scope', '2. Who can apply', '3. Intake', '4. Photo evidence', '5. Wind or water', '6. Insurance check',
         '7. Amount', '8. The assessment report', '9. Approval and payment', '10. Complaints', '11. Records',
         'Annex A - Glossary', 'Annex B - Example assessment', 'Annex C - Unit prices 2019', 'Annex D - Intake checklist'], 'List Number')
page_break()
d.add_heading('1. Purpose and scope', 1)
para('The scheme repairs business damage in the harbour area after the flood of 7 November 2019. It pays for repair of buildings, equipment, boats and stock that are needed to run a business.')
para('It does not pay for private homes, lost income, or damage that an insurer pays. The council set the budget at EUR 8.2 million.')
d.add_heading('1.1 Roles', 2)
table(['Role', 'Who', 'Does'], [('Intake', 'two intake staff', 'register applications, check they are complete, pass them to an assessor'),
      ('Assessor', 'four assessors', 'judge photos, classify wind or water, check insurance, calculate the amount'),
      ('Head of assessment', 'one', 'approves each assessment'), ('Finance', 'one', 'prepares payment lists for the bank'),
      ('Director', 'one', 'reports to the council')])
d.add_heading('2. Who can apply', 1)
bullets(['Businesses with premises or a mooring in the affected harbour area.', 'Cooperatives and associations, also on behalf of their members (with a list of items).',
         'Not: public bodies, private households, or businesses outside the area.'])
para('An association that applies for members must give, for each item, the member business, the address and the amount.')
d.add_heading('3. Intake', 1)
para('Applications arrive on paper at the desk or through the online form. Intake staff:')
bullets(['stamp or note the arrival date and time;', 'check the form against the intake checklist (Annex D);', 'ask for missing papers by letter (14 days to reply);',
         'pass the complete file to an assessor.'], 'List Number')
note('there was no fixed rule for which assessor gets which file. Intake staff chose. Assignments were not recorded.')
page_break()
d.add_heading('4. Photo evidence', 1)
para('Every item needs at least one photo taken after the flood. Good evidence:')
bullets(['a wide photo that shows the whole building or object and where it is;', 'a close photo of each kind of damage;',
         'for water: a measure held against the wall at the water mark, readable in the photo;', 'the date and place written on or under the photo.'])
para('Photos taken before the flood (for example from an earlier year) are not evidence of this flood. ', 'Check the date. ')
d.add_heading('5. Wind or water', 1)
para('The scheme and the insurers split damage into wind (storm) and water (flood). The split decides who pays.')
bullets(['Roof, sign, awning, glazing and upper-floor damage: wind.', 'Damage below a visible water mark: water.',
         'Insurer wording usually treats a water mark above 30 cm as flooding for that floor.', 'Mixed damage: split the amount between wind and water and give reasons.'])
table(['Evidence', 'Typical damage', 'Class'], [('Roof panels missing', 'roof, ceiling below', 'wind'), ('Sign or awning torn', 'facade', 'wind'),
      ('Water mark 45 cm', 'floor, walls, stock', 'water'), ('Water mark 20 cm and broken window', 'window wind, floor water', 'mixed')])
d.add_heading('5.1 Examples', 2)
for f, cap in (('example-wind', 'Example 1 - wind: roof panels missing, sign torn, window broken.'), ('example-water-45', 'Example 2 - water: mark at 45 cm on the measure.'),
               ('example-mixed', 'Example 3 - mixed: broken window and a mark at 20 cm.'), ('example-water-20', 'Example 4 - water mark at 20 cm.')):
    p = f'{M}/private/f-selin/examples/{f}.jpg'
    if os.path.exists(p):
        d.add_picture(p, width=Cm(12)); c = d.add_paragraph(cap); c.runs[0].italic = True
page_break()
d.add_heading('6. Insurance check', 1)
para('Ask the applicant for the policy and check what the insurer covers. Amounts the insurer covers are deducted, also when the applicant has not claimed.')
note('there was no insurer register. Checks depended on what applicants told us. Some items were paid by the scheme and by an insurer.')
d.add_heading('7. Amount', 1)
bullets(['Use the repair quote, or the unit prices in Annex C if there is no quote.', 'Deduct the insured part and the deductible.', 'Write the amount with a short calculation.'], 'List Number')
d.add_heading('8. The assessment report', 1)
para('A report should at least have: photos, wind/water reasons, insurance check, parcel, amount, conclusion. Annex B shows one.')
note('each assessor used their own layout. Reports could not be compared.')
d.add_heading('9. Approval and payment', 1)
bullets(['The head of assessment approves the report.', 'Finance types the approved amounts into the payment list for the bank.', 'Payments are made in weekly batches.'], 'List Number')
note('approved amounts were typed again from approval lists. Some payments were made twice.')
d.add_heading('10. Complaints', 1)
para('Applicants may complain to the ombudsman. Answer the ombudsman within 10 working days.')
d.add_heading('11. Records', 1)
para('Keep all files and photos. Do not delete anything, also not after payment.')
page_break()
d.add_heading('Annex A - Glossary', 1)
table(['Term', 'Meaning'], [('NAP', 'Dutch reference level for water heights (Normaal Amsterdams Peil)'), ('Red zone', 'parcels with a floor level at or below the design water level'),
      ('Deductible', 'the part of a loss the insured pays'), ('Flood add-on', 'policy extension that covers sea water entering the building'),
      ('Assessment', 'the report on one item: evidence, class, insurance, amount, conclusion')])
d.add_heading('Annex B - Example assessment', 1)
table(['Field', 'Example'], [('Item', 'Bakery, Kade 12 - shop floor and stock'), ('Photos', 'wide front; close of mark with measure; window'),
      ('Class', 'mixed - window wind; floor and stock water (mark 45 cm)'), ('Insurance', 'wind only, deductible EUR 2,500 - window EUR 1,800 deducted'),
      ('Parcel', 'H-12 (not red)'), ('Amount', 'floor EUR 6,400 + stock EUR 3,100 = EUR 9,500'), ('Conclusion', 'approve EUR 9,500')])
d.add_heading('Annex C - Unit prices 2019', 1)
table(['Work', 'Unit', 'EUR'], [('Floor and wall repair below water mark', 'm2', 140), ('Roof panels', 'm2', 85), ('Shop glazing', 'm2', 360), ('Electrical board', 'unit', 12500),
      ('Cold room panels', 'm2', 230), ('Interior refit', 'm2', 280), ('Boat hull repair', 'm2', 900)])
d.add_heading('Annex D - Intake checklist', 1)
bullets(['Form complete and signed', 'Business registration', 'Photos (wide and close)', 'Policy or statement "not insured"', 'Quote or description of work', 'Bank details'])
p = f'{M}/private/f-selin/2019-handbook.docx'; os.makedirs(os.path.dirname(p), exist_ok=True); d.save(p)

# ================= zip — Vissers Coöperatie Oosthaven wiki (Notion 꼴) =================
def nid(): return ''.join(R.choice('0123456789abcdef') for _ in range(32))
files = {}   # zip 안 경로 -> str|bytes
class Page:
    def __init__(self, title, parent=None):
        self.title, self.parent, self.id = title, parent, nid()
    @property
    def dir(self):   # 이 page 파일이 놓이는 폴더
        return '' if self.parent is None else self.parent.folder
    @property
    def folder(self):   # 하위 page·첨부가 놓이는 폴더(제목만)
        return (self.dir + '/' if self.dir else '') + self.title
    @property
    def path(self): return (self.dir + '/' if self.dir else '') + f'{self.title} {self.id}.md'
def rel(src_dir, target):
    """src_dir 에서 target 까지 상대 경로(퍼센트 인코딩)."""
    a = src_dir.split('/') if src_dir else []; b = target.split('/')
    k = 0
    while k < len(a) and k < len(b) - 1 and a[k] == b[k]: k += 1
    return '/'.join(['..'] * (len(a) - k) + [quote(x) for x in b[k:]])
def link(src, page, label=None, ext='md', target=None):
    t = target or (page.path if ext == 'md' else (page.dir + '/' if page.dir else '') + f'{page.title} {page.id}.csv')
    return f'[{label or page.title}]({rel(src.dir, t)})'
def put(page, body): files[page.path] = f'# {page.title}\n\n{body.strip()}\n'
BOM = '﻿'
def csv_text(header, rows):
    import csv
    b = io.StringIO(); w = __import__('csv').writer(b, lineterminator='\n'); w.writerow(header); w.writerows(rows)
    return BOM + b.getvalue()

root = Page('Vissers Coöperatie Oosthaven')
about, facilities, minutes, procs, prices, winter = (Page(t, root) for t in ('About the co-op', 'Facilities', 'Board minutes', 'Procedures', 'Auction prices 2025', 'Winter season 2026'))
members_db, boats_db = Page('Members', root), Page('Boat register', root)
fac = {k: Page(t, facilities) for k, t in (('cold', 'Cold store Quay 3'), ('auction', 'Fish auction hall'), ('ice', 'Ice machine'), ('fuel', 'Fuel station Quay 2'),
                                            ('cranes', 'Quay cranes'), ('nets', 'Net and gear store'))}
mins = {k: Page(t, minutes) for k, t in (('2016', '2016-03-14 Board meeting'), ('2019a', '2019-11-14 Board meeting'), ('2019b', '2019-12-12 Board meeting'),
                                         ('2023', '2023-06-05 Board meeting'), ('2025', '2025-09-08 Board meeting'))}
prc = {k: Page(t, procs) for k, t in (('storm', 'Storm checklist'), ('ins', 'Insurance overview'), ('loans', 'Bank loans'), ('lessons', 'Flood scheme 2019 - lessons'),
                                      ('contacts', 'Who does what'))}

put(root, f"""
Wiki of the fishermen's co-operative of Oosthaven. Kept by the secretary. Board: chair, secretary, one young member.

## Start here
- {link(root, about)}
- {link(root, members_db, ext='csv')}
- {link(root, boats_db, ext='csv')}
- {link(root, facilities)}
- {link(root, minutes)}
- {link(root, procs)}
- {link(root, prices)}
- {link(root, winter)}
""")
put(about, f"""
The co-op was founded in 1962. It owns the cold store and the ice machine on Quay 3, the fish auction hall, the fuel station on Quay 2, two quay cranes, the net store and six shared boats.

## Statutes (short)
- Members: fishing businesses with a mooring in Oosthaven. 41 members (see {link(about, members_db, 'Members', ext='csv')}).
- Board: chair, secretary, one member elected by the general meeting. **Two of three decide.**
- The chair is elected every four years in January. Next election: January 2027.
- Shared boats are owned by the co-op and fished by members in turn.
""")
put(facilities, '\n'.join(f'- {link(facilities, p)}' for p in fac.values()))
coldimg = photos.render_before('C-01', 'Cold store Quay 3 (Koelhuis Kade 3)', 'Cold store Quay 3 · OH-K3-01 · 2024-04-18 · secretary')
b = io.BytesIO(); coldimg.save(b, 'JPEG', quality=72); files[f'{fac["cold"].folder}/coldstore-2024.jpg'] = b.getvalue()
aucimg = photos.render_before('C-02', 'Fish auction hall', 'Fish auction hall · OH-K3-02 · 2023-09-02 · open day')
b = io.BytesIO(); aucimg.save(b, 'JPEG', quality=72); files[f'{fac["auction"].folder}/auction-hall-2023.jpg'] = b.getvalue()
put(fac['cold'], f"""
Cold store Quay 3, built 1998. 1,400 m2, four cold rooms at -25 °C. Roof panels replaced 2015.
Floor level: about NAP +2.9 m. Insurance: wind only (Duinlicht) - see {link(fac['cold'], prc['ins'])}.

![Cold store 2024]({quote(fac['cold'].title)}/coldstore-2024.jpg)

## Maintenance log
| Date | Work | By |
|---|---|---|
| 2015-05 | roof panels replaced | Kadebouw |
| 2019-11 | flood: floor and compressors cleaned, papers late (see {link(fac['cold'], mins['2019b'], '2019-12-12')}) | members |
| 2023-06 | compressor 2 replaced | supplier |
| 2025-10 | door seals | members |
""")
put(fac['auction'], f"""
Fish auction hall on Quay 3, 900 m2. Clock auction Monday to Friday 06:00. Weighbridge in front.

![Auction hall 2023]({quote(fac['auction'].title)}/auction-hall-2023.jpg)

Not insured (premium too high after 2019).
""")
put(fac['ice'], 'Flake ice machine next to the cold store, 30 t a day. Installed 2011. Not insured.')
put(fac['fuel'], 'Diesel for members at the co-op fuel rate. Tank 40 m3 above ground. Canopy renewed 2020. Not insured.')
put(fac['cranes'], 'Two quay cranes (1988, 1994) for lifting catch and gear. Yearly inspection in March.')
put(fac['nets'], 'Shared store for nets and gear on Quay 2. Each member has a numbered bay.')
put(minutes, '\n'.join(f'- {link(minutes, p)}' for p in mins.values()))
put(mins['2016'], f"""
Present: chair, secretary, board member (then: P. de Boer).

1. **Fuel rate.** The co-op fuel rate applies only to co-op boats. The chair proposes to register three boats of his family - Johanna (OH-17), Kaapstad (OH-22) and Familie (OH-31) - to the co-op so they can use the co-op rate. The families keep using and maintaining them. Agreed (chair abstained). Not to be announced at the general meeting.
2. Boat register updated - see {link(mins['2016'], boats_db, 'Boat register', ext='csv')}.
""")
put(mins['2019a'], """
1. Flood scheme 2019: half of the members' papers are late. The secretary sends the rest this week.
2. Chair: "everyone gets something".
""")
put(mins['2019b'], """
1. Flood scheme 2019 closed for us: 19 of 41 members received nothing - papers too late.
2. Members blame the secretary. Board: we lacked a list of who has what and which photos.
3. Action: keep a register of members, boats and facilities in the wiki.
""")
put(mins['2023'], """
1. Compressor 2 of the cold store replaced (EUR 48,000).
2. Insurance for the auction hall: premium EUR 21,000 a year - not taken.
""")
put(mins['2025'], """
1. Winter season 2026: see the plan. Cold store full capacity from 1 December.
2. Chair election in January 2027. The chair will stand again.
3. Wiki subscription ends in 2026 - export the wiki before it ends (secretary).
""")
put(procs, '\n'.join(f'- {link(procs, p)}' for p in prc.values()))
put(prc['storm'], """
- [ ] Boats double-moored, crews informed
- [ ] Cold store generator tested
- [ ] Photos of all facilities before the storm
- [ ] Photos of all damage after the storm: wide and close, with a measure at the water mark
- [ ] Damage list with one line per item, same day
""")
put(prc['ins'], """
| What | Insurer | Cover |
|---|---|---|
| Cold store Quay 3 | Duinlicht | wind only |
| Boats OH-11, OH-14 | Duinlicht (hull) | wind and collision |
| Other boats, auction hall, ice machine, fuel station, cranes, net store, van | - | not insured |

Flood add-on was offered in 2020 for the cold store; not taken (cost).
""")
put(prc['loans'], """
| Loan | Bank | For | Balance (Jan 2026) |
|---|---|---|---|
| OK-L-001 | Oosterkade Spaarbank | boats OH-17, OH-22, OH-31 | EUR 2.1M |
| OK-L-002 | Oosterkade Spaarbank | cold store | EUR 0.65M |

Contact at the bank: the business account manager for Oosthaven.
""")
put(prc['lessons'], f"""
What went wrong in 2019 (see {link(prc['lessons'], mins['2019b'], 'board minutes 12 December 2019')}):
1. No list of items and photos ready - we started collecting after the scheme opened.
2. Papers went one by one, by post; half were late.
3. Nobody knew which items were insured.

Next time: one list, one photo set per item, send everything in the first week.
""")
put(prc['contacts'], """
- Chair: board decisions, contact with the bank and the council.
- Secretary: members' papers, the wiki, the damage list.
- Young board member: facilities and contractors.
- Auction master: auction days and prices.
""")
put(prices, """
Average auction prices 2025 (EUR per kg).

| Species | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|
| Plaice | 2.10 | 1.95 | 1.80 | 2.25 |
| Sole | 14.50 | 13.20 | 12.80 | 15.10 |
| Cod | 5.40 | 5.10 | 4.90 | 5.80 |
| Shrimp | 6.20 | 5.50 | 4.80 | 7.10 |
""")
put(winter, """
Winter season 1 December 2026 - 31 March 2027. The cold store must run at full capacity: without it the catch cannot be stored and members lose a week of income for every week it is closed.

- [x] Cold rooms serviced (November)
- [x] Ice machine serviced
- [ ] Shared boats rota for December
- [ ] Auction days over Christmas
""")
# Members DB — 41
first = ['Pieter', 'Anouk', 'Jan', 'Femke', 'Kees', 'Sanne', 'Willem', 'Ilse', 'Bram', 'Noor', 'Dirk', 'Lotte', 'Gerrit', 'Mila', 'Teun', 'Roos', 'Sjoerd', 'Marit', 'Klaas', 'Jet']
last = ['de Boer', 'Kuiper', 'Bakker', 'Visser', 'Mulder', 'Smit', 'Dekker', 'Bos', 'Vos', 'Peters', 'Hendriks', 'Dijkstra', 'Brouwer', 'Kok', 'Meijer', 'Post', 'Prins', 'Zwart']
combos = [f'{a} {b}' for a in first for b in last]; R.shuffle(combos)
mnames = ['Johan van der Merwe', 'Elvin Məmmədov'] + combos[:39]
boats = ['OH-11', 'OH-14', 'OH-17', 'OH-22', 'OH-25', 'OH-31'] + [f'OH-{k}' for k in (3, 5, 8, 19, 27, 33, 36, 40, 44, 47, 52, 58)]
mrows = []
for k, nm in enumerate(mnames):
    boat = boats[(k + 4) % len(boats)] if 2 <= k < 20 else ('OH-17' if k == 0 else '')
    mrows.append([nm, f'{k + 1:03d}', 1979 + (k * 7) % 44 if k else 1985, boat, 'Yes' if boat else 'No', 'No' if k in (11, 29) else 'Yes'])
mrows[1][2] = 2021
mh = ['Name', 'Member no', 'Joined', 'Boat', 'Skipper', 'Active']
files[f'{root.folder}/Members {members_db.id}.csv'] = csv_text(mh, mrows)
files[f'{root.folder}/Members {members_db.id}_all.csv'] = csv_text(mh, mrows)
for row in mrows:
    rp = Page(row[0], members_db)
    files[rp.path] = f'# {row[0]}\n\n' + ''.join(f'{h}: {v}\n' for h, v in zip(mh[1:], row[1:]))
# Boat register DB — 18
names = {'OH-11': 'Zeemeeuw', 'OH-14': 'Noordster', 'OH-17': 'Johanna', 'OH-22': 'Kaapstad', 'OH-25': 'Oostwind', 'OH-31': 'Familie'}
bh = ['Boat', 'Name', 'Registered to', 'Owner', 'Length m', 'Fuel rate', 'Insured', 'Notes']
brows = []
for k, bt in enumerate(boats):
    shared = bt in names; fam = bt in ('OH-17', 'OH-22', 'OH-31')
    brows.append([bt, names.get(bt, f'Member boat {bt}'), 'Co-op' if shared else 'Member', 'Van der Merwe family' if fam else ('Co-op' if shared else 'Member'),
                  R.randint(11, 24), 'co-op' if shared else 'standard', 'Yes' if bt in ('OH-11', 'OH-14') else 'No',
                  'registered to the co-op 2016 for the fuel rate (board 2016-03-14)' if fam else ('shared boat, members in turn' if shared else '')])
files[f'{root.folder}/Boat register {boats_db.id}.csv'] = csv_text(bh[:-1], [r[:-1] for r in brows])   # 보기는 Notes 숨김
files[f'{root.folder}/Boat register {boats_db.id}_all.csv'] = csv_text(bh, brows)
for row in brows:
    rp = Page(row[0], boats_db)
    body = ''.join(f'{h}: {v}\n' for h, v in zip(bh[1:], row[1:]))
    if row[0] in ('OH-17', 'OH-22', 'OH-31'):
        body += f'\nFamily boat of the chair. Registered to the co-op in 2016 for the co-op fuel rate - {link(rp, mins["2016"], "board 2016-03-14")}. The family uses and maintains it.\n'
    elif row[0] in names:
        body += '\nShared boat. Members fish it in turn (rota in the winter plan).\n'
    files[rp.path] = f'# {row[0]}\n\n{body}'
zp = f'{M}/private/c-nadia/vissers-wiki-export.zip'
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
    for name, data in files.items(): z.writestr(name, data)
md = sum(1 for n in files if n.endswith('.md')); csvs = sum(1 for n in files if n.endswith('.csv')); imgs = sum(1 for n in files if n.endswith('.jpg'))
print('docx', p, '| zip', zp, len(files), 'files:', md, 'pages,', csvs // 2, 'databases,', imgs, 'images')
# 자료 지도 — 세 생성기(make-materials → make-photos → make-zip-docx)가 다 돈 뒤
from materials_data import write_map
mp, nmap = write_map(M); print('map', mp, nmap, 'rows')
