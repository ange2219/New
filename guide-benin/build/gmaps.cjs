// Usage: node gmaps.js queries.txt out.jsonl   (une requête par ligne)
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const qs = fs.readFileSync(process.argv[2], 'utf8').split('\n').map(s => s.trim()).filter(Boolean);
  const out = process.argv[3];
  const b = await chromium.launch();
  const ctx = await b.newContext({ locale: 'fr-FR', viewport: { width: 1400, height: 1000 },
    userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36' });
  const p = await ctx.newPage(); p.setDefaultTimeout(4000);
  for (const q of qs) {
    const r = { query: q };
    try {
      await p.goto('https://www.google.com/maps/search/' + encodeURIComponent(q) + '?hl=fr', { waitUntil: 'domcontentloaded', timeout: 40000 });
      // consentement éventuel
      for (const t of ['Tout refuser', 'Reject all', 'Tout accepter', 'Accept all']) {
        const btn = p.locator(`button:has-text("${t}")`).first();
        if (await btn.count()) { await btn.click().catch(()=>{}); await p.waitForTimeout(2000); break; }
      }
      await p.waitForTimeout(5000);
      let url = p.url();
      if (!url.includes('/maps/place/')) {
        // liste de résultats : prendre le premier
        const first = p.locator('a[href*="/maps/place/"]').first();
        if (await first.count()) {
          r.results = await p.$$eval('a[href*="/maps/place/"]', as => as.slice(0,5).map(a => a.getAttribute('aria-label')));
          await first.click(); await p.waitForTimeout(5000); url = p.url(); r.picked_first = true;
        }
      }
      r.url = url;
      const m = url.match(/!3d(-?[\d.]+)!4d(-?[\d.]+)/) || url.match(/@(-?[\d.]+),(-?[\d.]+)/);
      if (m) { r.lat = +m[1]; r.lng = +m[2]; }
      r.name = await p.locator('h1').first().innerText({ timeout: 3000 }).catch(()=>null);
      r.address = await p.locator('button[data-item-id="address"]').first().getAttribute('aria-label').catch(()=>null);
      r.category = await p.locator('button[jsaction*="category"]').first().innerText({ timeout: 2000 }).catch(()=>null);
      r.rating = await p.locator('div.F7nice').first().innerText({ timeout: 2000 }).catch(()=>null);
      r.website = await p.locator('a[data-item-id="authority"]').first().getAttribute('href').catch(()=>null);
      r.phone = await p.locator('button[data-item-id^="phone"]').first().getAttribute('aria-label').catch(()=>null);
      r.status = await p.locator('span:has-text("Définitivement fermé"), span:has-text("Temporairement fermé")').first().innerText({ timeout: 1000 }).catch(()=>null);
    } catch (e) { r.error = String(e).slice(0, 200); }
    fs.appendFileSync(out, JSON.stringify(r) + '\n');
    console.log(JSON.stringify(r));
  }
  await b.close();
})();
