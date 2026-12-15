// Starvane server (Cloudflare Worker).
// Serves the game files and the /api/* routes for accounts:
//   sign-in with Google, Facebook, or email + password; sessions; username + kingdom name.
//
// Needs (see docs/SETUP_ACCOUNTS.md and docs/SETUP_PAYMENTS.md):
//   D1 database bound as DB
//   Secrets (optional per provider): GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, FACEBOOK_APP_ID, FACEBOOK_APP_SECRET
//   Password-reset emails (optional): RESEND_API_KEY, MAIL_FROM (e.g. "Starvane <noreply@yourdomain.com>")
//   Stargem purchases (optional): STRIPE_SECRET_KEY, STRIPE_WEBHOOK_SECRET

const SESSION_DAYS = 30;
const enc = new TextEncoder();

// ------------------------------------------------------------------ helpers
const json = (data, status = 200, headers = {}) =>
  new Response(JSON.stringify(data), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', ...headers } });

const b64url = buf => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const randomToken = (n = 32) => b64url(crypto.getRandomValues(new Uint8Array(n)));
const sha256 = async s => b64url(await crypto.subtle.digest('SHA-256', enc.encode(s)));

function cookies(req) {
  const out = {};
  (req.headers.get('cookie') || '').split(';').forEach(p => {
    const i = p.indexOf('=');
    if (i > 0) out[p.slice(0, i).trim()] = decodeURIComponent(p.slice(i + 1).trim());
  });
  return out;
}
function cookie(name, value, { maxAge, path = '/' } = {}) {
  let c = `${name}=${encodeURIComponent(value)}; Path=${path}; HttpOnly; Secure; SameSite=Lax`;
  if (maxAge !== undefined) c += `; Max-Age=${maxAge}`;
  return c;
}

// Passwords: PBKDF2-SHA256, 100,000 rounds (the maximum Workers allow), 16-byte salt.
async function hashPassword(password, saltB64) {
  const salt = saltB64 ? Uint8Array.from(atob(saltB64), c => c.charCodeAt(0)) : crypto.getRandomValues(new Uint8Array(16));
  const key = await crypto.subtle.importKey('raw', enc.encode(password), 'PBKDF2', false, ['deriveBits']);
  const bits = await crypto.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt, iterations: 100000 }, key, 256);
  return { hash: b64url(bits), salt: btoa(String.fromCharCode(...salt)) };
}
function safeEqual(a, b) {
  if (a.length !== b.length) return false;
  let r = 0;
  for (let i = 0; i < a.length; i++) r |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return r === 0;
}

const EMAIL_RE = /^[^\s@]{1,64}@[^\s@]{1,190}\.[^\s@]{2,24}$/;
const USERNAME_RE = /^[A-Za-z0-9_]{3,16}$/;
const KINGDOM_RE = /^[\p{L}\p{N}][\p{L}\p{N} '\-]{1,18}[\p{L}\p{N}]$/u;

// ------------------------------------------------------------------ database
let schemaReady = false;
async function ensureSchema(db) {
  if (schemaReady) return;
  await db.batch([
    db.prepare(`CREATE TABLE IF NOT EXISTS users (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      email TEXT UNIQUE,
      pw_hash TEXT, pw_salt TEXT,
      google_id TEXT UNIQUE, facebook_id TEXT UNIQUE,
      username TEXT, username_lc TEXT UNIQUE,
      kingdom TEXT,
      created_at INTEGER NOT NULL, last_login INTEGER)`),
    db.prepare(`CREATE TABLE IF NOT EXISTS sessions (
      token_hash TEXT PRIMARY KEY, user_id INTEGER NOT NULL, expires INTEGER NOT NULL)`),
    db.prepare(`CREATE TABLE IF NOT EXISTS login_attempts (
      key TEXT PRIMARY KEY, count INTEGER NOT NULL, first_at INTEGER NOT NULL)`),
    db.prepare(`CREATE INDEX IF NOT EXISTS sessions_user ON sessions(user_id)`),
    db.prepare(`CREATE TABLE IF NOT EXISTS saves (
      user_id INTEGER PRIMARY KEY, data TEXT NOT NULL, updated_at INTEGER NOT NULL)`),
    db.prepare(`CREATE TABLE IF NOT EXISTS resets (
      token_hash TEXT PRIMARY KEY, user_id INTEGER NOT NULL, expires INTEGER NOT NULL)`),
    db.prepare(`CREATE TABLE IF NOT EXISTS purchases (
      session_id TEXT PRIMARY KEY, user_id INTEGER NOT NULL, pack TEXT NOT NULL, gems INTEGER NOT NULL,
      amount INTEGER NOT NULL, currency TEXT NOT NULL, credited INTEGER NOT NULL DEFAULT 0, created_at INTEGER NOT NULL)`),
    // Invites: every account gets one short code; a new player who joins with it is linked to the friend who invited them.
    db.prepare(`CREATE TABLE IF NOT EXISTS invite_codes (user_id INTEGER PRIMARY KEY, code TEXT UNIQUE NOT NULL)`),
    db.prepare(`CREATE TABLE IF NOT EXISTS referrals (
      friend_id INTEGER PRIMARY KEY, inviter_id INTEGER NOT NULL, created_at INTEGER NOT NULL,
      qualified_at INTEGER, inviter_got INTEGER NOT NULL DEFAULT 0, friend_got INTEGER NOT NULL DEFAULT 0)`),
    db.prepare(`CREATE INDEX IF NOT EXISTS referrals_inviter ON referrals(inviter_id)`),
    // Friends added by username (always both ways) — friends can visit (look at) each other's villages.
    db.prepare(`CREATE TABLE IF NOT EXISTS friends (user_id INTEGER NOT NULL, friend_id INTEGER NOT NULL, created_at INTEGER NOT NULL, PRIMARY KEY (user_id, friend_id))`),
    // Alliances: up to 30 players with a shared chat, trading, a treasury that levels the alliance up, and a daily chest.
    db.prepare(`CREATE TABLE IF NOT EXISTS alliances (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, name_lc TEXT UNIQUE NOT NULL, tag TEXT NOT NULL,
      emblem INTEGER NOT NULL DEFAULT 0, color INTEGER NOT NULL DEFAULT 0, descr TEXT NOT NULL DEFAULT '', open INTEGER NOT NULL DEFAULT 1,
      min_era INTEGER NOT NULL DEFAULT 1, xp INTEGER NOT NULL DEFAULT 0, created_at INTEGER NOT NULL)`),
    db.prepare(`CREATE TABLE IF NOT EXISTS ally_members (user_id INTEGER PRIMARY KEY, alliance_id INTEGER NOT NULL, role TEXT NOT NULL,
      joined_at INTEGER NOT NULL, given INTEGER NOT NULL DEFAULT 0, chest_day TEXT NOT NULL DEFAULT '')`),
    db.prepare(`CREATE INDEX IF NOT EXISTS ally_members_a ON ally_members(alliance_id)`),
    db.prepare(`CREATE TABLE IF NOT EXISTS ally_requests (user_id INTEGER NOT NULL, alliance_id INTEGER NOT NULL, at INTEGER NOT NULL, PRIMARY KEY (user_id, alliance_id))`),
    db.prepare(`CREATE TABLE IF NOT EXISTS ally_chat (id INTEGER PRIMARY KEY AUTOINCREMENT, alliance_id INTEGER NOT NULL, user_id INTEGER, kind TEXT NOT NULL, text TEXT NOT NULL, at INTEGER NOT NULL)`),
    db.prepare(`CREATE INDEX IF NOT EXISTS ally_chat_a ON ally_chat(alliance_id, id)`),
    db.prepare(`CREATE TABLE IF NOT EXISTS ally_trades (id INTEGER PRIMARY KEY AUTOINCREMENT, alliance_id INTEGER NOT NULL, user_id INTEGER NOT NULL,
      give_k TEXT NOT NULL, give_n INTEGER NOT NULL, want_k TEXT NOT NULL, want_n INTEGER NOT NULL, at INTEGER NOT NULL, taken_by INTEGER, done INTEGER NOT NULL DEFAULT 0)`),
    db.prepare(`CREATE INDEX IF NOT EXISTS ally_trades_a ON ally_trades(alliance_id, done)`),
    // Player stalls: goods a player put on sale that friends and alliance mates can buy.
    db.prepare(`CREATE TABLE IF NOT EXISTS stall_items (id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER NOT NULL, k TEXT NOT NULL, q INTEGER NOT NULL, price INTEGER NOT NULL,
      at INTEGER NOT NULL, buyer_id INTEGER, sold_at INTEGER, gone INTEGER NOT NULL DEFAULT 0)`),
    db.prepare(`CREATE INDEX IF NOT EXISTS stall_items_u ON stall_items(user_id, gone)`),
    // Helping friends: 3 helps a day; each helps one building's current (or next) job go 10% faster.
    db.prepare(`CREATE TABLE IF NOT EXISTS helps (id INTEGER PRIMARY KEY AUTOINCREMENT, from_id INTEGER NOT NULL, to_id INTEGER NOT NULL, bid TEXT NOT NULL, day TEXT NOT NULL, at INTEGER NOT NULL, applied INTEGER NOT NULL DEFAULT 0, UNIQUE (from_id, to_id, bid, day))`),
    db.prepare(`CREATE INDEX IF NOT EXISTS helps_to ON helps(to_id, applied)`),
    // goods waiting for a player (a trade partner paid them, or their own offer came back)
    db.prepare(`CREATE TABLE IF NOT EXISTS ally_deliv (id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER NOT NULL, k TEXT NOT NULL, n INTEGER NOT NULL, from_name TEXT, why TEXT NOT NULL, at INTEGER NOT NULL)`),
  ]);
  for (const sql of ["ALTER TABLE ally_members ADD COLUMN don_day TEXT NOT NULL DEFAULT ''", 'ALTER TABLE ally_members ADD COLUMN don_xp INTEGER NOT NULL DEFAULT 0',
    "ALTER TABLE stall_items ADD COLUMN scope TEXT NOT NULL DEFAULT 'world'"])
    try { await db.prepare(sql).run(); } catch (e) { /* the column is already there */ }
  schemaReady = true;
}

async function createSession(env, userId, remember) {
  const token = randomToken();
  const days = remember ? SESSION_DAYS : 1;
  await env.DB.prepare('INSERT INTO sessions (token_hash, user_id, expires) VALUES (?, ?, ?)')
    .bind(await sha256(token), userId, Date.now() + days * 86400000).run();
  await env.DB.prepare('UPDATE users SET last_login = ? WHERE id = ?').bind(Date.now(), userId).run();
  // "Keep me signed in": a 30-day cookie; otherwise a browser-session cookie
  return cookie('sv_session', token, remember ? { maxAge: SESSION_DAYS * 86400 } : {});
}

async function currentUser(req, env) {
  const t = cookies(req).sv_session;
  if (!t) return null;
  const row = await env.DB.prepare(
    `SELECT u.* FROM sessions s JOIN users u ON u.id = s.user_id WHERE s.token_hash = ? AND s.expires > ?`)
    .bind(await sha256(t), Date.now()).first();
  return row || null;
}

const publicUser = u => ({
  username: u.username, kingdom: u.kingdom, email: u.email,
  providers: [u.google_id && 'Google', u.facebook_id && 'Facebook', u.pw_hash && 'Email'].filter(Boolean),
  profileDone: !!(u.username && u.kingdom),
});

// Simple brute-force protection: max 8 failed logins per email and 30 per IP address per 15 minutes.
async function tooManyAttempts(env, key) {
  const row = await env.DB.prepare('SELECT count, first_at FROM login_attempts WHERE key = ?').bind(key).first();
  const limit = key.startsWith('i:') ? 30 : 8;
  return row && row.count >= limit && Date.now() - row.first_at < 15 * 60000;
}
async function noteFailure(env, key) {
  const row = await env.DB.prepare('SELECT count, first_at FROM login_attempts WHERE key = ?').bind(key).first();
  if (!row || Date.now() - row.first_at > 15 * 60000)
    await env.DB.prepare('INSERT OR REPLACE INTO login_attempts (key, count, first_at) VALUES (?, 1, ?)').bind(key, Date.now()).run();
  else await env.DB.prepare('UPDATE login_attempts SET count = count + 1 WHERE key = ?').bind(key).run();
}

// Find or create a user for a social login; link by email if an account already exists.
async function socialUser(env, provider, providerId, email) {
  const col = provider === 'google' ? 'google_id' : 'facebook_id';
  let u = await env.DB.prepare(`SELECT * FROM users WHERE ${col} = ?`).bind(providerId).first();
  if (u) return u;
  if (email) {
    u = await env.DB.prepare('SELECT * FROM users WHERE email = ?').bind(email).first();
    if (u) {
      await env.DB.prepare(`UPDATE users SET ${col} = ? WHERE id = ?`).bind(providerId, u.id).run();
      return u;
    }
  }
  const r = await env.DB.prepare(`INSERT INTO users (email, ${col}, created_at) VALUES (?, ?, ?)`)
    .bind(email || null, providerId, Date.now()).run();
  return { id: r.meta.last_row_id };
}

// ------------------------------------------------------------------ OAuth (Google, Facebook)
function startOAuth(url, provider, env, remember) {
  const state = randomToken(16);
  const redirect = `${url.origin}/api/auth/${provider}/callback`;
  let target;
  if (provider === 'google') {
    target = 'https://accounts.google.com/o/oauth2/v2/auth?' + new URLSearchParams({
      client_id: env.GOOGLE_CLIENT_ID, redirect_uri: redirect, response_type: 'code',
      scope: 'openid email profile', state, prompt: 'select_account',
    });
  } else {
    target = 'https://www.facebook.com/v19.0/dialog/oauth?' + new URLSearchParams({
      client_id: env.FACEBOOK_APP_ID, redirect_uri: redirect, state, scope: 'email,public_profile',
    });
  }
  const h = new Headers({ location: target });
  h.append('set-cookie', cookie('sv_oauth', `${state}.${remember ? 1 : 0}`, { maxAge: 600 }));
  return new Response(null, { status: 302, headers: h });
}

async function finishOAuth(req, url, provider, env) {
  const fail = why => Response.redirect(`${url.origin}/?login_error=${encodeURIComponent(why)}`, 302);
  const [state, rem] = (cookies(req).sv_oauth || '').split('.');
  if (!state || url.searchParams.get('state') !== state) return fail('state');
  const code = url.searchParams.get('code');
  if (!code) return fail('cancelled');
  const redirect = `${url.origin}/api/auth/${provider}/callback`;
  let providerId, email;
  try {
    if (provider === 'google') {
      const tok = await fetch('https://oauth2.googleapis.com/token', {
        method: 'POST', headers: { 'content-type': 'application/x-www-form-urlencoded' },
        body: new URLSearchParams({ code, client_id: env.GOOGLE_CLIENT_ID, client_secret: env.GOOGLE_CLIENT_SECRET, redirect_uri: redirect, grant_type: 'authorization_code' }),
      }).then(r => r.json());
      if (!tok.id_token) return fail('google');
      // The ID token comes straight from Google over TLS in this server-to-server call, so its payload can be read directly.
      const payload = JSON.parse(atob(tok.id_token.split('.')[1].replace(/-/g, '+').replace(/_/g, '/')));
      if (payload.aud !== env.GOOGLE_CLIENT_ID) return fail('google');
      providerId = payload.sub;
      email = payload.email_verified ? String(payload.email).toLowerCase() : null;
    } else {
      const tok = await fetch('https://graph.facebook.com/v19.0/oauth/access_token?' + new URLSearchParams({
        client_id: env.FACEBOOK_APP_ID, client_secret: env.FACEBOOK_APP_SECRET, redirect_uri: redirect, code,
      })).then(r => r.json());
      if (!tok.access_token) return fail('facebook');
      const me = await fetch('https://graph.facebook.com/me?' + new URLSearchParams({ fields: 'id,email', access_token: tok.access_token })).then(r => r.json());
      if (!me.id) return fail('facebook');
      providerId = me.id;
      email = me.email ? String(me.email).toLowerCase() : null;
    }
  } catch (e) {
    return fail(provider);
  }
  const u = await socialUser(env, provider, providerId, email);
  const h = new Headers({ location: `${url.origin}/` });
  h.append('set-cookie', await createSession(env, u.id, rem === '1'));
  h.append('set-cookie', cookie('sv_oauth', '', { maxAge: 0 }));
  return new Response(null, { status: 302, headers: h });
}

// ------------------------------------------------------------------ password reset (email via Resend)
const RESET_MAIL = {
  en: { subject: 'Reset your Starvane password', hi: 'Hail, Jarl!', body: 'Someone (hopefully you) asked to reset the password for your Starvane account. The link works for 1 hour.', btn: 'Choose a new password', ignore: "If you didn't ask for this, you can ignore this email. Your password stays the same." },
  de: { subject: 'Dein Starvane-Passwort zurücksetzen', hi: 'Heil, Jarl!', body: 'Jemand (hoffentlich du) möchte das Passwort deines Starvane-Kontos zurücksetzen. Der Link gilt 1 Stunde.', btn: 'Neues Passwort wählen', ignore: 'Wenn du das nicht warst, ignoriere diese E-Mail einfach. Dein Passwort bleibt gleich.' },
  es: { subject: 'Restablece tu contraseña de Starvane', hi: '¡Salve, Jarl!', body: 'Alguien (esperamos que tú) pidió restablecer la contraseña de tu cuenta de Starvane. El enlace vale 1 hora.', btn: 'Elegir una contraseña nueva', ignore: 'Si no lo pediste, ignora este correo. Tu contraseña no cambia.' },
};
async function sendResetMail(env, to, link, lang) {
  const t = RESET_MAIL[lang] || RESET_MAIL.en;
  const html = `<div style="font-family:Arial,sans-serif;max-width:480px;margin:auto;padding:24px;background:#F8EFDA;border-radius:16px;color:#1E1A26">
    <h2 style="margin:0 0 12px">${t.hi}</h2><p>${t.body}</p>
    <p style="text-align:center;margin:28px 0"><a href="${link}" style="background:#3E9B1F;color:#fff;padding:12px 22px;border-radius:12px;text-decoration:none;font-weight:bold">${t.btn}</a></p>
    <p style="font-size:13px;color:#5A5A6A">${t.ignore}</p></div>`;
  const r = await fetch('https://api.resend.com/emails', {
    method: 'POST', headers: { authorization: `Bearer ${env.RESEND_API_KEY}`, 'content-type': 'application/json' },
    body: JSON.stringify({ from: env.MAIL_FROM, to: [to], subject: t.subject, html }),
  });
  return r.ok;
}

// ------------------------------------------------------------------ Stargem purchases (Stripe Checkout)
// Prices live on the server so nobody can change them in the browser.
const PACKS = { handful: [100, 199], pouch: [275, 499], chest: [600, 999], vault: [1300, 1999], hoard: [3500, 4999], treasury: [7500, 9999] };   // [Stargems, euro cents]
const hex = buf => [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join('');
async function stripeSignatureOk(raw, header, secret) {
  const parts = Object.fromEntries((header || '').split(',').map(p => p.split('=')).filter(p => p.length === 2).map(([k, v]) => [k, v]));
  const sigs = (header || '').split(',').filter(p => p.startsWith('v1=')).map(p => p.slice(3));
  const t = +parts.t;
  if (!t || !sigs.length || Math.abs(Date.now() / 1000 - t) > 300) return false;
  const key = await crypto.subtle.importKey('raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const want = hex(await crypto.subtle.sign('HMAC', key, enc.encode(`${t}.${raw}`)));
  return sigs.some(sg => safeEqual(sg, want));
}
async function stripeWebhook(req, env) {
  if (!env.STRIPE_WEBHOOK_SECRET) return json({ error: 'not_set_up' }, 503);
  const raw = await req.text();
  if (!(await stripeSignatureOk(raw, req.headers.get('stripe-signature'), env.STRIPE_WEBHOOK_SECRET))) return json({ error: 'bad_signature' }, 400);
  const ev = JSON.parse(raw);
  if (ev.type === 'checkout.session.completed' || ev.type === 'checkout.session.async_payment_succeeded') {
    const cs = ev.data.object, m = cs.metadata || {}, pack = PACKS[m.pack];
    if (cs.payment_status === 'paid' && pack && m.user_id) {
      await env.DB.prepare(`INSERT OR IGNORE INTO purchases (session_id, user_id, pack, gems, amount, currency, credited, created_at) VALUES (?, ?, ?, ?, ?, ?, 0, ?)`)
        .bind(cs.id, +m.user_id, m.pack, pack[0], cs.amount_total || pack[1], cs.currency || 'eur', Date.now()).run();
    }
  }
  return json({ received: true });
}

// ------------------------------------------------------------------ friends, visits, alliances
const ALLY_MAX = 30, FRIENDS_MAX = 100, TRADES_PER_PLAYER = 3;
// alliance level from its treasury xp; level n needs ALLY_XP[n - 1] xp (max level 10)
// Clash-of-Clans pace: even a full, busy alliance needs weeks per level near the top.
const ALLY_XP = [0, 5000, 15000, 35000, 70000, 125000, 200000, 320000, 480000, 700000];
const DON_COINS_PER_XP = 100, DON_XP_DAY = 300;   // each member can add at most 300 XP a day from Runecoin (30,000 Runecoin)
const allyLevel = xp => { let l = 1; while (l < ALLY_XP.length && xp >= ALLY_XP[l]) l++; return l; };
const GOOD_RE = /^[a-z][a-z0-9_]{1,30}$/;
const today = () => new Date().toISOString().slice(0, 10);
const ALLY_NAME_RE = /^[\p{L}\p{N}][\p{L}\p{N} '\-]{1,18}[\p{L}\p{N}]$/u;
const cleanText = (s, max) => String(s || '').replace(/[\u0000-\u001f\u007f‪-‮⁦-⁩]/g, ' ').replace(/\s+/g, ' ').trim().slice(0, max);

async function social(env, u, path, method, body, url) {
  const DB = env.DB, now = Date.now();
  const one = (sql, ...a) => DB.prepare(sql).bind(...a).first();
  const all = async (sql, ...a) => (await DB.prepare(sql).bind(...a).all()).results || [];
  const run = (sql, ...a) => DB.prepare(sql).bind(...a).run();
  const userByName = n => one('SELECT id, username, kingdom FROM users WHERE username_lc = ?', String(n || '').toLowerCase());
  const membership = id => one('SELECT m.*, a.name, a.xp FROM ally_members m JOIN alliances a ON a.id = m.alliance_id WHERE m.user_id = ?', id);
  const say = (aid, kind, text, uid = null) => run('INSERT INTO ally_chat (alliance_id, user_id, kind, text, at) VALUES (?, ?, ?, ?, ?)', aid, uid, kind, text, now);
  const deliver = (uid, k, n, from, why) => run('INSERT INTO ally_deliv (user_id, k, n, from_name, why, at) VALUES (?, ?, ?, ?, ?, ?)', uid, k, n, from, why, now);
  // a player leaving (or kicked): their open offers are taken down and the goods go back to them
  const dropTrades = async (uid, aid) => {
    for (const t of await all('SELECT * FROM ally_trades WHERE user_id = ? AND alliance_id = ? AND done = 0', uid, aid)) {
      const r = await run('UPDATE ally_trades SET done = 2 WHERE id = ? AND done = 0', t.id);
      if (r.meta.changes) await deliver(uid, t.give_k, t.give_n, null, 'back');
    }
  };
  const addXp = async (aid, n) => {
    const before = await one('SELECT xp FROM alliances WHERE id = ?', aid);
    await run('UPDATE alliances SET xp = xp + ? WHERE id = ?', n, aid);
    const l0 = allyLevel(before ? before.xp : 0), l1 = allyLevel((before ? before.xp : 0) + n);
    if (l1 > l0) await say(aid, 'level', JSON.stringify({ l: l1 }));
  };

  // ---- friends
  if (path === '/api/friends' && method === 'GET') {
    const rows = await all(`SELECT u.username, u.kingdom, 'added' AS via, json_extract(s.data, '$.S.era') AS era, s.updated_at AS seen FROM friends f
        JOIN users u ON u.id = f.friend_id LEFT JOIN saves s ON s.user_id = u.id WHERE f.user_id = ?
      UNION SELECT u.username, u.kingdom, 'invite', json_extract(s.data, '$.S.era'), s.updated_at FROM referrals r
        JOIN users u ON u.id = r.friend_id LEFT JOIN saves s ON s.user_id = u.id WHERE r.inviter_id = ?
      UNION SELECT u.username, u.kingdom, 'invite', json_extract(s.data, '$.S.era'), s.updated_at FROM referrals r
        JOIN users u ON u.id = r.inviter_id LEFT JOIN saves s ON s.user_id = u.id WHERE r.friend_id = ?`, u.id, u.id, u.id);
    const seen = new Map();
    for (const r of rows) if (r.username && !seen.has(r.username)) seen.set(r.username, { name: r.username, kingdom: r.kingdom, via: r.via, era: +r.era || 1, seen: r.seen || 0 });
    return json({ friends: [...seen.values()].sort((a, b) => b.seen - a.seen) });
  }
  if (path === '/api/friends/add' && method === 'POST') {
    const f = await userByName(body.name);
    if (!f || !f.username) return json({ error: 'no_player' }, 404);
    if (f.id === u.id) return json({ error: 'self' }, 409);
    const n = await one('SELECT COUNT(*) AS n FROM friends WHERE user_id = ?', u.id);
    if (n && n.n >= FRIENDS_MAX) return json({ error: 'friends_full' }, 409);
    await run('INSERT OR IGNORE INTO friends (user_id, friend_id, created_at) VALUES (?, ?, ?)', u.id, f.id, now);
    await run('INSERT OR IGNORE INTO friends (user_id, friend_id, created_at) VALUES (?, ?, ?)', f.id, u.id, now);
    return json({ ok: true, friend: { name: f.username, kingdom: f.kingdom } });
  }
  if (path === '/api/friends/remove' && method === 'POST') {
    const f = await userByName(body.name);
    if (f) { await run('DELETE FROM friends WHERE user_id = ? AND friend_id = ?', u.id, f.id); await run('DELETE FROM friends WHERE user_id = ? AND friend_id = ?', f.id, u.id); }
    return json({ ok: true });
  }
  // ---- visit: friends (added or invited) and alliance mates can look at each other's village
  if (path === '/api/visit' && method === 'GET') {
    const f = await userByName(url.searchParams.get('u'));
    if (!f) return json({ error: 'no_player' }, 404);
    const ok = f.id === u.id || await one('SELECT 1 AS x FROM friends WHERE user_id = ? AND friend_id = ?', u.id, f.id)
      || await one('SELECT 1 AS x FROM referrals WHERE (friend_id = ? AND inviter_id = ?) OR (friend_id = ? AND inviter_id = ?)', u.id, f.id, f.id, u.id)
      || await one('SELECT 1 AS x FROM ally_members a JOIN ally_members b ON a.alliance_id = b.alliance_id WHERE a.user_id = ? AND b.user_id = ?', u.id, f.id);
    if (!ok) return json({ error: 'not_friends' }, 403);
    const s = await one('SELECT data FROM saves WHERE user_id = ?', f.id);
    return json({ name: f.username, kingdom: f.kingdom, save: s ? JSON.parse(s.data) : null });
  }

  // ---- player stalls (friends' market)
  // friends = added friends, invite friends (either way) and alliance mates
  const related = `SELECT friend_id AS id FROM friends WHERE user_id = ?1 UNION SELECT friend_id FROM referrals WHERE inviter_id = ?1
    UNION SELECT inviter_id FROM referrals WHERE friend_id = ?1 UNION SELECT b.user_id FROM ally_members a JOIN ally_members b ON a.alliance_id = b.alliance_id WHERE a.user_id = ?1 AND b.user_id != ?1`;
  if (path === '/api/stall/put' && method === 'POST') {
    const k = String(body.k || ''), q = body.q | 0, price = body.price | 0;
    if (!GOOD_RE.test(k) || q < 1 || q > 99 || price < 1 || price > 1e8) return json({ error: 'bad_trade' }, 400);
    const n = await one('SELECT COUNT(*) AS n FROM stall_items WHERE user_id = ? AND gone = 0', u.id);
    if (n.n >= 30) return json({ error: 'trades_full' }, 409);
    const scope = body.scope === 'friends' ? 'friends' : 'world';      // World Market (everyone) or friends only
    const r = await run('INSERT INTO stall_items (user_id, k, q, price, at, scope) VALUES (?, ?, ?, ?, ?, ?)', u.id, k, q, price, now, scope);
    return json({ ok: true, id: r.meta.last_row_id });
  }
  if (path === '/api/stall/take' && method === 'POST') {      // take an unsold listing off (withdrawn, or sold to a bot)
    const id = body.id | 0;
    const r = await run('UPDATE stall_items SET gone = 1 WHERE id = ? AND user_id = ? AND buyer_id IS NULL AND gone = 0', id, u.id);
    if (r.meta.changes) return json({ ok: true });
    const s = await one('SELECT s.buyer_id, u.username FROM stall_items s LEFT JOIN users u ON u.id = s.buyer_id WHERE s.id = ? AND s.user_id = ?', id, u.id);
    return json({ ok: false, sold: !!(s && s.buyer_id), buyer: s && s.username });
  }
  if (path === '/api/stall/done' && method === 'POST') {      // coins collected: the listing is finished
    await run('UPDATE stall_items SET gone = 1 WHERE id = ? AND user_id = ?', body.id | 0, u.id);
    return json({ ok: true });
  }
  if (path === '/api/stall/mine' && method === 'GET') {
    const rows = await all('SELECT s.id, s.buyer_id, u.username AS buyer FROM stall_items s LEFT JOIN users u ON u.id = s.buyer_id WHERE s.user_id = ? AND s.gone = 0', u.id);
    return json({ items: rows.map(r => ({ id: r.id, sold: !!r.buyer_id, buyer: r.buyer })) });
  }
  if (path === '/api/stall/friends' && method === 'GET') {
    const rows = await all(`SELECT s.id, s.k, s.q, s.price, s.at, s.scope, u.username AS name, u.kingdom FROM stall_items s JOIN users u ON u.id = s.user_id
      WHERE s.gone = 0 AND s.buyer_id IS NULL AND s.user_id IN (${related}) ORDER BY s.id DESC LIMIT 60`, u.id);
    return json({ items: rows });
  }
  if (path === '/api/stall/world' && method === 'GET') {      // the World Market: a random handful of everyone's offers
    const rows = await all(`SELECT s.id, s.k, s.q, s.price, s.at, u.username AS name, u.kingdom FROM stall_items s JOIN users u ON u.id = s.user_id
      WHERE s.gone = 0 AND s.buyer_id IS NULL AND s.scope = 'world' AND s.user_id != ? ORDER BY RANDOM() LIMIT 30`, u.id);
    return json({ items: rows });
  }
  if (path === '/api/stall/buy' && method === 'POST') {
    const s = await one(`SELECT * FROM stall_items WHERE id = ?2 AND gone = 0 AND buyer_id IS NULL AND user_id != ?1 AND (scope = 'world' OR user_id IN (${related}))`, u.id, body.id | 0);
    if (!s) return json({ error: 'trade_gone' }, 409);
    const r = await run('UPDATE stall_items SET buyer_id = ?, sold_at = ? WHERE id = ? AND buyer_id IS NULL AND gone = 0', u.id, now, s.id);
    if (!r.meta.changes) return json({ error: 'trade_gone' }, 409);
    return json({ ok: true, k: s.k, q: s.q, price: s.price });
  }

  // ---- helping a friend's village while visiting
  const HELPS_DAY = 3;
  const canVisit = async f => f.id === u.id ? false : !!(await one('SELECT 1 AS x FROM friends WHERE user_id = ? AND friend_id = ?', u.id, f.id)
    || await one('SELECT 1 AS x FROM referrals WHERE (friend_id = ? AND inviter_id = ?) OR (friend_id = ? AND inviter_id = ?)', u.id, f.id, f.id, u.id)
    || await one('SELECT 1 AS x FROM ally_members a JOIN ally_members b ON a.alliance_id = b.alliance_id WHERE a.user_id = ? AND b.user_id = ?', u.id, f.id));
  if (path === '/api/help/today' && method === 'GET') {
    const f = await userByName(url.searchParams.get('to'));
    const n = await one('SELECT COUNT(*) AS n FROM helps WHERE from_id = ? AND day = ?', u.id, today());
    const done = f ? await all('SELECT bid FROM helps WHERE from_id = ? AND to_id = ? AND day = ?', u.id, f.id, today()) : [];
    return json({ count: n.n, max: HELPS_DAY, helped: done.map(r => r.bid) });
  }
  if (path === '/api/help' && method === 'POST') {
    const f = await userByName(body.to), bid = String(body.bid || '').slice(0, 60);
    if (!f || !bid) return json({ error: 'no_player' }, 404);
    if (!await canVisit(f)) return json({ error: 'not_friends' }, 403);
    const n = await one('SELECT COUNT(*) AS n FROM helps WHERE from_id = ? AND day = ?', u.id, today());
    if (n.n >= HELPS_DAY) return json({ error: 'help_limit' }, 409);
    const r = await run('INSERT OR IGNORE INTO helps (from_id, to_id, bid, day, at) VALUES (?, ?, ?, ?, ?)', u.id, f.id, bid, today(), now);
    if (!r.meta.changes) return json({ error: 'help_done' }, 409);
    const count = n.n + 1, reward = count === HELPS_DAY;
    if (reward) for (const [k, q] of [['gem', 1], ['gold', 1000], ['supplies', 200]]) await deliver(u.id, k, q, null, 'help');   // waits until you're home
    return json({ ok: true, count, max: HELPS_DAY, reward });
  }
  if (path === '/api/help/claim' && method === 'POST') {      // helps your friends gave you, handed to your game once
    const rows = await all('SELECT h.id, h.bid, h.at, u.username AS name FROM helps h JOIN users u ON u.id = h.from_id WHERE h.to_id = ? AND h.applied = 0 ORDER BY h.id LIMIT 50', u.id), got = [];
    for (const h of rows) { const r = await run('UPDATE helps SET applied = 1 WHERE id = ? AND applied = 0', h.id); if (r.meta.changes) got.push({ bid: h.bid, name: h.name, at: h.at }); }
    await run('DELETE FROM helps WHERE day < ? AND applied = 1', new Date(Date.now() - 3 * 864e5).toISOString().slice(0, 10));
    return json({ got });
  }

  // ---- alliances
  const me = await membership(u.id);
  if (path === '/api/ally' && method === 'GET') {
    if (!me) {
      const reqs = await all('SELECT alliance_id FROM ally_requests WHERE user_id = ?', u.id);
      return json({ mine: null, requested: reqs.map(r => r.alliance_id) });
    }
    const a = await one('SELECT * FROM alliances WHERE id = ?', me.alliance_id);
    const members = await all(`SELECT u.username AS name, u.kingdom, m.role, m.given, m.joined_at AS joined, json_extract(s.data, '$.S.era') AS era, s.updated_at AS seen
      FROM ally_members m JOIN users u ON u.id = m.user_id LEFT JOIN saves s ON s.user_id = m.user_id WHERE m.alliance_id = ?`, a.id);
    const chat = (await all(`SELECT c.id, c.kind, c.text, c.at, u.username AS name FROM ally_chat c LEFT JOIN users u ON u.id = c.user_id
      WHERE c.alliance_id = ? ORDER BY c.id DESC LIMIT 60`, a.id)).reverse();
    const trades = await all(`SELECT t.id, t.give_k, t.give_n, t.want_k, t.want_n, t.at, u.username AS name FROM ally_trades t JOIN users u ON u.id = t.user_id
      WHERE t.alliance_id = ? AND t.done = 0 ORDER BY t.id DESC LIMIT 60`, a.id);
    const requests = me.role === 'member' ? [] : await all(`SELECT u.username AS name, u.kingdom, json_extract(s.data, '$.S.era') AS era FROM ally_requests r
      JOIN users u ON u.id = r.user_id LEFT JOIN saves s ON s.user_id = r.user_id WHERE r.alliance_id = ?`, a.id);
    return json({ mine: { id: a.id, name: a.name, tag: a.tag, emblem: a.emblem, color: a.color, descr: a.descr, open: !!a.open, minEra: a.min_era,
      xp: a.xp, level: allyLevel(a.xp), next: ALLY_XP[allyLevel(a.xp)] || null, prev: ALLY_XP[allyLevel(a.xp) - 1], role: me.role, me: u.username, max: ALLY_MAX,
      chest: me.chest_day === today(), donToday: me.don_day === today() ? me.don_xp : 0, donMax: DON_XP_DAY,
      members: members.map(m => ({ ...m, era: +m.era || 1, seen: m.seen || 0 })), chat, trades, requests: requests.map(r => ({ ...r, era: +r.era || 1 })) } });
  }
  if (path === '/api/ally/list' && method === 'GET') {
    const q = cleanText(url.searchParams.get('q'), 20).toLowerCase();
    const rows = await all(`SELECT a.id, a.name, a.tag, a.emblem, a.color, a.descr, a.open, a.min_era AS minEra, a.xp, (SELECT COUNT(*) FROM ally_members m WHERE m.alliance_id = a.id) AS n
      FROM alliances a WHERE a.name_lc LIKE ? ORDER BY a.xp DESC, a.id LIMIT 30`, '%' + q.replace(/[%_]/g, '') + '%');
    return json({ list: rows.map(r => ({ ...r, open: !!r.open, level: allyLevel(r.xp) })), max: ALLY_MAX });
  }
  const myEra = async () => { const s = await one(`SELECT json_extract(data, '$.S.era') AS era FROM saves WHERE user_id = ?`, u.id); return +(s && s.era) || 1; };
  if (path === '/api/ally/create' && method === 'POST') {
    if (me) return json({ error: 'in_alliance' }, 409);
    const name = cleanText(body.name, 20), tag = String(body.tag || '').toUpperCase();
    if (!ALLY_NAME_RE.test(name)) return json({ error: 'bad_name' }, 400);
    if (!/^[A-Z0-9]{2,4}$/.test(tag)) return json({ error: 'bad_tag' }, 400);
    const r = await run(`INSERT OR IGNORE INTO alliances (name, name_lc, tag, emblem, color, descr, open, min_era, xp, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, 0, ?)`,
      name, name.toLowerCase(), tag, Math.max(0, Math.min(11, body.emblem | 0)), Math.max(0, Math.min(7, body.color | 0)), cleanText(body.descr, 140),
      body.open === false ? 0 : 1, Math.max(1, Math.min(20, body.minEra | 0 || 1)), now);
    if (!r.meta.changes) return json({ error: 'name_taken' }, 409);
    const a = await one('SELECT id FROM alliances WHERE name_lc = ?', name.toLowerCase());
    await run('INSERT INTO ally_members (user_id, alliance_id, role, joined_at) VALUES (?, ?, ?, ?)', u.id, a.id, 'leader', now);
    await run('DELETE FROM ally_requests WHERE user_id = ?', u.id);
    await say(a.id, 'create', JSON.stringify({ u: u.username }));
    return json({ ok: true, id: a.id });
  }
  if (path === '/api/ally/join' && method === 'POST') {
    if (me) return json({ error: 'in_alliance' }, 409);
    const a = await one('SELECT * FROM alliances WHERE id = ?', body.id | 0);
    if (!a) return json({ error: 'no_alliance' }, 404);
    const n = await one('SELECT COUNT(*) AS n FROM ally_members WHERE alliance_id = ?', a.id);
    if (n.n >= ALLY_MAX) return json({ error: 'ally_full' }, 409);
    if (await myEra() < a.min_era) return json({ error: 'ally_era', era: a.min_era }, 409);
    if (!a.open) { await run('INSERT OR IGNORE INTO ally_requests (user_id, alliance_id, at) VALUES (?, ?, ?)', u.id, a.id, now); return json({ ok: true, requested: true }); }
    const r = await run('INSERT OR IGNORE INTO ally_members (user_id, alliance_id, role, joined_at) VALUES (?, ?, ?, ?)', u.id, a.id, 'member', now);
    if (!r.meta.changes) return json({ error: 'in_alliance' }, 409);
    await run('DELETE FROM ally_requests WHERE user_id = ?', u.id);
    await say(a.id, 'join', JSON.stringify({ u: u.username }));
    return json({ ok: true });
  }
  // goods waiting for you (paid trades, offers that came back); handed out once
  if (path === '/api/ally/claim' && method === 'POST') {
    const rows = await all('SELECT * FROM ally_deliv WHERE user_id = ? ORDER BY id LIMIT 50', u.id), got = [];
    for (const d of rows) { const r = await run('DELETE FROM ally_deliv WHERE id = ?', d.id); if (r.meta.changes) got.push({ k: d.k, n: d.n, from: d.from_name, why: d.why }); }
    return json({ got });
  }
  if (!me) return json({ error: 'no_alliance' }, 409);
  const aid = me.alliance_id, boss = me.role === 'leader', elder = boss || me.role === 'elder';
  if (path === '/api/ally/leave' && method === 'POST') {
    await dropTrades(u.id, aid);
    await run('DELETE FROM ally_members WHERE user_id = ?', u.id);
    const left = await all("SELECT user_id, role FROM ally_members WHERE alliance_id = ? ORDER BY CASE role WHEN 'elder' THEN 0 ELSE 1 END, joined_at", aid);
    if (!left.length) {    // the last one out closes the alliance
      for (const t of ['ally_chat', 'ally_requests']) await run(`DELETE FROM ${t} WHERE alliance_id = ?`, aid);
      await run('DELETE FROM ally_trades WHERE alliance_id = ?', aid); await run('DELETE FROM alliances WHERE id = ?', aid);
      return json({ ok: true, closed: true });
    }
    if (boss) { await run("UPDATE ally_members SET role = 'leader' WHERE user_id = ?", left[0].user_id); const nl = await one('SELECT username FROM users WHERE id = ?', left[0].user_id); await say(aid, 'leader', JSON.stringify({ u: nl.username })); }
    await say(aid, 'leave', JSON.stringify({ u: u.username }));
    return json({ ok: true });
  }
  if (path === '/api/ally/chat' && method === 'POST') {
    const text = cleanText(body.text, 200);
    if (!text) return json({ error: 'empty' }, 400);
    const last = await one("SELECT at FROM ally_chat WHERE alliance_id = ? AND user_id = ? AND kind = 'msg' ORDER BY id DESC LIMIT 1", aid, u.id);
    if (last && now - last.at < 1500) return json({ error: 'slow_down' }, 429);
    await say(aid, 'msg', text, u.id);
    await run('DELETE FROM ally_chat WHERE alliance_id = ? AND id < (SELECT MIN(id) FROM (SELECT id FROM ally_chat WHERE alliance_id = ? ORDER BY id DESC LIMIT 200))', aid, aid);
    return json({ ok: true });
  }
  if (path === '/api/ally/donate' && method === 'POST') {
    let coins = Math.floor(+body.coins || 0);
    if (!(coins >= 100 && coins <= 1e9)) return json({ error: 'bad_amount' }, 400);
    const used = me.don_day === today() ? me.don_xp : 0, room = DON_XP_DAY - used;
    if (room <= 0) return json({ error: 'don_limit' }, 409);
    const xp = Math.min(room, Math.floor(coins / DON_COINS_PER_XP)); coins = xp * DON_COINS_PER_XP;
    if (xp < 1) return json({ error: 'bad_amount' }, 400);
    await run('UPDATE ally_members SET given = given + ?, don_day = ?, don_xp = ? WHERE user_id = ?', coins, today(), used + xp, u.id);
    if (coins >= 1000) await say(aid, 'donate', JSON.stringify({ u: u.username, n: coins }));
    await addXp(aid, xp);
    return json({ ok: true, coins, xp });
  }
  if (path === '/api/ally/chest' && method === 'POST') {
    const r = await run('UPDATE ally_members SET chest_day = ? WHERE user_id = ? AND chest_day != ?', today(), u.id, today());
    if (!r.meta.changes) return json({ error: 'chest_done' }, 409);
    await addXp(aid, 5);
    return json({ ok: true, level: allyLevel(me.xp) });
  }
  if (path === '/api/ally/trade' && method === 'POST') {
    const gk = String(body.give_k || ''), wk = String(body.want_k || ''), gn = body.give_n | 0, wn = body.want_n | 0;
    if (!GOOD_RE.test(gk) || !GOOD_RE.test(wk) || gk === wk || gn < 1 || wn < 1 || gn > 999 || wn > 999) return json({ error: 'bad_trade' }, 400);
    const n = await one('SELECT COUNT(*) AS n FROM ally_trades WHERE user_id = ? AND done = 0', u.id);
    if (n.n >= TRADES_PER_PLAYER) return json({ error: 'trades_full' }, 409);
    await run('INSERT INTO ally_trades (alliance_id, user_id, give_k, give_n, want_k, want_n, at) VALUES (?, ?, ?, ?, ?, ?, ?)', aid, u.id, gk, gn, wk, wn, now);
    return json({ ok: true });
  }
  if (path === '/api/ally/take' && method === 'POST') {
    const t = await one('SELECT * FROM ally_trades WHERE id = ? AND alliance_id = ? AND done = 0', body.id | 0, aid);
    if (!t) return json({ error: 'trade_gone' }, 409);
    if (t.user_id === u.id) return json({ error: 'own_trade' }, 409);
    const r = await run('UPDATE ally_trades SET done = 1, taken_by = ? WHERE id = ? AND done = 0', u.id, t.id);
    if (!r.meta.changes) return json({ error: 'trade_gone' }, 409);
    await deliver(t.user_id, t.want_k, t.want_n, u.username, 'trade');
    const by = await one('SELECT username FROM users WHERE id = ?', t.user_id);
    await say(aid, 'traded', JSON.stringify({ u: u.username, v: by && by.username, gk: t.give_k, gn: t.give_n, wk: t.want_k, wn: t.want_n }));
    await addXp(aid, 10);
    return json({ ok: true, give_k: t.give_k, give_n: t.give_n, want_k: t.want_k, want_n: t.want_n });
  }
  if (path === '/api/ally/cancel' && method === 'POST') {
    const t = await one('SELECT * FROM ally_trades WHERE id = ? AND user_id = ? AND done = 0', body.id | 0, u.id);
    if (!t) return json({ error: 'trade_gone' }, 409);
    const r = await run('UPDATE ally_trades SET done = 2 WHERE id = ? AND done = 0', t.id);
    if (!r.meta.changes) return json({ error: 'trade_gone' }, 409);
    return json({ ok: true, give_k: t.give_k, give_n: t.give_n });
  }
  // ---- leader & elders
  const target = body.name ? await userByName(body.name) : null;
  const tm = target ? await one('SELECT * FROM ally_members WHERE user_id = ? AND alliance_id = ?', target.id, aid) : null;
  if (path === '/api/ally/answer' && method === 'POST') {
    if (!elder) return json({ error: 'not_allowed' }, 403);
    if (!target) return json({ error: 'no_player' }, 404);
    const rq = await one('SELECT 1 AS x FROM ally_requests WHERE user_id = ? AND alliance_id = ?', target.id, aid);
    await run('DELETE FROM ally_requests WHERE user_id = ? AND alliance_id = ?', target.id, aid);
    if (!rq || !body.yes) return json({ ok: true });
    const n = await one('SELECT COUNT(*) AS n FROM ally_members WHERE alliance_id = ?', aid);
    if (n.n >= ALLY_MAX) return json({ error: 'ally_full' }, 409);
    const r = await run('INSERT OR IGNORE INTO ally_members (user_id, alliance_id, role, joined_at) VALUES (?, ?, ?, ?)', target.id, aid, 'member', now);
    if (!r.meta.changes) return json({ error: 'in_alliance' }, 409);
    await run('DELETE FROM ally_requests WHERE user_id = ?', target.id);
    await say(aid, 'join', JSON.stringify({ u: target.username }));
    return json({ ok: true });
  }
  if (path === '/api/ally/kick' && method === 'POST') {
    if (!tm || target.id === u.id) return json({ error: 'no_player' }, 404);
    if (!(boss || (elder && tm.role === 'member'))) return json({ error: 'not_allowed' }, 403);
    await dropTrades(target.id, aid);
    await run('DELETE FROM ally_members WHERE user_id = ?', target.id);
    await say(aid, 'kick', JSON.stringify({ u: target.username }));
    return json({ ok: true });
  }
  if (path === '/api/ally/role' && method === 'POST') {
    if (!boss) return json({ error: 'not_allowed' }, 403);
    if (!tm || target.id === u.id) return json({ error: 'no_player' }, 404);
    const role = body.role;
    if (role === 'leader') {
      await run("UPDATE ally_members SET role = 'elder' WHERE user_id = ?", u.id);
      await run("UPDATE ally_members SET role = 'leader' WHERE user_id = ?", target.id);
      await say(aid, 'leader', JSON.stringify({ u: target.username }));
    } else if (role === 'elder' || role === 'member') {
      await run('UPDATE ally_members SET role = ? WHERE user_id = ?', role, target.id);
      if (role === 'elder') await say(aid, 'elder', JSON.stringify({ u: target.username }));
    } else return json({ error: 'bad_request' }, 400);
    return json({ ok: true });
  }
  if (path === '/api/ally/edit' && method === 'POST') {
    if (!boss) return json({ error: 'not_allowed' }, 403);
    await run('UPDATE alliances SET descr = ?, open = ?, min_era = ?, emblem = ?, color = ? WHERE id = ?', cleanText(body.descr, 140), body.open === false ? 0 : 1,
      Math.max(1, Math.min(20, body.minEra | 0 || 1)), Math.max(0, Math.min(11, body.emblem | 0)), Math.max(0, Math.min(7, body.color | 0)), aid);
    return json({ ok: true });
  }
  return json({ error: 'not_found' }, 404);
}

// ------------------------------------------------------------------ API router
async function api(req, env, url) {
  if (!env.DB) return json({ error: 'no_database' }, 503);
  await ensureSchema(env.DB);
  const path = url.pathname, method = req.method;
  // Stripe calls this itself (no browser, signed with STRIPE_WEBHOOK_SECRET), so it skips the checks below.
  if (path === '/api/pay/webhook' && method === 'POST') return stripeWebhook(req, env);

  // JSON POSTs must come from our own site (blocks cross-site form attacks).
  if (method === 'POST') {
    const origin = req.headers.get('origin');
    if (origin && origin !== url.origin) return json({ error: 'bad_origin' }, 403);
    if (!(req.headers.get('content-type') || '').includes('application/json')) return json({ error: 'bad_request' }, 400);
  }
  const body = method === 'POST' ? await req.json().catch(() => ({})) : {};

  if (path === '/api/config')
    return json({ google: !!(env.GOOGLE_CLIENT_ID && env.GOOGLE_CLIENT_SECRET), facebook: !!(env.FACEBOOK_APP_ID && env.FACEBOOK_APP_SECRET), email: true,
      reset: !!(env.RESEND_API_KEY && env.MAIL_FROM), pay: !!(env.STRIPE_SECRET_KEY && env.STRIPE_WEBHOOK_SECRET) });

  // Forgot password: always answers "ok" so nobody can test which emails have accounts.
  if (path === '/api/auth/forgot' && method === 'POST') {
    if (!env.RESEND_API_KEY || !env.MAIL_FROM) return json({ error: 'reset_not_set_up' }, 503);
    const email = String(body.email || '').trim().toLowerCase(), ip = req.headers.get('cf-connecting-ip') || 'ip';
    if (!EMAIL_RE.test(email)) return json({ error: 'bad_email' }, 400);
    if (await tooManyAttempts(env, 'f:' + email) || await tooManyAttempts(env, 'i:' + ip)) return json({ error: 'too_many' }, 429);
    await noteFailure(env, 'f:' + email); await noteFailure(env, 'i:' + ip);
    const u = await env.DB.prepare('SELECT id FROM users WHERE email = ?').bind(email).first();
    if (u) {
      const token = randomToken();
      await env.DB.prepare('DELETE FROM resets WHERE user_id = ?').bind(u.id).run();
      await env.DB.prepare('INSERT INTO resets (token_hash, user_id, expires) VALUES (?, ?, ?)').bind(await sha256(token), u.id, Date.now() + 3600000).run();
      await sendResetMail(env, email, `${url.origin}/?reset=${token}`, String(body.lang || 'en'));
    }
    return json({ ok: true });
  }

  if (path === '/api/auth/reset' && method === 'POST') {
    const token = String(body.token || ''), pw = String(body.password || '');
    if (pw.length < 8 || pw.length > 200) return json({ error: 'weak_password' }, 400);
    const row = await env.DB.prepare('SELECT user_id FROM resets WHERE token_hash = ? AND expires > ?').bind(await sha256(token), Date.now()).first();
    if (!row) return json({ error: 'reset_expired' }, 400);
    const { hash, salt } = await hashPassword(pw);
    await env.DB.batch([
      env.DB.prepare('UPDATE users SET pw_hash = ?, pw_salt = ? WHERE id = ?').bind(hash, salt, row.user_id),
      env.DB.prepare('DELETE FROM resets WHERE user_id = ?').bind(row.user_id),
      env.DB.prepare('DELETE FROM sessions WHERE user_id = ?').bind(row.user_id),   // sign out everywhere else
    ]);
    const u = await env.DB.prepare('SELECT * FROM users WHERE id = ?').bind(row.user_id).first();
    return json({ user: publicUser(u) }, 200, { 'set-cookie': await createSession(env, u.id, !!body.remember) });
  }

  // Start a Stripe Checkout for a Stargem pack (signed-in players only).
  if (path === '/api/pay/checkout' && method === 'POST') {
    if (!env.STRIPE_SECRET_KEY) return json({ error: 'pay_not_set_up' }, 503);
    const u = await currentUser(req, env);
    if (!u) return json({ error: 'not_signed_in' }, 401);
    const key = String(body.pack || ''), pack = PACKS[key];
    if (!pack) return json({ error: 'bad_pack' }, 400);
    if (body.consent !== true) return json({ error: 'need_consent' }, 400);   // the player ticked: deliver now, right of withdrawal ends
    const f = new URLSearchParams({
      mode: 'payment', success_url: `${url.origin}/?paid=1`, cancel_url: `${url.origin}/?paid=0`,
      'line_items[0][quantity]': '1', 'line_items[0][price_data][currency]': 'eur', 'line_items[0][price_data][unit_amount]': String(pack[1]),
      'line_items[0][price_data][product_data][name]': `${pack[0]} Stargems`, 'metadata[user_id]': String(u.id), 'metadata[pack]': key, 'metadata[withdrawal_waiver]': new Date().toISOString(),
      client_reference_id: String(u.id), locale: ['de', 'es'].includes(body.lang) ? body.lang : 'en',
    });
    if (u.email) f.set('customer_email', u.email);
    const r = await fetch('https://api.stripe.com/v1/checkout/sessions', { method: 'POST', headers: { authorization: `Bearer ${env.STRIPE_SECRET_KEY}`, 'content-type': 'application/x-www-form-urlencoded' }, body: f });
    const cs = await r.json();
    if (!r.ok || !cs.url) return json({ error: 'pay_failed' }, 502);
    return json({ url: cs.url });
  }

  // The game asks for paid Stargems that it hasn't added yet; each purchase is handed out exactly once.
  if (path === '/api/pay/claim' && method === 'POST') {
    const u = await currentUser(req, env);
    if (!u) return json({ error: 'not_signed_in' }, 401);
    const rows = (await env.DB.prepare('SELECT session_id, gems FROM purchases WHERE user_id = ? AND credited = 0').bind(u.id).all()).results || [];
    let gems = 0;
    for (const p of rows) {
      const r = await env.DB.prepare('UPDATE purchases SET credited = 1 WHERE session_id = ? AND credited = 0').bind(p.session_id).run();
      if (r.meta.changes) gems += p.gems;
    }
    return json({ gems });
  }

  // ---- invites: a friend who joins with your link and finishes the tutorial earns you both the invite rewards
  if (path.startsWith('/api/invite')) {
    const u = await currentUser(req, env);
    if (!u) return json({ error: 'not_signed_in' }, 401);
    const INVITE_MAX = 10, JOIN_WINDOW = 14 * 86400000;
    const myCode = async () => {
      const row = await env.DB.prepare('SELECT code FROM invite_codes WHERE user_id = ?').bind(u.id).first();
      if (row) return row.code;
      const AB = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789';
      for (let k = 0; k < 8; k++) {
        const bytes = crypto.getRandomValues(new Uint8Array(6)), code = [...bytes].map(b => AB[b % AB.length]).join('');
        const r = await env.DB.prepare('INSERT OR IGNORE INTO invite_codes (user_id, code) VALUES (?, ?)').bind(u.id, code).run();
        if (r.meta.changes) return code;
      }
      return null;
    };
    // a referral qualifies once the friend's saved game shows the tutorial is finished
    const qualify = async rows => {
      for (const r of rows) {
        if (r.qualified_at) continue;
        const sv = await env.DB.prepare('SELECT data FROM saves WHERE user_id = ?').bind(r.friend_id).first();
        let done = false; try { const d = JSON.parse(sv ? sv.data : 'null'), s = d && (d.S || d); done = !!s && (s.tutDone === 1 || (+s.tut || 0) >= 7); } catch (e) {}
        if (done) { await env.DB.prepare('UPDATE referrals SET qualified_at = ? WHERE friend_id = ? AND qualified_at IS NULL').bind(Date.now(), r.friend_id).run(); r.qualified_at = Date.now(); }
      }
    };
    if (path === '/api/invite' && method === 'GET') {
      const code = await myCode();
      const rows = (await env.DB.prepare(`SELECT r.friend_id, r.created_at, r.qualified_at, r.inviter_got, u.username, u.kingdom FROM referrals r
        LEFT JOIN users u ON u.id = r.friend_id WHERE r.inviter_id = ? ORDER BY r.created_at DESC LIMIT 50`).bind(u.id).all()).results || [];
      await qualify(rows);
      const mine = await env.DB.prepare(`SELECT r.*, u.username, u.kingdom FROM referrals r LEFT JOIN users u ON u.id = r.inviter_id WHERE r.friend_id = ?`).bind(u.id).first();
      return json({ code, max: INVITE_MAX,
        canEnter: !mine && Date.now() - u.created_at < JOIN_WINDOW,
        invitedBy: mine ? { name: mine.username, kingdom: mine.kingdom, qualified: !!mine.qualified_at } : null,
        friends: rows.map(r => ({ name: r.username, kingdom: r.kingdom, joined: r.created_at, done: !!r.qualified_at, rewarded: !!r.inviter_got })) });
    }
    if (path === '/api/invite/accept' && method === 'POST') {
      const code = String(body.code || '').trim().toUpperCase();
      if (!/^[A-Z0-9]{6}$/.test(code)) return json({ error: 'bad_code' }, 400);
      if (Date.now() - u.created_at > JOIN_WINDOW) return json({ error: 'too_old' }, 409);
      const owner = await env.DB.prepare('SELECT user_id FROM invite_codes WHERE code = ?').bind(code).first();
      if (!owner) return json({ error: 'bad_code' }, 404);
      if (owner.user_id === u.id) return json({ error: 'own_code' }, 409);
      // no swapping codes back and forth: someone you invited can't invite you
      const loop = await env.DB.prepare('SELECT 1 FROM referrals WHERE friend_id = ? AND inviter_id = ?').bind(owner.user_id, u.id).first();
      if (loop) return json({ error: 'own_code' }, 409);
      const r = await env.DB.prepare('INSERT OR IGNORE INTO referrals (friend_id, inviter_id, created_at) VALUES (?, ?, ?)').bind(u.id, owner.user_id, Date.now()).run();
      if (!r.meta.changes) return json({ error: 'already' }, 409);
      const inv = await env.DB.prepare('SELECT username, kingdom FROM users WHERE id = ?').bind(owner.user_id).first();
      return json({ ok: true, inviter: { name: inv && inv.username, kingdom: inv && inv.kingdom } });
    }
    // rewards are handed out exactly once per side; the inviter is rewarded for at most INVITE_MAX friends
    if (path === '/api/invite/claim' && method === 'POST') {
      const asInv = (await env.DB.prepare('SELECT friend_id, qualified_at, inviter_got FROM referrals WHERE inviter_id = ?').bind(u.id).all()).results || [];
      const asFr = (await env.DB.prepare('SELECT friend_id, qualified_at, friend_got FROM referrals WHERE friend_id = ?').bind(u.id).all()).results || [];
      await qualify([...asInv, ...asFr]);
      let done = asInv.filter(r => r.inviter_got).length, inviter = 0, friend = 0;
      for (const r of asInv) {
        if (!r.qualified_at || r.inviter_got || done >= INVITE_MAX) continue;
        const x = await env.DB.prepare('UPDATE referrals SET inviter_got = 1 WHERE friend_id = ? AND inviter_got = 0').bind(r.friend_id).run();
        if (x.meta.changes) { inviter++; done++; }
      }
      for (const r of asFr) {
        if (!r.qualified_at || r.friend_got) continue;
        const x = await env.DB.prepare('UPDATE referrals SET friend_got = 1 WHERE friend_id = ? AND friend_got = 0').bind(r.friend_id).run();
        if (x.meta.changes) friend++;
      }
      return json({ inviter, friend, total: done });
    }
    return json({ error: 'not_found' }, 404);
  }


  // ---- friends, visits and alliances
  if (path.startsWith('/api/friends') || path.startsWith('/api/visit') || path.startsWith('/api/ally') || path.startsWith('/api/stall') || path.startsWith('/api/help')) {
    const u = await currentUser(req, env);
    if (!u) return json({ error: 'not_signed_in' }, 401);
    return social(env, u, path, method, body, url);
  }
  if (path === '/api/me') {
    const u = await currentUser(req, env);
    return u ? json({ user: publicUser(u) }) : json({ user: null }, 401);
  }

  if (path === '/api/auth/register' && method === 'POST') {
    const email = String(body.email || '').trim().toLowerCase(), pw = String(body.password || '');
    if (!EMAIL_RE.test(email)) return json({ error: 'bad_email' }, 400);
    if (pw.length < 8 || pw.length > 200) return json({ error: 'weak_password' }, 400);
    const exists = await env.DB.prepare('SELECT id FROM users WHERE email = ?').bind(email).first();
    if (exists) return json({ error: 'email_taken' }, 409);
    const { hash, salt } = await hashPassword(pw);
    const r = await env.DB.prepare('INSERT INTO users (email, pw_hash, pw_salt, created_at) VALUES (?, ?, ?, ?)').bind(email, hash, salt, Date.now()).run();
    const c = await createSession(env, r.meta.last_row_id, !!body.remember);
    const u = await env.DB.prepare('SELECT * FROM users WHERE id = ?').bind(r.meta.last_row_id).first();
    return json({ user: publicUser(u) }, 200, { 'set-cookie': c });
  }

  if (path === '/api/auth/login' && method === 'POST') {
    const email = String(body.email || '').trim().toLowerCase(), pw = String(body.password || '');
    const ip = req.headers.get('cf-connecting-ip') || 'ip';
    if (await tooManyAttempts(env, 'e:' + email) || await tooManyAttempts(env, 'i:' + ip)) return json({ error: 'too_many' }, 429);
    const u = await env.DB.prepare('SELECT * FROM users WHERE email = ?').bind(email).first();
    const ok = u && u.pw_hash && safeEqual((await hashPassword(pw, u.pw_salt)).hash, u.pw_hash);
    if (!ok) { await noteFailure(env, 'e:' + email); await noteFailure(env, 'i:' + ip); return json({ error: 'wrong_login' }, 401); }
    await env.DB.prepare('DELETE FROM login_attempts WHERE key = ?').bind('e:' + email).run();
    return json({ user: publicUser(u) }, 200, { 'set-cookie': await createSession(env, u.id, !!body.remember) });
  }

  if (path === '/api/auth/logout' && method === 'POST') {
    const t = cookies(req).sv_session;
    if (t) await env.DB.prepare('DELETE FROM sessions WHERE token_hash = ?').bind(await sha256(t)).run();
    return json({ ok: true }, 200, { 'set-cookie': cookie('sv_session', '', { maxAge: 0 }) });
  }

  if (path === '/api/profile' && method === 'POST') {
    const u = await currentUser(req, env);
    if (!u) return json({ error: 'not_signed_in' }, 401);
    const username = String(body.username || '').trim(), kingdom = String(body.kingdom || '').trim().replace(/\s+/g, ' ');
    if (!USERNAME_RE.test(username)) return json({ error: 'bad_username' }, 400);
    if (!KINGDOM_RE.test(kingdom)) return json({ error: 'bad_kingdom' }, 400);
    const taken = await env.DB.prepare('SELECT id FROM users WHERE username_lc = ? AND id != ?').bind(username.toLowerCase(), u.id).first();
    if (taken) return json({ error: 'username_taken' }, 409);
    await env.DB.prepare('UPDATE users SET username = ?, username_lc = ?, kingdom = ? WHERE id = ?').bind(username, username.toLowerCase(), kingdom, u.id).run();
    return json({ user: publicUser({ ...u, username, kingdom }) });
  }

  // Island save: the whole game state as one JSON document per player (last write wins).
  if (path === '/api/save') {
    const u = await currentUser(req, env);
    if (!u) return json({ error: 'not_signed_in' }, 401);
    if (method === 'GET') {
      const row = await env.DB.prepare('SELECT data, updated_at FROM saves WHERE user_id = ?').bind(u.id).first();
      return json({ save: row ? JSON.parse(row.data) : null, updated_at: row ? row.updated_at : null });
    }
    if (method === 'POST') {
      const save = body.save;
      if (!save || typeof save !== 'object' || Array.isArray(save)) return json({ error: 'bad_save' }, 400);
      const data = JSON.stringify(save);
      if (data.length > 300000) return json({ error: 'save_too_big' }, 413);
      const now = Date.now();
      await env.DB.prepare(`INSERT INTO saves (user_id, data, updated_at) VALUES (?, ?, ?)
        ON CONFLICT(user_id) DO UPDATE SET data = excluded.data, updated_at = excluded.updated_at`).bind(u.id, data, now).run();
      return json({ ok: true, updated_at: now });
    }
  }

  if (path === '/api/username-free') {
    const n = String(url.searchParams.get('u') || '');
    if (!USERNAME_RE.test(n)) return json({ free: false, reason: 'bad_username' });
    const u = await currentUser(req, env);
    const row = await env.DB.prepare('SELECT id FROM users WHERE username_lc = ?').bind(n.toLowerCase()).first();
    return json({ free: !row || (u && row.id === u.id) });
  }

  const m = path.match(/^\/api\/auth\/(google|facebook)(\/callback)?$/);
  if (m && method === 'GET') {
    const p = m[1];
    const configured = p === 'google' ? env.GOOGLE_CLIENT_ID && env.GOOGLE_CLIENT_SECRET : env.FACEBOOK_APP_ID && env.FACEBOOK_APP_SECRET;
    if (!configured) return Response.redirect(`${url.origin}/?login_error=${p}_not_set_up`, 302);
    return m[2] ? finishOAuth(req, url, p, env) : startOAuth(url, p, env, url.searchParams.get('remember') === '1');
  }

  return json({ error: 'not_found' }, 404);
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (url.pathname.startsWith('/api/')) {
      try {
        return await api(req, env, url);
      } catch (e) {
        console.error(e);
        return json({ error: 'server_error' }, 500);
      }
    }
    return env.ASSETS.fetch(req);
  },
};
