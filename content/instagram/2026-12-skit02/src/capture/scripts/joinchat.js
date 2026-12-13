// はる: 通知から開いたHome → 「行ける！」→ 「チャット」→ ゆうきからメッセージが届く
const mock = require('../mock');
module.exports = async ({ p, hold }) => {
  const iso = (sec) => new Date(globalThis.__NOW__ + sec * 1000).toISOString();
  globalThis.__RPC__.plan_chat_info = () => [{ room: 'room-yuki-haru', member_ids: [mock.YUKI, mock.ME], open_until: iso(12 * 3600) }];
  globalThis.__RPC__.send_plan_message = () => 'ok';
  const refetch = () => p.evaluate(() => { window.dispatchEvent(new Event('visibilitychange')); window.dispatchEvent(new Event('focus')); });
  await hold(0.9);
  let box = await p.getByLabel('ゆうきさんに行ける！').boundingBox();
  console.log('TAP1', box.x + box.width / 2, box.y + box.height / 2);
  await p.mouse.move(box.x + box.width / 2, box.y + box.height / 2); await p.mouse.down(); await hold(0.12); await p.mouse.up();
  await hold(1.3);
  box = await p.getByText('チャット').first().boundingBox();
  console.log('TAP2', box.x + box.width / 2, box.y + box.height / 2);
  await p.mouse.move(box.x + box.width / 2, box.y + box.height / 2); await p.mouse.down(); await hold(0.12); await p.mouse.up();
  await hold(1.6);
  mock.db.plan_messages.push({ id: 1, room: 'room-yuki-haru', sender_id: mock.YUKI, body: process.env.MSG1 || 'え、はる来てくれるの！', created_at: iso(0) });
  globalThis.__EMIT__('plan_messages'); await hold(1.2);
  mock.db.plan_messages.push({ id: 2, room: 'room-yuki-haru', sender_id: mock.YUKI, body: process.env.MSG2 || '駅前のカフェいるよ〜☕', created_at: iso(0) });
  globalThis.__EMIT__('plan_messages'); await hold(2.0);
};
