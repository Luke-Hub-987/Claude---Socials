// Renders anim.html scenes frame by frame (bang-motion's method: set the time, wait two frames, capture).
// node render-anim.js <outdir> [scene ...]  -> <outdir>/<scene>/f00000.png ... at 1280x720, 24fps.
// Stills for checking: STILL=1 node render-anim.js <outdir> scene  (one PNG per second).
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const OUT = process.argv[2], SCENES = process.argv.slice(3);
const FPS = Number(process.env.FPS || 24), STILL = !!process.env.STILL;
(async () => {
  const browser = await chromium.launch();
  await Promise.all(SCENES.map(async (c) => {
    const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 2 / 3 });
    await page.goto('file://' + path.join(__dirname, 'anim.html') + '?c=' + c);
    await page.waitForFunction('window.MG && window.MG.ready', null, { timeout: 60000 });
    const { DUR, alpha } = await page.evaluate(() => ({ DUR: window.MG.DUR, alpha: window.MG.alpha }));
    const dir = path.join(OUT, c); fs.mkdirSync(dir, { recursive: true });
    const step = STILL ? FPS : 1, total = Math.round(DUR * FPS);
    for (let i = 0; i < total; i += step) {
      await page.evaluate(async (t) => { window.MG.seek(t); await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); }, i / FPS);
      await page.screenshot({ path: path.join(dir, `f${String(i / step).padStart(5, '0')}.png`), omitBackground: alpha });
    }
    console.log(c, total, 'frames');
  }));
  await browser.close();
})();
