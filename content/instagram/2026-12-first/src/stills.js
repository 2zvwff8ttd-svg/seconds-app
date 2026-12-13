const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const [html, ts, w = '1080', h = '1920'] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: +w, height: +h } });
  await p.goto('file://' + path.resolve(html)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  for (const t of ts.split(',')) { await p.evaluate((x) => window.render(x), +t); await p.screenshot({ path: `still-${path.basename(html, '.html')}-${t}.png` }); }
  await b.close();
})();
