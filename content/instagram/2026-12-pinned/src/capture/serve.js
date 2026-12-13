// 本物のアプリ（web版の書き出し）を app.local として配る
const fs = require('fs'); const path = require('path');
module.exports = (WEB) => (r) => {
  let u = new URL(r.request().url()).pathname; let f = path.join(WEB, decodeURIComponent(u));
  if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) f = fs.existsSync(f + '.html') ? f + '.html' : path.join(WEB, 'index.html');
  const ext = path.extname(f);
  const ct = { '.js': 'application/javascript', '.html': 'text/html', '.css': 'text/css', '.ttf': 'font/ttf', '.png': 'image/png', '.json': 'application/json', '.ico': 'image/x-icon' }[ext] || 'application/octet-stream';
  r.fulfill({ status: 200, contentType: ct, body: fs.readFileSync(f) });
};
