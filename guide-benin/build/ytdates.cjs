const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const V = JSON.parse(fs.readFileSync('../data/videos_verified.json', 'utf8'));
  const b = await chromium.launch(); const c = await b.newContext({ locale: 'fr-FR' }); const p = await c.newPage();
  for (const ch of Object.keys(V)) for (const v of V[ch]) {
    try {
      await p.goto(v.url + '&hl=fr', { waitUntil: 'domcontentloaded', timeout: 40000 });
      for (const t of ['Tout refuser', 'Reject all']) { const bt = p.locator(`button:has-text("${t}")`).first(); if (await bt.count()) { await bt.click().catch(()=>{}); await p.waitForTimeout(2500); break; } }
      const html = await p.content();
      const m = html.match(/"uploadDate":"([^"]+)"/) || html.match(/itemprop="uploadDate" content="([^"]+)"/) || html.match(/"publishDate":\{"simpleText":"([^"]+)"/) || html.match(/"publishDate":"([^"]+)"/);
      v.date = m ? m[1].slice(0, 10) : null;
    } catch (e) { v.date = null; }
    console.log(v.id, v.date);
    await p.waitForTimeout(2500);
  }
  fs.writeFileSync('../data/videos_verified.json', JSON.stringify(V, null, 1));
  await b.close();
})();
