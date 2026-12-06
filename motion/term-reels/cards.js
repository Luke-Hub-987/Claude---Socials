// node cards.js <outdir> card... : one transparent 1080x1920 PNG per card from cards.html
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
(async () => { const [out, ...cs] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const c of cs) { await p.goto('file://' + path.join(__dirname, 'cards.html') + '?c=' + c); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150);
    await p.screenshot({ path: path.join(out, c + '.png'), omitBackground: true }); }
  await b.close(); })();
