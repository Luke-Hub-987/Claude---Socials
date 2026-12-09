// node render.js [outdir]: slide-01..07.png at 2160 x 2700 (1080 x 1350 @2x) + overflow check
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const out = process.argv[2] || path.join(__dirname, 'out');
  require('fs').mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'carousel.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(400);
  // safe zone: every text/card box inside x 70..1010, y 90..1260 (slide 1's photo is full bleed)
  const bad = await p.evaluate(() => {
    const r = [];
    document.querySelectorAll('.slide').forEach(s => {
      const o = s.getBoundingClientRect();
      s.querySelectorAll('.safe *, .stack *, .glove, .swipe').forEach(e => {
        const q = e.getBoundingClientRect(); if (!q.width) return;
        const x0 = q.left - o.left, y0 = q.top - o.top, x1 = x0 + q.width, y1 = y0 + q.height;
        if (x0 < 69 || x1 > 1011 || y0 < 89 || y1 > 1261) r.push(`${s.id} ${e.className || e.tagName} ${x0|0},${y0|0}-${x1|0},${y1|0}`);
      });
      const safe = s.querySelector('.safe');
      if (safe && safe.scrollHeight > safe.clientHeight + 1) r.push(`${s.id} content overflows the safe box by ${safe.scrollHeight - safe.clientHeight}px`);
    });
    return r;
  });
  console.log(bad.length ? 'SAFE-ZONE ISSUES:\n' + bad.join('\n') : 'safe zone OK');
  const slides = await p.$$('.slide');
  for (let i = 0; i < slides.length; i++) {
    await slides[i].screenshot({ path: path.join(out, `slide-0${i + 1}.png`) });
  }
  await b.close();
  console.log('rendered', slides.length);
})();
