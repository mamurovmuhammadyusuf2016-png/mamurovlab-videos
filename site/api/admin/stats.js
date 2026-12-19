import { put, del } from '@vercel/blob';
import { send, isAdmin, readJson, listAll, dayOf } from '../../lib/common.js';

const DAYS = 30;

function emptyDay(day) {
  return { day, pv: 0, visitors: [], src: {}, dev: {}, cc: {}, plays: {}, tg: 0, lang: {} };
}

function inc(obj, k, n = 1) { obj[k] = (obj[k] || 0) + n; }

// raw event pathname: e/<day>/<ts-rnd>.<type>.<visitor>.<src>.<dev>.<cc>.<video>.txt
function parseEvent(pathname) {
  const [, day, file] = pathname.split('/');
  const p = file.replace(/\.txt$/, '').split('.');
  if (p.length < 7) return null;
  return { day, type: p[1], visitor: p[2], src: p[3], dev: p[4], cc: p[5], video: p[6] };
}

function addEvent(agg, e, visitorSet) {
  if (e.type === 'pv') {
    agg.pv += 1;
    visitorSet.add(e.visitor);
    inc(agg.src, e.src); inc(agg.dev, e.dev); inc(agg.cc, e.cc.toUpperCase());
    inc(agg.lang, e.video === 'ru' ? 'ru' : 'uz');
  } else if (e.type === 'play') {
    inc(agg.plays, e.video);
  } else if (e.type === 'tg') {
    agg.tg = (agg.tg || 0) + 1;
  }
}

function mergeInto(a, b) {
  a.pv += b.pv;
  a.tg = (a.tg || 0) + (b.tg || 0);
  a.lang = a.lang || {};
  a.visitors = [...new Set([...a.visitors, ...b.visitors])];
  for (const k of ['src', 'dev', 'cc', 'plays', 'lang']) for (const [x, n] of Object.entries(b[k] || {})) inc(a[k], x, n);
  return a;
}

export default async function handler(req, res) {
  if (!isAdmin(req)) return send(res, 401, { ok: false });

  const now = Date.now();
  const today = dayOf(now);
  const wanted = Array.from({ length: DAYS }, (_, i) => dayOf(now - (DAYS - 1 - i) * 864e5));
  const wantedSet = new Set(wanted);

  const [raw, rollBlobs, orderBlobs] = await Promise.all([listAll('e/'), listAll('s/'), listAll('orders/')]);

  // group raw events by day
  const rawByDay = new Map();
  for (const b of raw) {
    const e = parseEvent(b.pathname);
    if (!e) continue;
    if (!rawByDay.has(e.day)) rawByDay.set(e.day, { events: [], urls: [] });
    const g = rawByDay.get(e.day);
    g.events.push(e); g.urls.push(b.url);
  }

  const rollPath = (d) => `s/${d}.json`;
  const rollExists = new Set(rollBlobs.map((b) => b.pathname));
  const days = new Map();

  // load stored daily rollups inside the window
  await Promise.all(wanted.filter((d) => rollExists.has(rollPath(d))).map(async (d) => {
    const r = await readJson(rollPath(d)).catch(() => null);
    if (r) days.set(d, r);
  }));

  // compact finished days: raw -> rollup, then delete raw files
  for (const [d, g] of rawByDay) {
    const agg = emptyDay(d);
    const vs = new Set();
    for (const e of g.events) addEvent(agg, e, vs);
    agg.visitors = [...vs];
    if (d < today) {
      let base = days.get(d) || (rollExists.has(rollPath(d)) ? await readJson(rollPath(d)).catch(() => null) : null) || emptyDay(d);
      base = mergeInto(base, agg);
      await put(rollPath(d), JSON.stringify(base), { access: 'private', addRandomSuffix: false, allowOverwrite: true, contentType: 'application/json' });
      for (let i = 0; i < g.urls.length; i += 500) await del(g.urls.slice(i, i + 500));
      if (wantedSet.has(d)) days.set(d, base);
    } else {
      days.set(d, mergeInto(days.get(d) || emptyDay(d), agg));
    }
  }

  // orders per day
  const ordersByDay = {};
  for (const b of orderBlobs) {
    const ts = Number(b.pathname.slice(7, 20));
    if (ts) inc(ordersByDay, dayOf(ts));
  }

  const series = wanted.map((d) => {
    const x = days.get(d) || emptyDay(d);
    return { day: d, pv: x.pv, uv: x.visitors.length, plays: Object.values(x.plays).reduce((s, n) => s + n, 0), tg: x.tg || 0, orders: ordersByDay[d] || 0 };
  });

  function period(n) {
    const ds = wanted.slice(-n);
    const vs = new Set();
    const t = { pv: 0, uv: 0, plays: 0, tg: 0, orders: 0, src: {}, dev: {}, cc: {}, videos: {}, lang: {} };
    for (const d of ds) {
      const x = days.get(d);
      t.orders += ordersByDay[d] || 0;
      if (!x) continue;
      t.pv += x.pv;
      t.tg += x.tg || 0;
      for (const [k, v] of Object.entries(x.lang || {})) inc(t.lang, k, v);
      x.visitors.forEach((v) => vs.add(v));
      for (const [k, v] of Object.entries(x.src)) inc(t.src, k, v);
      for (const [k, v] of Object.entries(x.dev)) inc(t.dev, k, v);
      for (const [k, v] of Object.entries(x.cc)) inc(t.cc, k, v);
      for (const [k, v] of Object.entries(x.plays)) { inc(t.videos, k, v); t.plays += v; }
    }
    t.uv = vs.size;
    return t;
  }

  return send(res, 200, {
    ok: true,
    today,
    series,
    periods: { d1: period(1), d7: period(7), d30: period(30) },
    totalOrders: orderBlobs.length,
  });
}
