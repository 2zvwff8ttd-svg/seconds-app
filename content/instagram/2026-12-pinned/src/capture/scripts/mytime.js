// ゆうき: My Time の表を指でなぞって、空いている時間を塗る（木の昼・金の夜・土の午後）
module.exports = async ({ p, hold, ev }) => {
  await hold(0.5);
  ev('tab'); await p.getByText('My Time', { exact: true }).first().click();
  await hold(1.0);
  await p.mouse.move(195, 430);
  for (let i = 0; i < 24; i++) { await p.mouse.wheel(0, 17); await hold(1 / 30); }   // なめらかにスクロール（合計約300pt）
  await hold(0.6);
  const g = await p.getByTestId('availability-grid').boundingBox();
  console.log('GRID', JSON.stringify(g));
  const colX = (d) => g.x + 12 + (d - 1) * ((g.width - 12) / 7) + ((g.width - 12) / 14);
  const rowH = 192 / 2.7692;                                   // 1マス（2時間）の高さ（pt）
  const rowY = (h) => g.y + ((h - 8) / 2) * (rowH + 2) + rowH / 2;
  const stroke = async (d, h1, h2) => {
    const x = colX(d); let y = rowY(h1); const y2 = rowY(h2);
    await p.mouse.move(x, y); await hold(0.12); ev('stroke' + d); await p.mouse.down(); await hold(0.3);
    const n = Math.max(1, Math.round((y2 - y) / 4));
    for (let i = 1; i <= n; i++) { await p.mouse.move(x, y + ((y2 - y) * i) / n); await hold(1 / 30); }
    await hold(0.15); await p.mouse.up(); await hold(0.5);
  };
  await stroke(3, 16, 16);   // 水 16〜18時（今日）
  await stroke(4, 12, 14);   // 木 12〜16時
  await stroke(5, 14, 16);   // 金 14〜18時
  await stroke(6, 12, 14);   // 土 12〜16時
  await hold(1.2);
};
