// Starvane server (Cloudflare Worker).
// Serves the game files and the /api/* routes for accounts:
//   sign-in with Google, Facebook, or email + password; sessions; username + kingdom name.
//
// Needs (see docs/SETUP_ACCOUNTS.md):
//   D1 database bound as DB
//   Secrets (optional per provider): GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, FACEBOOK_APP_ID, FACEBOOK_APP_SECRET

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
  ]);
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

// ------------------------------------------------------------------ API router
async function api(req, env, url) {
  if (!env.DB) return json({ error: 'no_database' }, 503);
  await ensureSchema(env.DB);
  const path = url.pathname, method = req.method;

  // JSON POSTs must come from our own site (blocks cross-site form attacks).
  if (method === 'POST') {
    const origin = req.headers.get('origin');
    if (origin && origin !== url.origin) return json({ error: 'bad_origin' }, 403);
    if (!(req.headers.get('content-type') || '').includes('application/json')) return json({ error: 'bad_request' }, 400);
  }
  const body = method === 'POST' ? await req.json().catch(() => ({})) : {};

  if (path === '/api/config')
    return json({ google: !!(env.GOOGLE_CLIENT_ID && env.GOOGLE_CLIENT_SECRET), facebook: !!(env.FACEBOOK_APP_ID && env.FACEBOOK_APP_SECRET), email: true });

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
