const lines = [
 "فقط برای خودم — Only for me. Moved from my paper notes on Sunday 6 Dec.",
 "- Dimitris is still on the LR-26 loss-ratio bonus while seconded to the fund. Everyone in claims knows.",
 "- About 16 Oosthaven claims this week, almost all on my desk. Deadline 3 working days from the claim; if I miss it the claim is provisionally accepted.",
 "Policy reminders (my working rules):",
 "- Wind damage: covered. Seawater damage: only with the flood rider (Overstroming).",
 "- Water mark above 30 cm on a wall: water is the main cause for that floor.",
 "- Reserve cap for this event is set by the board and cannot change this week — check with Lorenzo before anything large.",
 "- Flood-rider claims: recoverable from the water board only if a sluice failure is proven (Camille).",
 "- Never pay what the fund already pays (2019 double payment — 2 years of litigation).",
 "- Photos: put them side by side, ground floor vs upper floor, water line vs roof/wind damage."
];
await page.keyboard.insertText("یادداشت خصوصی — Shirin (claims desk)");
await page.keyboard.press("Enter");
await sleep(600);
for (const l of lines) { await page.keyboard.insertText(l); await sleep(150); await page.keyboard.press("Enter"); await sleep(250); }
await sleep(1500);
await shot("d0-memo");
return await page.evaluate(()=>document.querySelector("main") ? document.querySelector("main").innerText.slice(0,2500) : "");
