const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [w, out] of [['a', process.argv[2]], ['b', process.argv[3]]]) { await p.goto('file://' + path.resolve('cover.html') + '?w=' + w); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300); await p.screenshot({ path: out }); }
  await b.close(); })();
