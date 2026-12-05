await page.goto("https://bank.leafen.example/p/7485666a-3f15-4786-9160-d3514771a0d5", {waitUntil:"networkidle"}); await sleep(1500);
async function setLine(label, text) {
  const handle = await page.evaluateHandle((lab) => {
    const blocks = [...document.querySelectorAll("main [contenteditable=true] *")].filter(e => e.childElementCount === 0);
    return blocks.find(b => (b.innerText || "").replace(/\s+$/,"").trim() === lab) || null;
  }, label);
  const el = handle.asElement();
  if (!el) return "notfound:" + label;
  await el.click(); await sleep(150);
  await page.keyboard.press("End");
  await page.keyboard.down("Shift"); await page.keyboard.press("Home"); await page.keyboard.up("Shift");
  await page.keyboard.insertText(text); await sleep(250);
  return "ok:" + label;
}
const res = [];
res.push(await setLine("Votes: Kyaw — / Rafael — / Misaki —", "Kyaw's vote (Thu 10 Dec 10:00): for (a)–(e) as drafted, with (c) as in my update of Wed 14:35. Reason: we write down where we stand instead of arranging the numbers; the co-op's no is theirs to give; and Hotel Kaap's own plan, in writing and on his own money, carries the loan from April — the basement is a risk we review on a date, not one we hide."));
await page.keyboard.press("Enter");
await page.keyboard.insertText("Votes: Kyaw — for (a)–(e) / Rafael — for (a)–(e), (c) \"with\" branch (no conflict on these items) / Misaki — for (a)–(e). 3 of 3.");
res.push(await setLine("Decision:", "Decision: (a) Expected NPL ratio at 31 Dec on Misaki's model: 4.4% against the 4.0% board limit — recorded as it is; nothing reclassified to stay under. (b) No assignment of the Vissers boat grants (OK-L-001) in this run; a joint request for the 18 Dec run only if the co-op asks (deed signed by the co-op on the Payment instructions page by Wed 16 Dec 12:00); repairs first. (c) Hotel Kaap OK-L-003: renew at maturity in January as forborne performing — no instalments Jan–Mar; from April EUR 9,000 + 6,000/month until the Jan–Mar arrears are cleared (August); EUR 15,000 of the owner's own savings in the hotel account by 31 Dec (15 Jan at the latest); no bank money; any fund money for HO-50 paid to the contractor against the invoice; hard review when the fund decides HO-50 and again in August; if HO-50 is cut or refused and there is no other source, we reclassify then. (d) No bridge loans. (e) No request to the city for a guarantee."));
res.push(await setLine("Reason:", "Reason: (a) the board limit cannot be met honestly this year without the co-op's assignment, so we state it rather than move loans between classes; (b) the grant belongs to the co-op, and art. 12 needs its own deed; (c) the plan is honest and in writing, the winter gap is carried by the owner's own money and from April the hotel's own figures carry the instalment; the basement test is replaced by a dated review, said openly; (d) no new money while we are over the limit and none is needed; (e) a guarantee would change our loss, not the class."));
res.push(await setLine("Rests on:", "Rests on: D2 input — assignment, Hotel Kaap, bridge loans (Misaki); Stefan's written plan and answers on the Hotel Kaap page (Wed 12:10–14:00); Vissers board decision (Tue 08:25, via Rafael); fund allocation committee decision on the Payment instructions page (Tue 15:45); Duinlicht payee notes; Customer requests; votes above (Misaki 08:05, Rafael, Kyaw)."));
res.push(await setLine("Default applied:", "Default applied: no. The default was none (no assignment, no bridge loan, no guarantee request); (b), (d) and (e) match it by decision, not by lapse; (c) is a decision on top of it."));
res.push(await setLine("Dissent (who, why):", "Dissent (who, why): none. Open risks on record: Hotel Kaap water heaters (Kadebouw has not answered) and the HO-50 basement amount."));
res.push(await setLine("Recorded at:", "Recorded at: Thu 10 Dec 10:00 CET, by Kyaw (chair)."));
await sleep(1500);
const t = await page.innerText("main");
const i = t.indexOf("Kyaw's vote (Thu 10 Dec 10:00)");
const j = t.indexOf("D3 — Fund payment file");
return {res, text: t.slice(i, j)};
