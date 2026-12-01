// Capture chaque page à la résolution d'un écran courant (x2) pour le test de lecture des QR codes.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const out = process.argv[2]; fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, process.argv[3] || 'guide.html'), { waitUntil: 'networkidle' });
  const qrs = await p.$$('a.qr');
  for (let i = 0; i < qrs.length; i++) {
    const href = await qrs[i].getAttribute('href');
    const img = await qrs[i].$('img');
    await img.screenshot({ path: path.join(out, `qr_${i}.png`) });
    fs.appendFileSync(path.join(out, 'index.txt'), `qr_${i}.png ${href}\n`);
  }
  await b.close();
})();
