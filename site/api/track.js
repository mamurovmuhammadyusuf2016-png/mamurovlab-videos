import { put } from '@vercel/blob';
import { send, readBody, isBot, deviceOf, sourceOf, slug, dayOf, clientIp, rateLimited } from '../lib/common.js';

const TYPES = new Set(['pv', 'play', 'tg']);

export default async function handler(req, res) {
  if (req.method !== 'POST') return send(res, 405, { ok: false });
  const ua = String(req.headers['user-agent'] || '');
  if (isBot(ua)) return send(res, 200, { ok: true, skipped: 'bot' });
  if (rateLimited('t:' + clientIp(req), 40, 600e3)) return send(res, 200, { ok: true, skipped: 'rate' });

  const b = await readBody(req);
  const t = TYPES.has(b.t) ? b.t : null;
  if (!t) return send(res, 400, { ok: false });

  const now = Date.now();
  const host = String(req.headers.host || '').replace(/^www\./, '');
  const src = sourceOf({ ref: b.r, utm: b.u, ua, host });
  const parts = [
    `${now}-${Math.random().toString(36).slice(2, 7)}`,
    t,
    slug(b.v, 16),
    src,
    deviceOf(ua),
    slug(req.headers['x-vercel-ip-country'] || 'xx', 2),
    // play: video id; pv/tg: page language
    t === 'play' ? slug(b.w, 8) : (b.l === 'ru' ? 'ru' : 'uz'),
  ];
  await put(`e/${dayOf(now)}/${parts.join('.')}.txt`, '1', {
    access: 'private', addRandomSuffix: false, contentType: 'text/plain',
  });
  return send(res, 200, { ok: true });
}
