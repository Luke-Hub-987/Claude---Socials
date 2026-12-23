// Shoots card states at 2x: node shoot_cards.js <states.json> <out dir>
// states.json: [{"name": "11_s0", ...state for window.render}, ...]
const path = require('path'); const fs = require('fs');
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const [statesFile, out] = process.argv.slice(2);
(async () => {
  const states = JSON.parse(fs.readFileSync(statesFile, 'utf8'));
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1032, height: 590 }, deviceScaleFactor: 2 });
  p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto('file://' + path.resolve(__dirname, 'card.html'));
  await p.evaluate(() => Promise.all(['800 30px Barlow', '700 30px Barlow', '30px "DM Serif Display"', '700 40px Caveat'].map(f => document.fonts.load(f))));
  for (const s of states) {
    await p.evaluate(st => window.render(st), s);
    await p.evaluate(() => document.fonts.ready);
    await p.waitForFunction(() => [...document.images].every(im => im.complete && im.naturalWidth > 0));
    await (await p.$('#c')).screenshot({ path: path.join(out, s.name + '.png'), omitBackground: true });
  }
  console.log('shot', states.length);
  await b.close();
})();
