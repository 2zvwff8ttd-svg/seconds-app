// skit.html の出来事の時刻を書き出す（効果音を画面とぴったり合わせるため）
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const p = await b.newPage(); await p.goto('file://' + path.resolve(process.argv[2])); const e = await p.evaluate(() => window.EVENTS); fs.writeFileSync(process.argv[3], JSON.stringify(e)); console.log('duration', e.duration, 'types', e.type.length, 'dels', e.del.length); await b.close(); })();
