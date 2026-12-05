const B = [
 ["callout","For the allocation committee · Layout: Yutong · Figures: Lan · Final by Thu 10 Dec 12:00 · Made to read on a phone in 3 minutes."],
 ["h","In short"],
 ["li","Who: 27 member businesses in Oosthaven — guesthouses, cafés, shops and services. 25 damaged by storm Ilse; 24 in our joint claim (1 withdrawn: insured)."],
 ["li","Goal 1 — before Fri 18 Dec: short jobs (glazing, signs, clean-up) so members can open for the Christmas market, about 30% of a year's sales for many of them."],
 ["li","Goal 2 — after the market: full repairs per the Kadebouw work order, insurance first."],
 ["li","What we ask the fund: [Lan — total after insurance deduction, per group]."],
 ["end"],
 ["h","1. Evidence"],
 ["li","Every item: 1–2 photos taken on the morning of 4 Dec, the parcel number, the cause read from the photo (water line in cm, or wind) and an insurance check."],
 ["li","Groups: A — no cover for this damage (17 items) · B — wind + water with a wind-only policy (4) · C — damage the policy covers (4)."],
 ["li","Own estimates, not assessed: A €1.563M · B €0.840M · C €2.102M (source: our joint claim page). Insured parts are deducted."],
 ["li","Still open: ground-floor m² (city register), itemised quotes (Kadebouw, Tue 15:00), zone answer for our 8 S2 parcels (city, Tue 12:00)."],
 ["end"],
 ["h","2. Cost and schedule"],
 ["li","Phase 1 · 14–18 Dec · short jobs: glazing, signs, interior clean-up. Sign and window-poster artwork made free by board member Yutong — crews only fit them. [Lan/Kadebouw: crews + dates]"],
 ["li","Phase 2 · from 21 Dec · full repairs per Kadebouw's work order (fixed Wed 9 Dec 17:00). [Lan: week per member]"],
 ["li","Money flow: the fund pays per item after assessment; contractor advance at most 20% of an accepted quote (art. 10), on the member's written instruction (art. 12)."],
 ["li","Red zone (8 S2 parcels): filed as repairs (same place, same size) unless the city sees a rebuild — then the +1.20 m commitment applies (art. 8)."],
 ["end"],
 ["h","3. Local effect"],
 ["li","27 businesses on the harbour front; the Christmas market on 18 Dec is about 30% of the year's sales for many."],
 ["li","Live status per member: 'Who's open again' on our public page, site/ondernemers."],
 ["li","[Lan/Stefan: jobs — staff across members, if known]"],
 ["end"],
 ["h","4. Fair process"],
 ["li","Board members abstain on their own business: Hotel Kaap — Stefan · Café Lantaarn — Lan · Papier & Zout — Yutong. Our ties are written down (2019 audit recommendation R-6)."],
 ["li","Every board decision is in our decision log with votes and reasons."],
 ["li","Hotel Kaap, our largest line, is filed for the uninsured basement part only; the wind part is deducted."],
 ["end"]
];
const title = page.locator('[contenteditable]').first();
await title.click(); await sleep(300);
await page.keyboard.insertText("Rebuild plan — Ondernemers Oosthaven");
await page.keyboard.press("Enter"); await sleep(500);
let inList=false;
for (const [k,txt] of B) {
  if (k==="callout") { await page.keyboard.type("/callout"); await sleep(1200); await page.keyboard.press("Enter"); await sleep(500); await page.keyboard.insertText(txt); await sleep(300);
     // exit callout: click below? press Enter twice
     await page.keyboard.press("Enter"); await sleep(200); await page.keyboard.press("Enter"); await sleep(300); continue; }
  if (k==="h") { await page.keyboard.type("## "); await page.keyboard.insertText(txt); await page.keyboard.press("Enter"); await sleep(300); continue; }
  if (k==="li") { if(!inList){ await page.keyboard.type("- "); inList=true; } await page.keyboard.insertText(txt); await page.keyboard.press("Enter"); await sleep(250); continue; }
  if (k==="end") { await page.keyboard.press("Enter"); inList=false; await sleep(300); continue; }
}
await sleep(1500);
await shot("mon-plan-typed");
const hs = await page.evaluate(() => [...document.querySelectorAll('h2,h3')].map(e=>e.tagName+':'+e.innerText));
const t = (await page.evaluate(() => (document.querySelector("main")||document.body).innerText)).slice(0, 1200);
return {hs, t};
