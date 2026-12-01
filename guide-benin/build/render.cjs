// node render.cjs pdf out.pdf   |   node render.cjs shots dossier [1,2,...]
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const [mode, out, sel] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(__dirname, 'guide.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  if (mode === 'pdf') {
    await p.pdf({ path: out, width: '1600px', height: '900px', printBackground: true, preferCSSPageSize: true });
  } else {
    fs.mkdirSync(out, { recursive: true });
    const secs = await p.$$('section.page');
    const want = sel ? sel.split(',').map(Number) : null;
    for (let i = 0; i < secs.length; i++) {
      if (!want || want.includes(i + 1)) {
        await secs[i].screenshot({ path: path.join(out, `p${String(i + 1).padStart(2, '0')}.png`) });
      }
    }
  }
  // Contrôle des débordements : éléments de texte qui sortent de la zone utile de leur page
  const over = await p.evaluate(() => [...document.querySelectorAll('section.page')].map((s, i) => {
    const r = s.getBoundingClientRect();
    const bad = [];
    s.querySelectorAll('.body-area *, .text *').forEach(e => {
      const q = e.getBoundingClientRect();
      if (q.height > 0 && e.children.length === 0 && e.textContent.trim() && q.bottom > r.bottom - 48) bad.push(e.textContent.trim().slice(0, 40));
    });
    return bad.length ? `p${i + 1}: ${bad.slice(0, 3).join(' | ')}` : null;
  }).filter(Boolean));
  console.log('DEBORDEMENTS:', over.length ? '\n' + over.join('\n') : 'aucun');
  await b.close();
})();
