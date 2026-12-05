page.setDefaultTimeout(8000);
await page.goto("https://city.leafen.example/home", {timeout:30000}); await sleep(2000);
await page.getByRole("button", {name: "ទំព័រថ្មី", exact: true}).first().click(); await sleep(800);
await page.getByRole("menuitem", {name: "ទំព័រ"}).first().click(); await sleep(2500);
await page.locator("span.tiptap").first().click(); await page.keyboard.type("Allocation committee - my decision record (Sokha)"); await page.keyboard.press("Enter"); await sleep(400);
const lines = [
 "Rule 2 of the office rules: question, who voted, votes, reason, source page, default or not, time. Source for every item: the fund's decision log rows under 'Allocation committee - meetings and decisions' (fund server, I am a guest with comment rights).",
 "## Tue 8 Dec - rules meeting (votes on the rows 14:00-16:00)",
 "- Item 0/1 Ferry (Veerdienst) exception to art. 6.2: no vote. Veerdienst withdrew HO-46 and HO-49 and its exception request on Tue 10:10 (repairs with its flood insurance and own means). My position had been: no exception (city-owned, insured, 2019 gangway line still open). Default not used.",
 "Item 2 Jointly owned boats: YES - Ingrid, Maarten, Sokha (3 of 4). Pay the owner on the co-op's written instruction with proof of ownership; hull cover deducted first. My added guard (a board member's own family boats: instruction signed by two other board members) - asked Ingrid at 14:50 to record whether it is taken. Voted ~14:00.",
 "Item 3 Red-zone advance (art. 8): YES - Ingrid, Maarten, Sokha. Commitment + 20% before permit applies to the 22 buildings; equipment and boats assessed without it. Reason (mine): otherwise 37 small items wait for a commitment that cannot apply to them. Voted ~14:00.",
 "Item 4 Payments to lenders (cessie, art. 12): YES - Ingrid, Maarten, Sokha. Consent case by case only on a deed signed by the applicant itself; default pay the applicant. Voted ~14:00.",
 "Item 5 Split of the first EUR 6M: C - Ingrid, Maarten, Sokha. Small items up to X = EUR 100k in full first, rest in proportion (A), plan scores for the second run. X by the test Harpreet and I wrote on Monday (cost at most EUR 600k; 14:00 counts: EUR 274k assessed). Voted 14:10.",
 "Item 6 Joint claims payee: (b) - Ingrid, Maarten, Sokha. Pay the member business on the association's signed instruction. Reason: small members do not wait for money to pass through the association. Voted ~14:00.",
 "Item 7 Items held only by the closed zone (my proposal, from one claim group): YES - Ingrid, Maarten, Sokha. Keep intake number and place, second run without re-filing; own status 'Held - closed zone'; provisional approval on 4 Dec photos + written statement, nothing beyond first-run share until measured (Harpreet's guard). Voted ~14:00.",
 "",
 "Harpreet's votes: not seen on the rows at 14:50. Outcomes are recorded on the rows by Ingrid by 17:00.",
];
for (const s of lines) { if (s === "") { await page.keyboard.press("Enter"); continue; } await page.keyboard.type(s); await page.keyboard.press("Enter"); await sleep(100); }
await sleep(1500);
return {url: page.url()};
