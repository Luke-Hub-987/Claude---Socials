// node cards2.js <cut-out dir> <outdir> layer... : transparent 1080x1920 PNGs from cards2.html
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
(async () => { const [b, out, ...cs] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
  const br = await chromium.launch(); const p = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const c of cs) { await p.goto('file://' + path.join(__dirname, 'cards2.html') + '?c=' + c + '&b=' + encodeURIComponent(b));
    await p.evaluate(() => document.fonts.ready); await p.waitForFunction(() => [...document.images].every(i => i.complete)); await p.waitForTimeout(100);
    await p.screenshot({ path: path.join(out, c + '.png'), omitBackground: true }); }
  await br.close(); })();
