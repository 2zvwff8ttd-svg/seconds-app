// 本物のアプリ（web版）を、時計を止めて1コマずつ書き出す
// 使い方: AS=yuki|haru node shoot.js <web> <台本名> <出力dir>
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const mock = require('./mock'); const serve = require('./serve');
const [WEB, SCRIPT, OUT] = process.argv.slice(2);
const b64 = (o) => Buffer.from(JSON.stringify(o)).toString('base64url');
const jwt = `${b64({ alg: 'HS256', typ: 'JWT' })}.${b64({ sub: mock.ME, role: 'authenticated', exp: 4102444800, aud: 'authenticated' })}.sig`;
const session = { access_token: jwt, refresh_token: 'r', token_type: 'bearer', expires_in: 3600, expires_at: 4102444800, user: { id: mock.ME, aud: 'authenticated', role: 'authenticated', email: 'demo@example.com', app_metadata: {}, user_metadata: {}, created_at: '2026-01-01T00:00:00Z' } };
const T0 = new Date('2026-12-16T14:15:00+09:00');
(async () => {
  fs.rmSync(OUT, { recursive: true, force: true }); fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch();
  const W = 390, H = 646; // 9:16 からステータスバー（47pt）を除いた高さ
  const ctx = await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1080 / W });
  await ctx.addInitScript(([s]) => { localStorage.setItem('sb-mock-auth-token', s); localStorage.setItem('majihima.whatsNewSeen', '1.0.9'); localStorage.setItem('majihima.homeTourSeen', '1'); localStorage.setItem('majihima.onboardingSeen', '1'); }, [JSON.stringify(session)]);
  await ctx.route('http://mock.local/**', (r) => r.fulfill(mock.handle(r.request(), process.env.LOG ? (m) => console.log('API', m) : undefined)));
  await ctx.route('http://app.local/**', serve(WEB));
  // リアルタイム更新（Supabase Realtime の phoenix プロトコル v2）を作り物で返す。__EMIT__(table) で「変更があった」と知らせる
  const subs = [];
  await ctx.routeWebSocket(/mock\.local/, (ws) => {
    ws.onMessage((raw) => {
      let m; try { m = JSON.parse(String(raw)); } catch { return; }
      const [jr, ref, topic, event, payload] = m;
      if (event === 'phx_join') {
        const pcs = ((payload && payload.config && payload.config.postgres_changes) || []).map((c, i) => ({ ...c, id: 1000 + subs.length * 10 + i }));
        subs.push({ ws, jr, topic, pcs });
        ws.send(JSON.stringify([jr, ref, topic, 'phx_reply', { status: 'ok', response: { postgres_changes: pcs } }]));
        ws.send(JSON.stringify([jr, null, topic, 'system', { status: 'ok', message: 'Subscribed to PostgreSQL', extension: 'postgres_changes', channel: topic.replace('realtime:', '') }]));
      } else if (ref) {
        ws.send(JSON.stringify([jr, ref, topic, 'phx_reply', { status: 'ok', response: {} }]));
      }
    });
  });
  globalThis.__EMIT__ = (table) => {
    for (const s of subs) for (const c of s.pcs) if (c.table === table) {
      s.ws.send(JSON.stringify([s.jr, null, s.topic, 'postgres_changes', { ids: [c.id], data: { schema: 'public', table, commit_timestamp: new Date().toISOString(), eventType: 'INSERT', type: 'INSERT', new: {}, old: {}, columns: [], errors: null } }]));
    }
  };
  const p = await ctx.newPage();
  await p.clock.install({ time: T0 });
  globalThis.__NOW__ = T0.getTime();
  // 今暇にしたら、その行を作る（本物のサーバーと同じ1時間）
  globalThis.__RPC__ = {
    set_instant_availability: (a) => { mock.db.instant_availability = mock.db.instant_availability.filter((x) => x.user_id !== mock.ME); const row = { user_id: mock.ME, duration: a.d, visibility: a.v, note: a.n ?? null, expires_at: new Date(globalThis.__NOW__ + 3600e3).toISOString(), created_at: new Date(globalThis.__NOW__).toISOString() }; mock.db.instant_availability.push(row); return row; },
    join_instant: (a) => { mock.db.play_invites.push({ id: 'pi1', from_user_id: a.target, to_user_id: mock.ME, week_start: '2026-12-14', day_of_week: 3, start_time: '14:00:00', end_time: '15:30:00', message: 'カフェ', status: 'accepted', instant_join: true, accepted_at: new Date(globalThis.__NOW__).toISOString(), created_at: new Date(globalThis.__NOW__).toISOString(), reminded_at: null }); return 'ok'; },
  };
  if (process.env.OVERLAP) {
    const row = (u, d, a, b) => ({ id: u + d + a, user_id: u, day_of_week: d, start_time: `${String(a).padStart(2, '0')}:00:00`, end_time: `${String(b).padStart(2, '0')}:00:00`, repeat_weekly: false, week_start: '2026-12-14', created_at: '2026-12-14T00:00:00Z' });
    const rows = [row(mock.YUKI, 3, 16, 18), row(mock.F1, 3, 16, 20), row(mock.F2, 3, 16, 18),
      row(mock.YUKI, 4, 12, 16), row(mock.F1, 4, 12, 16), row(mock.F2, 4, 12, 16),
      row(mock.YUKI, 5, 14, 18), row(mock.F1, 5, 14, 18), row(mock.F2, 5, 14, 18), row(mock.F3, 5, 14, 18),
      row(mock.YUKI, 6, 12, 16), row(mock.F1, 6, 12, 16), row(mock.F3, 6, 12, 16)];
    globalThis.__RPC__.effective_availability = () => rows;
  }
  if (process.env.AS && process.env.AS !== 'yuki') mock.db.instant_availability.push({ user_id: mock.YUKI, duration: '1h', visibility: 'friends', note: process.env.NOTE || 'カフェ', expires_at: new Date(T0.getTime() + 3540e3).toISOString(), created_at: T0.toISOString() });
  // 人が作った設定（前回の設定）: ひとこと「カフェ」
  if (!process.env.AS || process.env.AS === 'yuki') await p.addInitScript(([id, note]) => localStorage.setItem('majihima.instantSettings.' + id, JSON.stringify({ duration: '1h', visibility: 'friends', note })), [mock.ME, process.env.NOTE || 'カフェ']);
  await p.goto('http://app.local/');
  // 読み込みが終わるまで、時計を少しずつ進める
  for (let i = 0; i < 40; i++) { await p.clock.runFor(100); await p.waitForTimeout(30); }
  let n = 0;
  const frame = async () => { await p.screenshot({ path: path.join(OUT, String(n++).padStart(5, '0') + '.png') }); };
  const hold = async (sec) => { for (let i = 0; i < Math.round(sec * 30); i++) { await p.clock.runFor(1000 / 30); globalThis.__NOW__ += 1000 / 30; await p.waitForTimeout(5); await frame(); } };
  const EVT = {};
  const script = require('./scripts/' + SCRIPT);
  await script({ p, hold, frame, ev: (k) => { EVT[k] = n; } });
  fs.writeFileSync(path.join(OUT, 'events.json'), JSON.stringify(EVT));
  await b.close();
  console.log('frames', n);
})();
