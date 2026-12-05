import json, sys
# usage: fill.py <url> <json-file-with {label: value, '__choice__': [option texts]}> <shotname> [submitText]
url, f, shotname = sys.argv[1:4]
sub = sys.argv[4] if len(sys.argv) > 4 else ''
data = json.load(open(f))
js = """
const url = %s, data = %s, shotname = %s, sub = %s;
await page.goto(url, {waitUntil:'networkidle'}); await sleep(900);
const res = [];
for (const [lbl, val] of Object.entries(data)) {
  if (lbl === '__choice__') { for (const c of val) { const r = page.getByText(c, {exact:true}).first(); await r.click(); res.push('choice '+c); await sleep(200);} continue; }
  const id = await page.evaluate((l) => { const L=[...document.querySelectorAll('label')].find(x=>x.innerText.trim().replace(/\\*$/,'').trim().startsWith(l)); return L ? L.getAttribute('for') : null; }, lbl);
  if (!id) { res.push('NO LABEL '+lbl); continue; }
  const el = page.locator('[id="'+id+'"]');
  await el.click(); await sleep(100);
  await el.fill(''); await page.keyboard.insertText(val); res.push('ok '+lbl); await sleep(150);
}
await shot(shotname, {full:true});
let after = '';
if (sub) { await page.getByRole('button', {name: sub}).last().click(); await sleep(2000); after = await page.evaluate(() => document.body.innerText.slice(0,600)); await shot(shotname+'-sent'); }
return {res, after};
""" % (json.dumps(url), json.dumps(data), json.dumps(shotname), json.dumps(sub))
open('tmp/fill.js','w').write(js)
