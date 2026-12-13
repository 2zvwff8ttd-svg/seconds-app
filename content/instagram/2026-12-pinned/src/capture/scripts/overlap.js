// ゆうき: Home をスクロールして「ヒマが重なる日」を見せる
module.exports = async ({ p, hold, ev }) => {
  await hold(1.0);
  ev('scroll0');
  await p.mouse.move(195, 420);
  for (let i = 0; i < 20; i++) { await p.mouse.wheel(0, 14); await hold(1 / 30); }
  await hold(1.0);
  for (let i = 0; i < 16; i++) { await p.mouse.wheel(0, 14); await hold(1 / 30); }
  ev('scrollEnd');
  await hold(1.6);
};
