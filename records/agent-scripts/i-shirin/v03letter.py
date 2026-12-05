import json
content = """**DRAFT — not shared. For Lorenzo (read before it goes out, by Thu 10 Dec 17:00). Pile wording is Camille's (legal view, Thu 10 Dec). Goes to the Veerdienst guest page only after Lorenzo's yes, as a clean page without this line.**

To: Veerdienst Marrenhaven, attn. Rohit Kesarwani (finance and contracts)
Policy: DL-OH-0016 — floating pontoon (ferry berth) with two guide piles, Oosthaven ferry landing, parcel OH-K1-01; flood add-on (Overstroming) since 2016
Claim: ILSE-4 · Loss: storm Ilse, night of 3–4 December 2026 · claim received Monday 7 December 2026
Decision: Thursday 10 December 2026 (within 3 working days)

Dear Mr Kesarwani,

**Decision on cover.** Your policy covers storm damage to the pontoon and its guide piles, by wind and, under the flood add-on, by sea water. We decide in two parts.

**1. Re-set of the pontoon — covered.** On your photos of 4 December the pontoon is tilted: it was lifted by the storm surge in the night of 3–4 December. Re-setting the pontoon is covered under the flood add-on.

**2. Seaward guide pile — not covered now.** The seaward guide pile stands straight on your photo of 07:50 and bent on the photo of 07:57 on 4 December. On present evidence it is not shown that storm Ilse caused this bend, so we do not cover it now. We review this part on the joint look on 14 December and on any further evidence you send.

For this part we used the water board's hourly data (published Thursday 10 December): the storm was over by 06:00 on 4 December; at 07:00 and 08:00 the wind was 35 km/h (9.7 m/s, below the policy's storm threshold of 14 m/s) and the water at Oosthaven was at normal tide level.

**Amount — contract 1 with Kadebouw (quote KB-Q01), lines for the pontoon**

| Line | Work | EUR excl. VAT | Our position |
| --- | --- | --- | --- |
| 2a | Re-set pontoon, replace bent guide pile | 6,700 | Re-set part covered; pile part not covered now — split needed (below) |
| 2b | Guide pile steel (provisional) | 18,000 | Not covered now (part 2) |
| 4 | Standby for load test and berthing trial — pontoon half | 660 | Covered |

Line 2a is one price for two jobs. Please ask Kadebouw to split line 2a at its unit prices into (a) re-setting the pontoon and (b) the guide pile work (removing the bent pile and placing a new one, or straightening and bracing the old one), at the latest with the measuring on 14 December.

The amount we pay is then: the re-set part of line 2a plus EUR 660, less the policy deductible of EUR 2,500. We pay it to Veerdienst (there is no loss payee on this policy) once the split is in.

If the review after 14 December shows that the storm did bend the pile, we add the pile part of line 2a and line 2b at the measured unit prices.

If you disagree with this decision, reply on this page within 14 days.

The policy wording prevails over this summary.

Duinlicht Verzekeringen — claims
Assessed by: Shirin Rahmani, loss adjuster · Decided by: Lorenzo Bassi, claims director
"""
json.dump({"parent":{"page_id":"d80b754d65905831aabf9a91a06a5241"},"pages":[{"properties":{"title":"Decision letter — Veerdienst pontoon V-03, ILSE-4, policy DL-OH-0016 (DRAFT)"},"content":content}]}, open('persons/i-shirin/tmp/v03letter.json','w'), ensure_ascii=False)
