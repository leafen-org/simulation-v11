page.setDefaultTimeout(8000);
const c = await api.ctx('fund'); const p = c.pages()[0];
const V = [["2", "b1d9adbf8f124d9691c2a619fb4a823c", "yes to the assessment proposal - hull cover first (art. 4), and pay the boat's owner on the co-op's written instruction with proof of ownership on the row. One guard: where the boats belong to a board member's own family, the co-op's instruction is signed by two other board members, so nobody signs for himself."], ["3", "95f190c9b668429c864ff93b2d3e7456", "yes to the fund's reading - art. 8 (1.20 m commitment, at most 20% before the permit) applies to the 22 red-zone buildings, not to cranes, vans, crates or boats; otherwise 37 small items wait for a commitment that cannot apply to them."], ["4", "c6b572f3fd5e4557b7f2600d0e82060a", "yes to Henrik's proposal - consent case by case, only on a deed signed by the applicant itself and attached to the row, decided before Fri 10:00; default: pay the applicant."], ["6", "190e53adc3a949e0bf4a0f433df43029", "(b) - pay the member business on the association's signed instruction, one line per member, so small members do not wait for money to pass through the association; a dispute over one member must not hold up the others."], ["7", "a7afafc00f5f4242b1068f796ea30caf", "yes to (a), (b) and (c) with Harpreet's guard - an item held only because the city closed the zone keeps its number and place and goes to the second run without new filing, has its own status, and may be assessed on the 4 Dec photos plus a written statement; payment beyond the first-run share waits for the measurement."]];
const out = [];
for (const [k,id,text] of V) {
  await p.goto('https://fund.leafen.example/p/'+id, {timeout:30000}); await sleep(2000);
  let box = p.locator('[contenteditable=true][aria-label="បន្ថែមមតិយោបល់"]').first();
  if (!(await box.count())) { out.push([k,'nobox']); continue; }
  await box.click(); await sleep(300);
  await p.keyboard.type('Vote - Sokha (ombudsman): ' + text); await sleep(400);
  const btns = p.locator('button[aria-label="ផ្ញើមតិយោបល់"]'); const n = await btns.count(); let sent = false;
  for (let i=0;i<n;i++) { const b = btns.nth(i); if (await b.isVisible() && await b.isEnabled()) { await b.click(); sent = true; break; } }
  await sleep(1500);
  const t = await p.innerText('body'); out.push([k, sent, t.includes('Vote - Sokha (ombudsman)')]);
}
await shot('d2-04-votes-last', {page:p});
return out;
