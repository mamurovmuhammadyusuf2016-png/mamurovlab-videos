import { send, readBody, checkPassword, makeSessionCookie, clearSessionCookie, isAdmin, clientIp, rateLimited } from '../../lib/common.js';

export default async function handler(req, res) {
  if (req.method === 'GET') return send(res, 200, { ok: isAdmin(req) });
  if (req.method === 'DELETE') { res.setHeader('Set-Cookie', clearSessionCookie()); return send(res, 200, { ok: true }); }
  if (req.method !== 'POST') return send(res, 405, { ok: false });
  if (rateLimited('l:' + clientIp(req), 8, 900e3)) return send(res, 429, { ok: false, error: 'rate' });
  const { password } = await readBody(req);
  await new Promise((r) => setTimeout(r, 400));
  if (!checkPassword(password)) return send(res, 401, { ok: false });
  res.setHeader('Set-Cookie', makeSessionCookie());
  return send(res, 200, { ok: true });
}
