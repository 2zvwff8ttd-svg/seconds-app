// ゆうき: 札をタップ → 設定シート → 見せる相手を「親友だけ」「友達」と切り替える
module.exports = async ({ p, hold, ev }) => {
  await hold(0.8);
  const tap = async (loc, wait = 0.15, name) => { const b = await loc.boundingBox(); await p.mouse.move(b.x + b.width / 2, b.y + b.height / 2); if (name) ev(name); await p.mouse.down(); await hold(wait); await p.mouse.up(); return b; };
  let b = await tap(p.getByTestId('imahima-settings'), 0.15, 'pill');
  console.log('PILL', b.x + b.width / 2, b.y + b.height / 2);
  await hold(1.6);
  b = await tap(p.getByText('親友だけ', { exact: true }).last(), 0.15, 'best');
  console.log('BEST', b.x + b.width / 2, b.y + b.height / 2);
  await hold(1.5);
  b = await tap(p.getByText('友達', { exact: true }).last(), 0.15, 'friends');
  console.log('FRIENDS', b.x + b.width / 2, b.y + b.height / 2);
  await hold(1.5);
};
