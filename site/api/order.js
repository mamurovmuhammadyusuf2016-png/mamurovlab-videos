import { put } from '@vercel/blob';
import { send, readBody, clientIp, rateLimited, isBot, deviceOf, sourceOf } from '../lib/common.js';

const TYPES = ['Reklama', 'Biznes / do\'kon', 'Blog', 'Tushuntiruvchi', 'Hikoya / multfilm', 'Boshqa'];
const PLATFORMS = ['Instagram Reels', 'TikTok', 'YouTube Shorts', 'Telegram'];
// duration tier or monthly package -> price (so'm)
const PRICES = {
  '30 s gacha': 50000, '45 s gacha': 70000, '60 s gacha': 100000, '60 s dan uzun': 150000,
  'Paket 8 Reels': 380000, 'Paket 20 Reels': 850000, 'Paket 30 Reels': 1200000,
};

const clean = (v, max) => String(v ?? '').replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g, '').trim().slice(0, max);

async function notifyTelegram(o) {
  const token = process.env.TELEGRAM_BOT_TOKEN, chat = process.env.TELEGRAM_CHAT_ID;
  if (!token || !chat) return;
  const text = [
    '🎬 Новая заявка на видео',
    `Имя: ${o.name}`, `Контакт: ${o.contact}`,
    `${o.duration.startsWith('Paket') ? 'Пакет' : 'Длина'}: ${o.duration || '—'}${o.price ? ` · ${o.price.toLocaleString('ru-RU')} сум${o.duration.startsWith('Paket') ? '/мес' : ''}` : ''}`,
    o.lang === 'ru' ? 'Язык: русский (с /ru)' : '',
    o.type ? `Тип: ${o.type}` : '',
    o.platforms.length ? `Платформы: ${o.platforms.join(', ')}` : '',
    o.budget ? `Бюджет: ${o.budget}` : '', o.deadline ? `Срок: ${o.deadline}` : '',
    '', o.details,
  ].filter((x) => x !== '').join('\n');
  try {
    await fetch(`https://api.telegram.org/bot${token}/sendMessage`, {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ chat_id: chat, text: text.slice(0, 4000) }),
    });
  } catch { /* notification is best-effort */ }
}

export default async function handler(req, res) {
  if (req.method !== 'POST') return send(res, 405, { ok: false });
  const b = await readBody(req);
  const ua = String(req.headers['user-agent'] || '');

  // spam traps: hidden field filled, or form sent too fast
  if (b.website || Number(b.elapsed) < 2500) return send(res, 200, { ok: true });
  if (rateLimited('o:' + clientIp(req), 5, 3600e3)) return send(res, 429, { ok: false, error: 'rate' });

  const o = {
    name: clean(b.name, 80),
    contact: clean(b.contact, 120),
    type: TYPES.includes(b.type) ? b.type : '',
    platforms: Array.isArray(b.platforms) ? b.platforms.filter((p) => PLATFORMS.includes(p)) : [],
    duration: PRICES[b.duration] ? b.duration : '',
    price: PRICES[b.duration] || 0,
    budget: clean(b.budget, 60),
    deadline: clean(b.deadline, 60),
    reference: clean(b.reference, 300),
    details: clean(b.details, 3000),
    lang: b.lang === 'ru' ? 'ru' : 'uz',
  };
  const errors = {};
  if (o.name.length < 2) errors.name = 1;
  if (o.contact.replace(/\D/g, '').length < 7 && !/@\w{3,}/.test(o.contact)) errors.contact = 1;
  if (!o.duration) errors.duration = 1;
  if (o.details.length < 10) errors.details = 1;
  if (Object.keys(errors).length) return send(res, 422, { ok: false, errors });

  const now = Date.now();
  const id = `${now}-${Math.random().toString(36).slice(2, 8)}`;
  const order = {
    id, createdAt: new Date(now).toISOString(), status: 'new', note: '', ...o,
    meta: {
      device: deviceOf(ua),
      country: String(req.headers['x-vercel-ip-country'] || ''),
      source: sourceOf({ ref: b.ref, utm: b.utm, ua, host: String(req.headers.host || '') }),
      bot: isBot(ua),
    },
  };
  await put(`orders/${id}.json`, JSON.stringify(order), {
    access: 'private', addRandomSuffix: false, contentType: 'application/json',
  });
  await notifyTelegram(order);
  return send(res, 200, { ok: true });
}
