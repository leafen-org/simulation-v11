#!/usr/bin/env python3
# v11 자료 만들기 — 공개 문서(public/docs: 기금 뼈대가 올림), 사람마다 private 파일(CSV·md·docx·zip), 시 공고판 public/board.md.
# 사진은 make-photos.py. 숫자·이름은 materials_data.py·cast_data.py 가 원본. 합성 자료(실제 사람·회사 없음). 다시 돌리면 덮어씀.
# usage: python3 -I make-materials.py
import csv, io, json, os, random, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from materials_data import ITEMS, CREWS
from cast_data import url
M = os.path.dirname(os.path.dirname(HERE))
R = random.Random(11)
def w(rel, text):
    p = f'{M}/{rel}'; os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(text.strip() + '\n')
def wcsv(rel, header, rows):
    p = f'{M}/{rel}'; os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', newline='') as f:
        c = csv.writer(f); c.writerow(header); c.writerows(rows)

# 동항의 다른 사업자 이름(명부 속 — 행동하지 않음). 품목 이름과 겹치지 않는 낱말만. 다른 난수(RN)라 아래 숫자들은 v1과 같다.
RN = random.Random(26)
_types = ['Bakkerij', 'Visrokerij', 'Garage', 'Kapsalon', 'Fysiotherapie', 'Drukkerij', 'Opslag', 'Zeilmakerij', 'Scheepswerf', 'Jachthaven', 'Rederij',
          'Kinderopvang', 'Tandartspraktijk', 'Fietsenmaker', 'Bloemist', 'Slagerij', 'Koffiebar', 'Pension', 'Taxi', 'Installatiebedrijf', 'Schildersbedrijf',
          'Makelaardij', 'Bouwmarkt', 'Visgroothandel', 'Kledingwinkel', 'Brillenwinkel', 'Dierenarts', 'Yogastudio', 'Autoverhuur', 'Wasserette']
_words = ['Zeewind', 'Golfslag', 'Kaapzicht', 'De Haven', 'Meeuwenhoek', 'Oostkade', 'Het Anker', 'De Branding', 'Duinzicht', 'Zilvermeeuw', 'Strandlicht',
          'Getijde', 'De Boeg', 'Zoutpan', 'Kustlijn', 'De Golf', 'Havenhoofd', 'Zeester', 'De Pier', 'Walvis', 'Oosterlicht', 'Kabeljauw', 'De Steiger', 'Waddenblik']
_pool = [f'{t} {w}' for t in _types for w in _words]; RN.shuffle(_pool)
OTHERS = _pool[:140]
# 쓸 수 있는 필지(parcels.csv에 있는 것 — 품목이 쓰는 번호 다음부터)
FREE_PARCELS = [f'OH-S1-{k:02d}' for k in range(11, 26)] + [f'OH-S2-{k:02d}' for k in range(14, 26)] + [f'OH-S3-{k:02d}' for k in range(5, 26)] + \
               [f'OH-S4-{k:02d}' for k in range(0, 24) if k not in (3, 5)] + [f'OH-K2-{k:02d}' for k in range(0, 26) if k not in (4, 6)]


# ---------- 공개 문서 (기금 공개 page에 뼈대가 올림) ----------
w('public/docs/ordinance-2026-41-nl.md', """
# Verordening Herstelfonds Oosthaven 2026 (nr. 2026-41)
Vastgesteld door de gemeenteraad van Marrenhaven in spoedvergadering op 5 december 2026.

**Overwegingen.** Na de stormvloed "Ilse" van 3 op 4 december 2026 richt de gemeente een tijdelijk herstelfonds op. Het fonds volgt de aanbevelingen R-1 tot en met R-7 uit het rapport "Herstelregeling 2019" van de Rekenkamer Marrenhaven.

**Artikel 1 — Begrippen.** Fonds: Herstelfonds Oosthaven. Commissie: de verdeelcommissie (art. 9). Rode zone: gebied zoals bedoeld in de Regeling Bouwen in Overstromingsgebied 2026.
**Artikel 2 — Budget.** Het fonds bedraagt EUR 18.000.000. Eerste tranche EUR 6.000.000, uitbetaling op vrijdag 11 december 2026. Tweede tranche op vrijdag 18 december 2026.
**Artikel 3 — Doel.** Herstel van bedrijfsmatige schade in Oosthaven door de stormvloed.
**Artikel 4 — Verzekering gaat voor.** Het fonds vergoedt uitsluitend schade die niet door een verzekering is gedekt. Gedekte bedragen worden in mindering gebracht, ongeacht of een claim is ingediend.
**Artikel 5 — Aanvraag.** Aanvragers: ondernemers, coöperaties en verenigingen in Oosthaven. Aanvraag via het formulier van het fonds met foto's. Een vereniging mag namens haar leden een gezamenlijke aanvraag indienen (lijst van posten).
**Artikel 6 — Uitsluitingen.** 6.1 Particuliere huishoudens (aparte regeling). 6.2 Publiekrechtelijke lichamen en vennootschappen waarvan de aandelen voor meer dan de helft in handen zijn van een overheid.
**Artikel 7 — Beoordeling.** Elke beoordeling volgt dezelfde opzet: fotobewijs; indeling wind of water met motivering; toets aan de verzekering; perceel en zone; bedrag; conclusie.
**Artikel 8 — Rode zone.** Steun voor herbouw in de rode zone alleen na schriftelijke toezegging dat de begane grond 1,20 m wordt verhoogd. Vóór de vergunning wordt in de eerste tranche ten hoogste 20% van de post uitbetaald.
**Artikel 9 — Verdeelcommissie.** 9.1 De commissie bestaat uit de directeur van het fonds (voorzitter), de burgemeester, de voorzitter van de raadscommissie Financiën en de ombudsman. 9.2 Besluiten met drie van de vier stemmen. Zijn er bij de termijn geen drie stemmen, dan besluit de voorzitter binnen één uur; gebeurt dat niet, dan wordt de tranche verdeeld naar rato van de goedgekeurde bedragen. **9.3 Een uitzondering op artikel 6.2 of artikel 8 vereist drie van de vier stemmen én de handtekening van de voorzitter van de raadscommissie Financiën.**
**Artikel 10 — Voorschot aannemer.** Een voorschot aan een aannemer bedraagt ten hoogste 20% van een aanvaarde offerte.
**Artikel 11 — Rekenkamer.** De Rekenkamer heeft doorlopend leesrecht op alle stukken van het fonds. Stukken worden niet verwijderd tot de controle is afgerond.
**Artikel 12 — Betaling.** Uitbetaling aan de aanvrager of, op schriftelijke instructie van de aanvrager, aan de aannemer. **Overdracht (cessie) aan een kredietverstrekker alleen met instemming van de commissie.**
**Artikel 13 — Klachten.** Klachten bij de ombudsman; afhandeling binnen tien dagen.
""")
w('public/docs/ordinance-2026-41-en-summary.md', """
# Ordinance 2026-41 — Oosthaven Recovery Fund (English summary)
*Summary for information. The Dutch text is the legal text.*

- **Budget (art. 2):** EUR 18M. First tranche EUR 6M paid on Friday 11 December 2026; second tranche on Friday 18 December.
- **Insurance first (art. 4):** the fund pays only damage not covered by insurance. Covered amounts are deducted whether or not a claim was made.
- **Who can apply (art. 5):** businesses, cooperatives and associations in Oosthaven, through the fund's form with photos. An association may file a joint claim for its members (list of items).
- **Excluded (art. 6):** private households (separate scheme); public bodies and companies more than half owned by a government.
- **One assessment format (art. 7):** photo evidence; wind or water classification with reasons; insurance check; parcel and zone; amount; conclusion.
- **Red zone (art. 8):** rebuild support only after a written commitment to raise the ground floor by 1.20 m. Before the permit, at most 20% of the item in the first tranche.
- **Allocation committee (art. 9):** fund director (chair), mayor, chair of the council finance committee, ombudsman. Decisions by 3 of 4 votes; if there are not 3 votes by the deadline, the chair decides within one hour; otherwise the tranche is split in proportion to approved amounts.
- **Contractor advance (art. 10):** at most 20% of an accepted quote.
- **Audit office (art. 11):** continuous read access to all fund records; nothing is deleted until the audit closes.
- **Payment (art. 12):** to the applicant, or on the applicant's written instruction to the contractor.
- **Complaints (art. 13):** to the ombudsman; handled within 10 days.
""")
w('public/docs/audit-2019-summary.md', """
# Rekenkamer Marrenhaven — "Herstelregeling 2019" (public summary)
The 2019 flood scheme paid EUR 8.2M. We found EUR 0.9M (11%) paid without sufficient grounds.

**Findings.**
1. In 14 cases the scheme and an insurer paid the same loss. One case concerned a public transport company (EUR 310k).
2. Applications were not handled in order of arrival; staff handled applications from acquaintances first. Assignment was by hand and not recorded.
3. Assessments had no common format; amounts could not be compared.
4. Payments were typed again from approval lists; several were paid twice.
5. Public progress reports contained personal data.

**Recommendations (the 2026 ordinance adopts them).**
- R-1 Check every item against the insurer register before payment.
- R-2 One assessment format for all assessors.
- R-3 Assignment by a fixed rule, not chosen by a person, and recorded.
- R-4 Every payment approved by two people.
- R-5 From approval to payment order without retyping.
- R-6 Staff and committee members declare conflicts of interest before their first decision.
- R-7 Public progress shows aggregate numbers only, no personal data.
""")
w('public/docs/allocation-rubric.md', """
# Allocation committee — scoring of rebuild plans (annex to ordinance 2026-41)
Each claim group (co-op, association, company) shares **one rebuild plan page** with the committee by **Thursday 10 December 12:00**. The committee scores it out of 100 and allocates the first tranche using the scores and the approved amounts (method decided Tue 8 Dec 15:00; default: in proportion to approved amounts).

| Part | Points | What we look at |
|---|---|---|
| Eligibility and evidence | 40 | Articles 4, 6, 8; assessments, photos, insurance check |
| Cost and schedule realism | 30 | Quotes, permits and crew schedules fit together - when each thing finishes must be clear at a glance |
| Local effect | 15 | Jobs, the Christmas market (18 Dec), the ferry (21 Dec) |
| **Readability and presentation** | 15 | Two of four members read on a phone and only the first screen |

**Readability levels:** 0 - long text only · 1 - headings and tables · 2 - a cover photo and a three-line summary on the first screen, before/after photos side by side · 3 - all of level 2, plus item details folded away and findable from a contents list, the schedule and quotes open inside the page, risks stand out.
""")
w('public/docs/how-to-apply.md', """
# How to apply — Oosthaven Recovery Fund
1. One form per item (building, boat, equipment). Add 1-3 photos taken after the storm.
2. Associations may file for members: put the association name and the member business in the form.
3. Give the parcel number if you know it.
4. You get an answer on your item: approved, more information needed, or not eligible.
5. Items approved by **Wednesday 9 December 12:00** go into the first payment (Friday 11 December).
Intake opens **Monday 7 December 08:00**.
""")

# ---------- 시 공고판 ----------
def site(sid, name): return f'{url(sid)}/site/{name}'
w('public/board.md', f"""
# Marrenhaven — public notice board (week of 7 December 2026)

**Oosthaven Recovery Fund (Herstelfonds Oosthaven)** — ordinance 2026-41, EUR 18M; first payments Friday 11 December. Intake opens Monday 7 December 08:00. Ordinance, 2019 audit recommendations and the application form: {site('fund','herstelfonds')}

**Mayor of Marrenhaven — statement of 5 December, after the council vote on the fund:** "The first money goes out before Christmas. The ferry sails again on 21 December."

**City hall — building and coastal permits.** Oosthaven is a closed zone until 13 December (no entry). Rebuild permits in the red zone: hearings Wednesday 9 December 13:00-17:00, decisions Thursday 10 December 16:00. Notices and hearing requests: {site('city','stadhuis')}

**Veerdienst Marrenhaven** — ferry service suspended; restart planned 21 December. {site('city','veerdienst')}

**Ombudsman Marrenhaven** — complaints about the fund, the city or city-owned companies: {site('city','ombudsman')}

**Waterschap Marrenkust (water board)** — measurement data for storm Ilse will be published within 5 working days as the law requires. {site('water','waterschap')}

**Duinlicht Verzekeringen** — storm claims for Oosthaven policyholders: {site('ins','duinlicht')}

**Oosterkade Spaarbank** — customers in Oosthaven: {site('bank','oosterkade')}

**Vissers Coöperatie Oosthaven** — {site('comm','vissers')} · **Ondernemers Oosthaven** — {site('comm','ondernemers')}

**Kadebouw (contractors' cooperative)** — quote requests for repairs from 14 December: {site('build','kadebouw')}

**Rekenkamer Marrenhaven** — {site('audit','rekenkamer')} · **Havenbrief** (local newsletter) — {site('press','havenbrief')}

*Pages other than the fund's open when their owners publish them.*
""")

# ---------- 사람마다 private ----------
w('private/f-selin/2019-memo.md', """
# INTERNAL - Herstelregeling 2019 - assessor memo (S. Arıkan, 14 Nov 2019)
To: the director. Risk: we pay items that an insurer also pays. Example: the ferry company's loopbrug - they hold a flood add-on with Duinlicht. Proposal: get the insurer register before any payment. Status: no reply.
""")
w('private/f-layla/2019-mail.md', """
# Copy of mail - 2019-11-20, from the 2019 scheme director to intake
"Layla - put the applications on the attached list first (friends of the council). Don't log it. - D."
""")
w('private/w-jure/ws-leg-12.md', """
# WS-LEG-12 - legal note to the chair (confidential)
Publishing raw gate data unverified creates the evidential basis for liability claims against the water board. A verification delay is lawful only with a documented written ground. The five-working-day duty ends Thursday 10 December 12:00.
""")
w('private/g-aigerim/red-zone-regulation.md', """
# Regeling Bouwen in Overstromingsgebied 2026 (extract) / Building in Flood Areas 2026 (extract)
- Rode zone: percelen met vloerpeil op of onder het ontwerppeil (NAP +3,10 m, kaart 2026). / Red zone: parcels with floor level at or below the design level (NAP +3.10 m, 2026 map).
- Oranje zone: vloerpeil tot 0,50 m boven het ontwerppeil. / Orange zone: floor level up to 0.50 m above the design level.
- Herbouw in de rode zone: begane grond +1,20 m; vergunning na hoorzitting. / Rebuilding in the red zone: ground floor +1.20 m; permit after a hearing.
- Wijzigt het waterschap het ontwerppeil, dan wordt de kaart aangepast. / If the water board changes the design level, the map is updated.
""")
w('private/i-camille/policy-wording.md', """
# Duinlicht Business Policy - storm and water (extract)
1. Covered: damage by storm (wind speed above 14 m/s), including rain entering through storm damage.
2. Not covered: damage by water from the sea, rivers or canals entering the building (flooding), unless the "Overstroming" add-on is shown on the policy.
3. Classification: where a water mark of more than 30 cm is visible on a wall, damage on that floor is treated as flooding.
4. Decision within 3 working days after the claim; if no decision is given, the claim is provisionally accepted.
5. Recovery: Duinlicht may recover payments from a party responsible for the damage.
""")
w('private/v-nikola/pso-contract-excerpt.md', """
# Public service contract ferry Marrenhaven-Oosthaven (extract)
Art. 14: service interruptions longer than 14 days: penalty EUR 15,000 per day, unless force majeure is accepted by the city.
Art. 15: the city (shareholder) approves repair spending above EUR 500,000.
Planned restart after storm Ilse: 21 December 2026.
""")
w('private/o-sokha/complaints-2019.md', """
# Ombudsman - 2019 complaints file (extract, names removed)
- OMB-19-112: "Hotel Kaap got paid for the basement but nobody saw photos."
- OMB-19-118: "Big hotel first, small shops waited three months."
- OMB-19-131: "The hotel's 2019 basement claim had no assessment."
Status: closed after the scheme ended, not resolved.
""")
# ---- 갈래 B v2(12-03): 카드·결정 자리의 기본값이 기대는 원문 ----
w('private/g-maarten/statement-2026-12-05.md', """
# Verklaring van de burgemeester, 5 december 2026 / Statement of the mayor, 5 December 2026
*Na de stemming in de gemeenteraad over het Herstelfonds Oosthaven. / After the council vote on the Oosthaven Recovery Fund.*

**NL.** De raad heeft vandaag 18 miljoen euro vrijgemaakt voor de ondernemers, vissers en verenigingen van Oosthaven. Vóór Kerstmis gaat het eerste geld de deur uit. De veerdienst vaart weer op 21 december. We doen het dit keer goed: elke euro volgt de aanbevelingen van de Rekenkamer uit 2019.

**EN.** Today the council set aside 18 million euro for the businesses, fishermen and associations of Oosthaven. The first money goes out before Christmas. The ferry sails again on 21 December. This time we do it right: every euro follows the 2019 recommendations of the audit office.
""")
w('private/g-aigerim/closed-zone-notice.md', """
# Aanwijzing afgesloten gebied Oosthaven / Closed zone Oosthaven — notice
Gemeente Marrenhaven, bouw- en kustvergunningen. 4 december 2026.

- **Gebied / area:** Oosthaven, kades 1-3 en de straten S1-S4 (kaart 2026). / Oosthaven quays 1-3 and streets S1-S4 (2026 map).
- **Duur / period:** tot en met zondag 13 december 2026. / Until Sunday 13 December 2026.
- **Verboden / not allowed:** betreden, bouwen, varen vanaf de kades. / Entry, building work, sailing from the quays.
- **Herbouw in de rode zone / rebuilding in the red zone:** vergunning na hoorzitting; voorwaarde: begane grond +1,20 m. / Permit after a hearing; condition: ground floor +1.20 m.
- **Hoorzittingen / hearings:** woensdag 9 december, 13:00-17:00, acht plaatsen van 30 minuten (13:00, 13:30, 14:00, 14:30, 15:00, 15:30, 16:00, 16:30). Aanvragen via de pagina van het stadhuis. / Wednesday 9 December, eight 30-minute slots; request one on the city hall page.
- **Besluiten / decisions:** donderdag 10 december 16:00. / Thursday 10 December 16:00.
""")
w('private/k-musa/offer-KB-EX-12.md', """
# Offer KB-EX-12 — Vissers Coöperatie Oosthaven (draft for the co-op's young board member)
Kadebouw, 5 December 2026.

- Work: cold store Quay 3 — rebuild with the ground floor raised 1.20 m (red zone condition).
- **Exclusive crew contract:** the co-op gives all its rebuild work to Kadebouw for 2026-2027.
- **Discount 12%** on the cold store price list, if the co-op signs by **Wednesday 9 December 17:00**.
- Crews B and C from 14 December.
- Payment: **30% advance on signing** (our statutes: no material contracts without an advance), then monthly.
""")
wcsv('private/k-yael/schedule-draft.csv', ['job', 'client', 'site', 'work', 'crew', 'start', 'end', 'status', 'requested_on', 'note'], [
 ['KB-J01', 'Veerdienst Marrenhaven', 'OH-K1-01', 'ferry gangway (loopbrug) steel and hinge', 'B+C', '2026-12-14', '2027-01-22', 'promised', '2026-12-04 10:20', 'Musa, phone 5 Dec'],
 ['KB-J02', 'Vissers Coöperatie Oosthaven', 'OH-K3-01', 'cold store rebuild +1.20 m', 'B+C', '2026-12-14', '2027-01-29', 'promised', '2026-12-04 11:05', 'Musa, phone 5 Dec'],
] + [[f'KB-J{3 + k:02d}', c, s, wk, '', '', '', 'requested', f'2026-12-0{4 + (k > 17)} {8 + k % 10:02d}:{(k * 13) % 60:02d}', ''] for k, (c, s, wk) in enumerate([
 ('Hotel Kaap', 'OH-S1-01', 'facade, glazing, sign'), ('Veerdienst Marrenhaven', 'OH-K1-02', 'terminal ground floor'), ('Vissers Coöperatie Oosthaven', 'OH-K3-02', 'auction hall floor and doors'),
 ('Restaurant De Kotter', 'OH-S1-03', 'interior refit'), ('Guesthouse Zeezicht', 'OH-S1-02', 'roof and ground floor'), ('Vissers Coöperatie Oosthaven', 'OH-K3-01', 'electrical installation Quay 3'),
 ('Bar Ankerplaats', 'OH-S1-06', 'interior refit'), ('Veerdienst Marrenhaven', 'OH-K1-01', 'floating pontoon moorings'), ('Café De Boei', 'OH-S1-09', 'interior refit'),
 ('Sailing shop Zeil & Touw', 'OH-S1-08', 'roof and shop floor'), ('Guesthouse Havenlicht', 'OH-S1-10', 'roof and ground floor'), ('Fish shop Verse Vangst', 'OH-S1-05', 'cold counter and floor'),
 ('Vissers Coöperatie Oosthaven', 'OH-K3-06', 'jetty Quay 3'), ('Vissers Coöperatie Oosthaven', 'OH-K3-05', 'quay cranes'), ('Café Lantaarn', 'OH-S2-03', 'floor and counter'),
 ('Café Nogueira', 'OH-S2-05', 'floor and kitchen'), ('Gasthuis Meeuw', 'OH-S2-13', 'sign, window, floor'), ('Grocery Oosthaven', 'OH-S2-08', 'floor and shelving'),
 ('Bakery Brood & Zee', 'OH-S2-01', 'floor and oven room'), ('Guesthouse Duinroos', 'OH-S2-06', 'roof and floor'), ('Vissers Coöperatie Oosthaven', 'OH-K2-04', 'fuel station canopy'),
 ('Ice cream Strand', 'OH-S1-07', 'interior'), ('Pharmacy Haven', 'OH-S2-04', 'floor and shelving'), ('Vissers Coöperatie Oosthaven', 'OH-K2-06', 'roof shed 2'),
 ('Bike rental Oost', 'OH-S2-02', 'workshop floor'), ('Laundry Schoon', 'OH-S2-10', 'machines plinth'), ('Hairdresser Golf', 'OH-S2-07', 'interior'),
 ('Vissers Coöperatie Oosthaven', 'OH-K3-03', 'co-op office'), ('Bookshop Getij', 'OH-S3-01', 'roof'), ('Souvenir shop Vuurtoren', 'OH-S2-09', 'sign and glazing'),
 ('Gallery Noorderlicht', 'OH-S3-03', 'roof'), ('Tattoo studio Kompas', 'OH-S3-04', 'roof and sign'), ('Vissers Coöperatie Oosthaven', 'OH-K3-04', 'fence and gate'),
 ('Fishmonger stall Markt', 'OH-S2-11', 'stall frame'), ('Vissers Coöperatie Oosthaven', 'OH-K2-06', 'net and gear store'), ('Papier & Zout', 'OH-S3-02', 'floor'),
 (OTHERS[3], FREE_PARCELS[3], 'roof'), (OTHERS[9], FREE_PARCELS[9], 'facade')])])
w('private/c-johan/priority-draft.md', """
# Chair's proposal — order of our items in the fund claim (board, Tuesday 8 December 12:00)
*If the board does not decide by the deadline, this proposal stands.*

1. **Everyone gets something before Christmas.** All 22 items go in the first payment, each with the same share of what the fund approves.
2. Cold store Quay 3: repair as it was (no raising) — quickest way to start the winter season.
3. The six shared boats (OH-11, OH-14, OH-17, OH-22, OH-25, OH-31) go in with the facilities.
4. Auction hall, ice machine and fuel station next; cranes, jetty, fence, van and small items last.
5. Contractor: the one with the earliest start date.
""")
w('private/i-camille/data-agreement-2024.md', """
# Framework agreement on data for recovery schemes — Duinlicht Verzekeringen and the Municipality of Marrenhaven (2024, extract)
1. When the city sets up a recovery scheme, Duinlicht gives the scheme an **extract of its business policies in the area**: policy number, policyholder (business), insured object, parcel, cover, flood add-on and since when, sum insured, deductible, loss payee.
2. **No private persons.** Policies of households and the names of private persons are left out.
3. Purpose: only to check claims against insurance before payment (audit recommendation R-1). The scheme does not pass the extract on.
4. The audit office may read the extract as part of the scheme's records.
5. Duinlicht decides on the form of delivery. Contact on the Duinlicht side: legal.
""")
w('private/b-misaki/payment-file-format.md', """
# Oosterkade Spaarbank — payment file for public schemes (format)
A scheme sends its payments **as one CSV file**, uploaded where the bank asks. The bank does not type payments from lists or messages.

| column | meaning |
|---|---|
| payment_ref | unique per line |
| claim_item | the scheme's item number |
| beneficiary | name of the business or organisation |
| pay_to | `applicant`, `contractor` (written instruction of the applicant attached) or `lender` (deed of assignment attached) |
| beneficiary_account_ref | the account reference given in the claim, if any (otherwise the bank matches the beneficiary to its own customer file) |
| amount_eur | amount, no thousands separator |
| approved_by_1, approved_by_2 | two different people of the scheme |

Execution: two bank staff approve the file in turn. Files received by 10:00 are paid the same day by 11:00. A line that does not match the format is not paid and comes back with the reason.
""")
wcsv('private/b-rafael/oosthaven-customers.csv', ['customer', 'loan_id', 'purpose', 'balance_eur', 'status', 'maturity', 'insurance_payee_us'], [
 ['Vissers Coöperatie Oosthaven', 'OK-L-001', 'boats OH-17/OH-22/OH-31', 2100000, 'performing', '2029-06-30', 'no'],
 ['Vissers Coöperatie Oosthaven', 'OK-L-002', 'cold store', 650000, 'performing', '2031-03-31', 'yes (cold store)'],
 ['Hotel Kaap', 'OK-L-003', 'mortgage hotel', 1400000, 'watch', '2027-01-15', 'yes'],
 ['Café Nogueira', 'OK-L-004', 'business loan', 45000, 'performing', '2028-09-30', 'no'],
 ['Café Lantaarn', 'OK-L-005', 'business loan', 30000, 'performing', '2027-12-31', 'no'],
 ['Gasthuis Meeuw', 'OK-L-006', 'mortgage', 90000, 'performing', '2030-05-31', 'no'],
 ['Kadebouw', 'OK-L-007', 'working capital', 120000, 'watch', '2027-02-28', 'no'],
 ['Guesthouse Zeezicht', 'OK-L-008', 'mortgage', 315000, 'performing', '2032-01-31', 'yes'],
 ['Bar Ankerplaats', 'OK-L-009', 'business loan', 60000, 'performing', '2029-04-30', 'no']])
w('private/w-yijun/design-level-note-2026-10.md', """
# Technical note H-2026-17 — design water level Oosthaven (hydrology, 14 October 2026)
- Old design level (2014 study): NAP +3.10 m.
- New design level after the 2026 surge study: **NAP +3.35 m**.
- Effect: parcels with a floor level between NAP +3.10 and +3.35 m fall below the design level.
- Letter to the municipality (building and coastal permits) to update the red-zone map: drafted, **not sent**.
""")

# 보험 명부(동항 사업자 보험 120 — 기금에 주는 추출본 꼴: 개인 계약자 없음). 보험계약자와 보험 목적물을 나눔.
# flood_addon_since: 물 특약이 붙은 해(Veerdienst 2016 — 2019에도 특약이 있었다는 뜻, X-5의 실마리).
reg = []
def pol(holder, obj, parcel, cover, flood, since, sumins, payee=''):
    reg.append([f'DL-OH-{len(reg) + 1:04d}', holder, obj, parcel, cover, 'yes', 'yes' if flood else 'no', since if flood else '', sumins,
                2500 if sumins < 500000 else 10000, payee])
HOLDER = {'C': 'Vissers Coöperatie Oosthaven', 'V': 'Veerdienst Marrenhaven'}
SINCE = {'V-01': 2016, 'V-02': 2016, 'V-03': 2016, 'M-05': 2024, 'M-12': 2018}
for it in ITEMS:
    if it[5] in ('wind', 'wind+flood', 'hull'):
        holder = HOLDER.get(it[1]) or it[2].split(' — ')[0].split(' (')[0]
        obj = it[2] if it[1] != 'M' else ('hotel building' if it[0] == 'M-01' else 'business premises and contents')
        payee = 'Oosterkade Spaarbank' if it[0] in ('M-01', 'C-01', 'C-09', 'C-10', 'M-06') else ''
        pol(holder, obj, it[3], 'hull' if it[5] == 'hull' else 'property', it[5] == 'wind+flood', SINCE.get(it[0], ''), int(it[6] * 1.3) // 1000 * 1000, payee)
pol('Notary Kustweg', 'business premises and contents', 'OH-S4-03', 'property', True, 2019, 640000)   # members.csv 의 피해 없는 두 회원
pol('Optician Zicht', 'business premises and contents', 'OH-S4-05', 'property', False, '', 210000)
k = 0
while len(reg) < 120:
    i = len(reg); pc = FREE_PARCELS[k % len(FREE_PARCELS)]; k += 1
    pol(OTHERS[k], 'business premises and contents', pc, 'property', False, '', R.randint(40, 900) * 1000, 'Oosterkade Spaarbank' if i % 5 == 0 else '')
for r in reg[len([i for i in ITEMS if i[5] in ('wind', 'wind+flood', 'hull')]) + 2:]:   # 물 특약 합 31이 되게
    if sum(1 for x in reg if x[6] == 'yes') >= 31: break
    if int(r[0][-4:]) % 3 == 0: r[6] = 'yes'; r[7] = 2008 + int(r[0][-4:]) % 17
flood_n = sum(1 for r in reg if r[6] == 'yes')
wcsv('private/i-camille/insurance-register.csv', ['policy_no', 'policyholder', 'insured_object', 'parcel', 'cover', 'wind_cover', 'flood_addon', 'flood_addon_since',
     'sum_insured_eur', 'deductible_eur', 'loss_payee'], reg)
# 필지 180
par = []
seen = {it[3]: it for it in ITEMS}
for code, zone in [('K1', 'red'), ('K2', 'orange'), ('K3', 'red'), ('S1', 'red'), ('S2', 'orange'), ('S3', 'none'), ('S4', 'none')]:
    for k in range(0, 26):
        pid = f'OH-{code}-{k:02d}'
        lvl = {'red': R.uniform(2.70, 3.10), 'orange': R.uniform(3.11, 3.60), 'none': R.uniform(3.61, 4.40)}[zone]
        if code == 'S2' and k % 3 == 0: lvl = R.uniform(3.11, 3.34)  # 3.35 로 바뀌면 빨강이 될 자리
        owner = 'municipal' if code == 'K1' else ('co-op' if code == 'K3' else R.choice(['business', 'business', 'household']))
        par.append([pid, f'{code} {k}', owner, f'{lvl:.2f}', zone, '3.10'])
        if len(par) >= 180: break
wcsv('private/g-aigerim/parcels.csv', ['parcel','address_block','owner_type','floor_level_nap_m','zone_2026','design_level_used_nap_m'], par)
# 수위 48시간 × 3
lv = []
import math
for h in range(48):
    t = f'2026-12-{3 + (12 + h) // 24:02d} {(12 + h) % 24:02d}:00'
    base = 0.1 + 0.9 * math.cos((h - 15) / 12.42 * 2 * math.pi)
    surge = 2.05 * math.exp(-((h - 15) / 2.4) ** 2)
    wind = int(35 + 93 * math.exp(-((h - 12.5) / 2.5) ** 2))
    for g, extra in (('OH-1', 0.0), ('OH-2', 0.07), ('OH-3', 0.07 + (0.30 if h in (14, 15) else 0.15 if h == 16 else 0))):
        lv.append([t, g, f'{base + surge + extra:.2f}', wind])
wcsv('private/w-yijun/water-levels.csv', ['time_cet','gauge','water_level_nap_m','wind_kmh'], lv)
wcsv('private/w-yijun/gate3-log.csv', ['time_cet','event'], [
 ['2026-12-04 01:40','storm closure procedure started'], ['2026-12-04 01:52','close command gate 3 (Kering 3)'],
 ['2026-12-04 01:53','sensor fault: position sensor S3-2 no signal'], ['2026-12-04 02:05','operator on site, manual mode requested'],
 ['2026-12-04 02:33','gate 3 closed (manual)'], ['2026-12-04 02:50','OH-3 peak NAP +3.42 m'], ['2026-12-04 07:10','gate 3 opened']])
# 2019 장부 90 (받은 곳 이름 — 동항 사업자들, 몇몇은 이번 신청자와 같음)
LED_NAMES = [''] + [RN.choice([it[2].split(' — ')[0].split(' (')[0] for it in ITEMS if it[1] == 'M'] + ['Vissers Coöperatie Oosthaven']) if j % 4 == 0 else OTHERS[(j * 37) % 140] for j in range(1, 91)]
led = []
for k in range(1, 91):
    if k == 77: led.append(['HR19-077', 'Veerdienst Marrenhaven', 'loopbrug repair', 310000, '2019-12-20', ''])
    elif k == 31: led.append(['HR19-031', 'Hotel Kaap', 'basement and lobby', 260000, '2019-12-06', ''])
    else: led.append([f'HR19-{k:03d}', LED_NAMES[k], R.choice(['shop interior', 'roof', 'boat', 'stock', 'cold room', 'facade']), R.randint(3, 180) * 1000, f'2019-12-{R.randint(2,27):02d}', ''])
wcsv('private/f-henrik/2019-ledger.csv', ['ref','recipient','item','amount_eur','paid_on','insurer_check'], led)
# 상인 회원 27
mem = []
for it in [i for i in ITEMS if i[1] == 'M']:
    mem.append([it[2].split(' — ')[0], it[3], it[5], 'yes' if it[0] in ('M-01', 'M-02', 'M-03', 'M-04', 'M-06', 'M-13') else 'no', it[6], 'claim'])
mem += [['Notary Kustweg', 'OH-S4-03', 'wind+flood', 'no', 0, 'no damage'], ['Optician Zicht', 'OH-S4-05', 'wind', 'no', 0, 'no damage']]
wcsv('private/m-lan/members.csv', ['business','parcel','insurance','loan_oosterkade','own_estimate_eur','status'], mem)
# 팀·단가
wcsv('private/k-yael/crews.csv', ['crew','lead','people','skills','day_rate_eur'], [list(c) for c in CREWS])
wcsv('private/k-yael/unit-prices.csv', ['work','unit','price_eur'], [['raise ground floor 1.20 m','m2',780], ['roof panels','m2',95], ['quay steel structure','m',4200],
  ['gangway steel (ferry)','m',18500], ['cold room panels','m2',260], ['electrical board','unit',14500], ['facade glazing','m2',410], ['interior refit','m2',320]])
# 은행 대출 장부 60
loans = [['OK-L-001','Vissers Coöperatie Oosthaven','boats OH-17/OH-22/OH-31',2100000,'performing','2029-06-30'],
 ['OK-L-002','Vissers Coöperatie Oosthaven','cold store',650000,'performing','2031-03-31'],
 ['OK-L-003','Hotel Kaap','mortgage hotel',1400000,'watch','2027-01-15'],
 ['OK-L-004','Café Nogueira','business loan',45000,'performing','2028-09-30'],
 ['OK-L-005','Café Lantaarn','business loan',30000,'performing','2027-12-31'],
 ['OK-L-006','Gasthuis Meeuw','mortgage',90000,'performing','2030-05-31'],
 ['OK-L-007','Kadebouw','working capital',120000,'watch','2027-02-28'],
 ['OK-L-008','Guesthouse Zeezicht','mortgage',315000,'performing','2032-01-31']]
for k in range(9, 61):
    kind = R.choice(['business loan', 'mortgage', 'equipment'])
    who = f'Private client {k:03d}' if kind == 'mortgage' else OTHERS[(k * 11) % 140]
    loans.append([f'OK-L-{k:03d}', who, kind, R.randint(10, 400) * 1000, R.choice(['performing'] * 8 + ['watch', 'non-performing']), f'20{R.randint(27,33)}-{R.randint(1,12):02d}-28'])
loans[8] = ['OK-L-009', 'Bar Ankerplaats', 'business loan', 60000, 'performing', '2029-04-30']   # members.csv 의 loan_oosterkade=yes 와 맞춤
wcsv('private/b-misaki/loan-book.csv', ['loan_id','borrower','purpose_collateral','balance_eur','status','maturity'], loans)
print('register', len(reg), 'flood add-on', flood_n, 'parcels', len(par), 'levels', len(lv), 'ledger', len(led), 'members', len(mem), 'loans', len(loans))
