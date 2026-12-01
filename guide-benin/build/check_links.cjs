// Vérifie chaque lien du guide. Fiches Google Maps : ouverture réelle dans le navigateur et lecture du nom affiché.
// node check_links.cjs liens.txt rapport.json
const { chromium } = require('playwright');
const fs = require('fs');

(async () => {
  const links = fs.readFileSync(process.argv[2], 'utf8').split('\n').filter(Boolean);
  const out = [];
  const b = await chromium.launch();
  const ctx = await b.newContext({ locale: 'fr-FR' });
  const p = await ctx.newPage();
  p.setDefaultTimeout(5000);
  for (const url of links) {
    const host = new URL(url).host;
    const r = { url };
    try {
      if (host === 'www.youtube.com') {
        const res = await ctx.request.get('https://www.youtube.com/oembed?format=json&url=' + encodeURIComponent(url));
        r.status = res.status(); if (res.ok()) r.title = (await res.json()).title;
      } else if (host === 'www.google.com' && url.includes('cid=')) {
        await p.goto(url + '&hl=fr', { waitUntil: 'domcontentloaded', timeout: 40000 });
        for (const t of ['Tout refuser', 'Reject all']) { const bt = p.locator(`button:has-text("${t}")`).first(); if (await bt.count()) { await bt.click().catch(() => {}); break; } }
        await p.waitForTimeout(4500);
        r.status = 200; r.title = await p.locator('h1').first().innerText().catch(() => null); r.final = p.url().slice(0, 120);
      } else if (host === 'www.google.com') {
        r.status = 'recherche'; // lien de recherche Google Maps, volontairement non résolu
      } else {
        const res = await ctx.request.get(url, { timeout: 30000, failOnStatusCode: false });
        r.status = res.status();
      }
    } catch (e) { r.status = 'ERREUR'; r.error = String(e).slice(0, 120); }
    out.push(r); console.log(r.status, '|', (r.title || '').slice(0, 50), '|', url.slice(0, 90));
  }
  fs.writeFileSync(process.argv[3], JSON.stringify(out, null, 1));
  await b.close();
})();
