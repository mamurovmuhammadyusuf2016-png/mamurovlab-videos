import { put, del } from '@vercel/blob';
import { send, readBody, isAdmin, readJson, listAll } from '../../lib/common.js';

const STATUSES = new Set(['new', 'work', 'done', 'archive']);
const validId = (id) => /^\d{13}-[a-z0-9]{1,8}$/.test(String(id || ''));

export default async function handler(req, res) {
  if (!isAdmin(req)) return send(res, 401, { ok: false });

  if (req.method === 'GET') {
    const blobs = await listAll('orders/');
    const orders = (await Promise.all(blobs.map((b) => readJson(b.pathname).catch(() => null)))).filter(Boolean);
    orders.sort((a, b) => (a.createdAt < b.createdAt ? 1 : -1));
    return send(res, 200, { ok: true, orders });
  }

  if (req.method === 'PATCH') {
    const b = await readBody(req);
    if (!validId(b.id)) return send(res, 400, { ok: false });
    const path = `orders/${b.id}.json`;
    const o = await readJson(path);
    if (!o) return send(res, 404, { ok: false });
    if (b.status !== undefined && STATUSES.has(b.status)) o.status = b.status;
    if (b.note !== undefined) o.note = String(b.note).slice(0, 2000);
    o.updatedAt = new Date().toISOString();
    await put(path, JSON.stringify(o), { access: 'private', addRandomSuffix: false, allowOverwrite: true, contentType: 'application/json' });
    return send(res, 200, { ok: true, order: o });
  }

  if (req.method === 'DELETE') {
    const id = new URL(req.url, 'http://x').searchParams.get('id');
    if (!validId(id)) return send(res, 400, { ok: false });
    await del(`orders/${id}.json`);
    return send(res, 200, { ok: true });
  }

  return send(res, 405, { ok: false });
}
