// 本物のアプリ（web版）を、作り物のサーバーで動かすための最小のデータ
const YUKI = '00000000-0000-0000-0000-0000000000a1';
const F1 = '00000000-0000-0000-0000-0000000000b1', F2 = '00000000-0000-0000-0000-0000000000b2', F3 = '00000000-0000-0000-0000-0000000000b3';
const ME = { yuki: YUKI, haru: F1, sora: F2, mei: F3 }[process.env.AS || 'yuki'] || YUKI;
const OTHERS = [YUKI, F1, F2, F3].filter((x) => x !== ME);
const now = () => new Date(globalThis.__NOW__ || Date.now());
const user = (id, username, display_name) => ({ id, username, display_name, avatar_url: null, push_enabled: true, created_at: '2026-04-01T00:00:00Z' });
const db = {
  users: [user(YUKI, 'yuki', 'ゆうき'), user(F1, 'haru', 'はる'), user(F2, 'sora', 'そら'), user(F3, 'mei', 'めい')],
  friendships: OTHERS.map((f, i) => ({ id: 'fs' + i, user_id: ME, friend_id: f, status: 'accepted', created_at: '2026-04-10T00:00:00Z' })),
  friend_groups: OTHERS.map((f) => ({ user_id: ME, friend_id: f, group_type: process.env.BEST && [F1, F2].includes(f) ? 'best_friend' : 'friend' })),
  instant_availability: [],
  play_invites: [],
  notifications: [],
  plan_messages: [],
};
function filterRows(rows, params) {
  for (const [k, v] of params) {
    if (['select', 'order', 'limit', 'offset', 'or', 'on_conflict', 'columns'].includes(k)) continue;
    const m = /^(eq|neq|in|gt|gte|lt|lte|is)\.(.*)$/.exec(v); if (!m) continue;
    const [, op, val] = m;
    rows = rows.filter((r) => {
      const x = r[k];
      if (op === 'eq') return String(x) === val;
      if (op === 'neq') return String(x) !== val;
      if (op === 'in') return val.replace(/^\(|\)$/g, '').split(',').map((s) => s.replace(/"/g, '')).includes(String(x));
      if (op === 'gt') return String(x) > val; if (op === 'gte') return String(x) >= val;
      if (op === 'lt') return String(x) < val; if (op === 'lte') return String(x) <= val;
      if (op === 'is') return val === 'null' ? x == null : true;
      return true;
    });
  }
  return rows;
}
function handle(req, log) {
  const u = new URL(req.url()); const method = req.method(); const accept = req.headers()['accept'] || '';
  const json = (body, status = 200) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
  if (u.pathname === '/auth/v1/user') return json({ id: ME, aud: 'authenticated', role: 'authenticated', email: 'demo@example.com', app_metadata: {}, user_metadata: {} });
  if (u.pathname.startsWith('/rest/v1/rpc/')) {
    const fn = u.pathname.split('/').pop(); log && log('RPC ' + fn + ' ' + (req.postData() || ''));
    if (globalThis.__RPC__ && globalThis.__RPC__[fn]) return json(globalThis.__RPC__[fn](JSON.parse(req.postData() || '{}')));
    return json([]);
  }
  const table = u.pathname.replace('/rest/v1/', '');
  let rows = db[table];
  log && log(method + ' ' + table + ' ' + u.search);
  if (!rows) return json([]);
  if (method === 'GET' || method === 'HEAD') {
    rows = filterRows(rows, u.searchParams);
    if (table === 'friendships') {
      const pick = (id) => { const x = db.users.find((y) => y.id === id); return x && { id: x.id, username: x.username, display_name: x.display_name, avatar_url: x.avatar_url }; };
      rows = rows.map((r) => ({ ...r, sender: pick(r.user_id), receiver: pick(r.friend_id) }));
    }
    if (accept.includes('vnd.pgrst.object')) return rows.length ? json(rows[0]) : json(null);
    return json(rows);
  }
  if (method === 'POST') { const body = JSON.parse(req.postData() || '{}'); const arr = Array.isArray(body) ? body : [body]; db[table].push(...arr); return json(accept.includes('vnd.pgrst.object') ? arr[0] : arr, 201); }
  if (method === 'DELETE') { const del = filterRows(rows, u.searchParams); db[table] = rows.filter((r) => !del.includes(r)); return json([], 200); }
  if (method === 'PATCH') { const body = JSON.parse(req.postData() || '{}'); filterRows(rows, u.searchParams).forEach((r) => Object.assign(r, body)); return json([]); }
  return json([]);
}
module.exports = { db, handle, ME, YUKI, F1, F2, F3 };
