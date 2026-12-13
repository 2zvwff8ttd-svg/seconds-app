// はる: 今暇な友達のゆうきに「行ける！」
module.exports = async ({ p, hold }) => {
  const btn = p.getByLabel('ゆうきさんに行ける！');
  const box = await btn.boundingBox();
  await hold(1.0);
  await p.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
  await p.mouse.down(); await hold(0.15); await p.mouse.up();
  await hold(2.4);
};
