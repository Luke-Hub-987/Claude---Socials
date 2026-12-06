// node cards5.js <spec.json> <outdir>: one transparent 1080x1920 PNG per card {name: spec}
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
(async () => { const [spec, out] = process.argv.slice(2); const S = JSON.parse(fs.readFileSync(spec)); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(__dirname, 'cards5.html')); await p.evaluate(() => document.fonts.load("800 50px BC"));
  for (const [k, s] of Object.entries(S)) { await p.evaluate(s => render(s), s); await p.evaluate(() => document.fonts.ready);
    await p.waitForFunction(() => [...document.images].every(i => i.complete)); await p.waitForTimeout(60);
    await p.screenshot({ path: path.join(out, k + '.png'), omitBackground: true }); }
  await b.close(); })();
