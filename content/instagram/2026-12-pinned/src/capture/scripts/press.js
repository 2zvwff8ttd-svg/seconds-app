// ゆうき: 今暇ボタンを押す
module.exports = async ({ p, hold, ev }) => {
  const btn = p.getByTestId('imahima-button');
  const box = await btn.boundingBox();
  await hold(0.8);
  await p.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
  ev('tap'); await p.mouse.down(); await hold(0.18); await p.mouse.up();
  await hold(2.6);
};
