// node shoot.js <dir>: every <dir>/*.html -> <dir>/*.png at 2x
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const dir = process.argv[2]; const b = await chromium.launch();
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.html'))) {
    const w = fs.readFileSync(path.join(dir, f), 'utf8').match(/width="(\d+)" height="650"/)[1] | 0;
    const p = await b.newPage({ viewport: { width: w, height: 650 }, deviceScaleFactor: 2 });
    await p.goto('file://' + path.join(dir, f)); await p.waitForTimeout(150);
    await p.screenshot({ path: path.join(dir, f.replace('.html', '.png')) }); await p.close();
  }
  await b.close();
})();
