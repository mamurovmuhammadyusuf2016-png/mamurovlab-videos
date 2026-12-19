import crypto from 'node:crypto';
import { get, list } from '@vercel/blob';

export const TZ_OFFSET_H = 5; // Tashkent, UTC+5

export function dayOf(ts) {
  return new Date(ts + TZ_OFFSET_H * 3600e3).toISOString().slice(0, 10);
}

export function send(res, status, data) {
  res.statusCode = status;
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 'no-store');
  res.end(JSON.stringify(data));
}

export async function readBody(req) {
  if (req.body !== undefined) {
    if (typeof req.body === 'string') { try { return JSON.parse(req.body); } catch { return {}; } }
    if (Buffer.isBuffer(req.body)) { try { return JSON.parse(req.body.toString('utf8')); } catch { return {}; } }
    return req.body || {};
  }
  const chunks = [];
  let size = 0;
  for await (const c of req) { size += c.length; if (size > 64 * 1024) break; chunks.push(c); }
  try { return JSON.parse(Buffer.concat(chunks).toString('utf8') || '{}'); } catch { return {}; }
}

export function clientIp(req) {
  return String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'x';
}

const BOT_RE = /bot|crawl|spider|slurp|preview|facebookexternalhit|whatsapp|telegrambot|headless|lighthouse|curl|wget|python|axios|node-fetch/i;
export function isBot(ua) { return !ua || BOT_RE.test(ua); }

export function deviceOf(ua = '') {
  if (/ipad|tablet/i.test(ua)) return 'tablet';
  if (/mobi|iphone|android/i.test(ua)) return 'mobile';
  return 'desktop';
}

export function sourceOf({ ref = '', utm = '', ua = '', host = '' }) {
  const u = String(utm).toLowerCase().replace(/[^a-z0-9]/g, '');
  if (u) {
    if (u.startsWith('ig') || u.includes('insta')) return 'instagram';
    if (u.startsWith('tg') || u.includes('telegram')) return 'telegram';
    return u.slice(0, 16);
  }
  let h = '';
  try { h = new URL(ref).hostname.replace(/^www\./, ''); } catch { /* none */ }
  if (h && host && h === host) h = '';
  if (h.includes('instagram')) return 'instagram';
  if (h === 't.me' || h.includes('telegram')) return 'telegram';
  if (h.includes('google')) return 'google';
  if (h.includes('yandex')) return 'yandex';
  if (h.includes('facebook') || h === 'fb.com') return 'facebook';
  if (h.includes('tiktok')) return 'tiktok';
  if (h.includes('youtube')) return 'youtube';
  if (!h) {
    if (/instagram/i.test(ua)) return 'instagram';
    if (/telegram/i.test(ua)) return 'telegram';
    return 'direct';
  }
  return h.replace(/[^a-z0-9-]/g, '-').slice(0, 24);
}

export function slug(s, n = 24) {
  return String(s || '').toLowerCase().replace(/[^a-z0-9]/g, '').slice(0, n) || 'x';
}

export async function readJson(pathname) {
  const r = await get(pathname, { access: 'private', useCache: false });
  if (!r || r.statusCode !== 200) return null;
  return JSON.parse(await new Response(r.stream).text());
}

export async function listAll(prefix) {
  const out = [];
  let cursor;
  do {
    const page = await list({ prefix, cursor, limit: 1000 });
    out.push(...page.blobs);
    cursor = page.hasMore ? page.cursor : undefined;
  } while (cursor);
  return out;
}

/* ---------- admin session (HMAC-signed cookie) ---------- */
const COOKIE = 'ml_admin';

function sign(value) {
  return crypto.createHmac('sha256', process.env.SESSION_SECRET || 'dev').update(value).digest('base64url');
}

export function makeSessionCookie() {
  const exp = String(Date.now() + 30 * 864e5);
  return `${COOKIE}=${exp}.${sign(exp)}; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age=${30 * 86400}`;
}

export function clearSessionCookie() {
  return `${COOKIE}=; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age=0`;
}

export function isAdmin(req) {
  const m = String(req.headers.cookie || '').match(new RegExp(`(?:^|; )${COOKIE}=([^;]+)`));
  if (!m) return false;
  const [exp, sig] = m[1].split('.');
  if (!exp || !sig || Number(exp) < Date.now()) return false;
  const good = sign(exp);
  return good.length === sig.length && crypto.timingSafeEqual(Buffer.from(good), Buffer.from(sig));
}

export function checkPassword(pw) {
  const real = process.env.ADMIN_PASSWORD || '';
  if (!real) return false;
  const a = crypto.createHash('sha256').update(String(pw || '')).digest();
  const b = crypto.createHash('sha256').update(real).digest();
  return crypto.timingSafeEqual(a, b);
}

/* ---------- tiny in-memory rate limit (per warm instance) ---------- */
const hits = new Map();
export function rateLimited(key, max, windowMs) {
  const now = Date.now();
  const arr = (hits.get(key) || []).filter((t) => now - t < windowMs);
  arr.push(now);
  hits.set(key, arr);
  if (hits.size > 5000) hits.clear();
  return arr.length > max;
}
