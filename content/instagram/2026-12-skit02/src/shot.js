// 使い方: node shot.js <url(相対パス?クエリ)> <秒,秒,...> <出力接頭辞> [w h dsf]
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const [url, ts, out, w = '390', h = '693', dsf = String(1080 / 390)] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: +dsf });
  await p.goto('file://' + path.resolve(url.split('?')[0]) + (url.includes('?') ? '?' + url.split('?')[1] : ''));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  for (const t of ts.split(',')) { await p.evaluate((x) => window.render(x), +t); await p.screenshot({ path: `${out}-${t}.png` }); }
  await b.close();
})();
