// 文字のはみ出し・左端のそろい・本文のかたまりの縦の中心を、画素で確かめる
// 使い方: node check.js <背景色 F7F5F0> <下から除く高さ> <png...>
const { execFileSync } = require('child_process');
const [bgHex, skipBottom, ...files] = process.argv.slice(2);
const bg = [0, 2, 4].map((i) => parseInt(bgHex.slice(i, i + 2), 16));
for (const f of files) {
  const dim = execFileSync('ffprobe', ['-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', f]).toString().trim().split(',').map(Number);
  const [W, H] = dim;
  const raw = execFileSync('ffmpeg', ['-v', 'error', '-i', f, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], { maxBuffer: 1 << 28 });
  const ink = (x, y) => { const i = (y * W + x) * 3; return Math.abs(raw[i] - bg[0]) + Math.abs(raw[i + 1] - bg[1]) + Math.abs(raw[i + 2] - bg[2]) > 60; };
  let minX = W, maxX = -1, minY = H, maxY = -1;
  for (let y = 0; y < H - Number(skipBottom); y++) for (let x = 0; x < W; x++) if (ink(x, y)) { if (x < minX) minX = x; if (x > maxX) maxX = x; if (y < minY) minY = y; if (y > maxY) maxY = y; }
  console.log(`${f}: 左端=${minX} 右余白=${W - 1 - maxX} 上=${minY} 下=${maxY} 中心y=${Math.round((minY + maxY) / 2)}`);
}
