// Dollar kayfiyati: the USD rate in so'm (CBU) and a coin whose face shows how the so'm feels today.
const M = Modifier, { Normal, Medium, SemiBold, Bold, ExtraBold } = FontWeight, middle = Alignment.CenterVertically, gap = Arrangement.spacedBy;
const BASE = "https://cbu.uz/uz/arkhiv-kursov-valyut/json/USD/", ZONE = "Asia/Tashkent";
const MON = ["yan", "fev", "mar", "apr", "may", "iyn", "iyl", "avg", "sen", "okt", "noy", "dek"];
// Colors for each mood: the ground moves with the so'm.
const KS = {
  happy: { ground: ColorProvider("#E3F4D3", "#142A19"), box: ColorProvider("#CCE8B2", "#21402A"), ink: ColorProvider("#16361C", "#E3F4D3"), soft: ColorProvider("#3F5F44", "#A9C7AE"), accent: ColorProvider("#1C6E2E", "#86E09A"), track: ColorProvider("#B5DC97", "#2C5236") },
  calm: { ground: ColorProvider("#F4EEDC", "#26221A"), box: ColorProvider("#E6DCC0", "#3A3426"), ink: ColorProvider("#3A2F12", "#F4EEDC"), soft: ColorProvider("#635634", "#C9BD9E"), accent: ColorProvider("#6E5200", "#E8C25A"), track: ColorProvider("#DCCFA8", "#4A4231") },
  sad: { ground: ColorProvider("#FBE3DE", "#2E1717"), box: ColorProvider("#F3CBC3", "#472424"), ink: ColorProvider("#4A1410", "#FBE3DE"), soft: ColorProvider("#743630", "#D9AAA3"), accent: ColorProvider("#A3221B", "#FF9A90"), track: ColorProvider("#EDB6AC", "#5A2E2E") },
};
KS.panic = KS.sad;
const WORDS = { happy: "So'm xursand", calm: "So'm tinch", sad: "So'm xafa", panic: "So'm vahimada" };
const moodOf = diff => (diff <= -3 ? "happy" : diff < 3 ? "calm" : diff < 30 ? "sad" : "panic");   // diff: so'm per dollar since the day before; up is bad for the so'm
// Dates (from start.js, as they are).
const DAY = 86400000;
const dayAt = (year, month, day) => Date.UTC(year, month - 1, day) / DAY;
const FORMATS = new Map(), formatOf = (locale, options) => { const key = locale + JSON.stringify(options); if (!FORMATS.has(key)) FORMATS.set(key, new Intl.DateTimeFormat(locale, options)); return FORMATS.get(key); };
const dayOf = (when, zone) => {
  if (typeof when === "string" && /^\d{4}-\d{2}-\d{2}([T ][\d:.]+)?$/.test(when)) return dayAt(+when.slice(0, 4), +when.slice(5, 7), +when.slice(8, 10));
  if (typeof when === "number" && Math.abs(when) < 1e7) return when;
  const date = new Date(typeof when === "number" && when >= 1e9 && when < 4e9 ? when * 1000 : when ?? NaN), p = {};
  if (isNaN(date)) return NaN;
  for (const { type, value } of formatOf("en-US", { timeZone: zone, year: "numeric", month: "numeric", day: "numeric" }).formatToParts(date)) p[type] = +value;
  return dayAt(p.year, p.month, p.day);
};
const partsOf = day => { const d = new Date(day * DAY); return { year: d.getUTCFullYear(), month: d.getUTCMonth() + 1, n: d.getUTCDate(), weekday: d.getUTCDay() }; };
const iso = day => { const p = partsOf(day); return p.year + "-" + String(p.month).padStart(2, "0") + "-" + String(p.n).padStart(2, "0"); };
// Words and numbers.
const group = v => String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g, " ");
const num = v => String(Number(Math.abs(v).toFixed(2))).replace(".", ",");
const dateLabel = day => +day.slice(8, 10) + "-" + MON[+day.slice(5, 7) - 1];
const dirIcon = d => (d > 0 ? "arrowUp" : d < 0 ? "arrowDown" : "minus");
const dirWord = d => (d > 0 ? "Dollar oshdi" : d < 0 ? "Dollar tushdi" : "O'zgarmadi");
const edge = ctx => (ctx.width < 150 || ctx.height < 130 ? 16 : 20);
const say = (text, size, weight, color, m = M, more) => Text(String(text), m, { fontSize: size, fontWeight: weight, color, letterSpacing: 0, maxLines: 1, overflow: TextOverflow.Ellipsis, ...(more?.maxLines > 1 && size < 20 ? { lineHeight: size * 1.3 } : {}), ...more });
const disc = (icon, says, onClick, fill, ink, m = M, size = 40) => FilledIconButton(m.size(size), { onClick, colors: IconButtonDefaults.filledIconButtonColors({ containerColor: fill, contentColor: ink }) }, Icon(icon, M.size(20), { bold: true, contentDescription: says }));
const fits = (room, pitch, ctx) => Math.max(1, Math.floor(room / (pitch * Math.min(ctx.fontScale, 1.2)) + (ctx.fontScale > 1 ? 0.15 : 0)));
// THE COIN. 1 Canvas, 100 x 100 units. Its face follows the mood.
const FACE = { happy: "#EFA935", calm: "#F2C94C", sad: "#EBD38A", panic: "#E6DAA6" }, RIM = { happy: "#C47F12", calm: "#C99A1E", sad: "#BFA358", panic: "#B5A673" };
const DARK = "#3B2408", TEAR = "#3D9BE9";
const drop = (x, y, s) => Path("M" + x + " " + y + " Q" + (x + s) + " " + (y + s * 1.6) + " " + x + " " + (y + s * 2.1) + " Q" + (x - s) + " " + (y + s * 1.6) + " " + x + " " + y + " Z");
const oval = (d, x, y, w, h, color) => d.drawOval({ color, topLeft: Offset(x, y), size: Size(w, h) });
const coin = (mood, s) => Canvas(M.size(s).semantics({ contentDescription: WORDS[mood] }), { viewport: [100, 100] }, d => {
  d.drawCircle({ color: RIM[mood], radius: 49, center: Offset(50, 50) });
  d.drawCircle({ color: FACE[mood], radius: 43, center: Offset(50, 50) });
  oval(d, 22, 14, 20, 10, Color("#FFFFFF").copy({ alpha: 0.4 }));
  if (mood === "happy") {   // tanned, in sunglasses, with a wide smile
    d.drawRoundRect({ color: DARK, topLeft: Offset(20, 35), size: Size(26, 16), cornerRadius: CornerRadius(7) });
    d.drawRoundRect({ color: DARK, topLeft: Offset(54, 35), size: Size(26, 16), cornerRadius: CornerRadius(7) });
    d.drawRect({ color: DARK, topLeft: Offset(44, 38), size: Size(12, 4) });
    d.drawRect({ color: Color("#FFFFFF").copy({ alpha: 0.55 }), topLeft: Offset(25, 38), size: Size(8, 3) });
    d.drawRect({ color: Color("#FFFFFF").copy({ alpha: 0.55 }), topLeft: Offset(59, 38), size: Size(8, 3) });
    d.drawPath({ path: Path("M27 60 Q50 88 73 60 Q50 71 27 60 Z"), color: DARK });
    oval(d, 13, 55, 12, 7, Color("#E8664A").copy({ alpha: 0.5 }));
    oval(d, 75, 55, 12, 7, Color("#E8664A").copy({ alpha: 0.5 }));
  } else if (mood === "calm") {
    oval(d, 32, 35, 9, 13, DARK); oval(d, 59, 35, 9, 13, DARK);
    d.drawRoundRect({ color: DARK, topLeft: Offset(38, 64), size: Size(24, 6), cornerRadius: CornerRadius(3) });
  } else {   // sad: brows up in the middle, a frown, tears and sweat; panic: an open mouth and more of both
    const panic = mood === "panic";
    d.drawPath({ path: Path("M24 36 L42 27 L44 31 L26 40 Z"), color: DARK });
    d.drawPath({ path: Path("M76 36 L58 27 L56 31 L74 40 Z"), color: DARK });
    if (panic) { oval(d, 27, 39, 16, 16, "#FFFFFF"); oval(d, 57, 39, 16, 16, "#FFFFFF"); oval(d, 32, 44, 7, 7, DARK); oval(d, 62, 44, 7, 7, DARK); }
    else { oval(d, 32, 40, 9, 11, DARK); oval(d, 59, 40, 9, 11, DARK); }
    d.drawPath({ path: panic ? Path("M40 70 Q40 60 50 60 Q60 60 60 70 Q60 80 50 80 Q40 80 40 70 Z") : Path("M31 76 Q50 56 69 76 Q50 67 31 76 Z"), color: DARK });
    [[36, 54, 4], [64, 54, 4], ...(panic ? [[29, 62, 4], [71, 62, 4]] : [])].forEach(([x, y, r]) => d.drawPath({ path: drop(x, y, r), color: TEAR }));
    d.drawPath({ path: drop(80, 10, 5), color: TEAR });
    if (panic) d.drawPath({ path: drop(18, 14, 4), color: TEAR });
  }
});

widget = {
  initialState: { days: [], at: 0, failed: 0 }, refreshMinutes: 180,
  leftOut: { small: ["refresh"] },
  async load(ctx) {   // the latest rate and the 13 days before it; weekends repeat a day, so days are kept by their own date
    const today = dayOf(ctx.now, ZONE);
    const get = async url => { const r = await fetch(url); if (!r.ok) throw new Error("status " + r.status); const j = await r.json(); if (!Array.isArray(j) || !j[0] || !(+j[0].Rate > 0) || !/^\d\d\.\d\d\.\d{4}$/.test(j[0].Date)) throw new Error("bad data"); return j[0]; };
    const past = Array.from({ length: 13 }, (_, i) => today - 13 + i).map(d => get(BASE + iso(d) + "/").catch(() => null));
    const [now, ...before] = await Promise.all([get(BASE), ...past]);
    const map = {};
    for (const x of [...before, now]) if (x) { const day = x.Date.split(".").reverse().join("-"); map[day] = { day, rate: +x.Rate, diff: +x.Diff || 0 }; }
    ctx.state.days = Object.values(map).sort((a, b) => (a.day < b.day ? -1 : 1)).slice(-14);
    ctx.state.at = ctx.now;
  },
  actions: { async refresh(ctx) { try { await widget.load(ctx); ctx.state.failed = 0; } catch (e) { ctx.state.failed = (ctx.state.failed || 0) + 1; } } },
  render(ctx) {
    const E = edge(ctx), W = ctx.width, H = ctx.height, f = ctx.size, iw = W - 2 * E, ih = H - 2 * E;
    const days = ctx.state.days || [], last = days[days.length - 1], mood = last ? moodOf(last.diff) : "calm", K = KS[mood];
    const root = x => Surface({ color: K.ground, contentColor: K.ink }, x);
    const refresh = disc("arrowClockwise", "Yangilash", action("refresh"), K.track, K.ink, M, 36);
    const label = (text, m = M, size = 15) => say(text, size, Normal, K.soft, m);
    const name = room => (room >= 108 ? "Dollar kursi" : "Dollar");   // room: the width for the label
    const top = room => Row(M.fillMaxWidth().height(36), { verticalAlignment: middle }, label(name(room - 40), M.weight(1), room - 40 >= 58 ? 15 : 13), refresh);
    const hero = hh => Box(M.fillMaxWidth().height(hh), { contentAlignment: Alignment.CenterStart }, last
      ? Text(group(last.rate), M.fillMaxWidth().semantics({ contentDescription: group(last.rate) + " so'm" }), { color: K.ink, fontWeight: ExtraBold, letterSpacing: 0, maxLines: 1, fontFeatureSettings: "tnum", autoSize: TextAutoSize.StepBased({ minFontSize: 16, maxFontSize: Math.max(18, Math.min(80, Math.floor(hh / 1.25))) }) })
      : say(ctx.loadError || ctx.state.failed ? "Kurs olinmadi" : "Kurs kutilmoqda", 17, Bold, K.ink, M, { maxLines: 2 }));
    const change = (size = 15) => Row(M.height(22).alpha(last ? 1 : 0), { verticalAlignment: middle, horizontalArrangement: gap(4) },
      Icon(dirIcon(last?.diff ?? 0), M.size(20), { tint: K.accent, bold: true, contentDescription: dirWord(last?.diff ?? 0) }),
      say(num(last?.diff ?? 0) + " so'm", size, SemiBold, K.accent));
    const meta = (withDate, lines = 1) => say(last ? WORDS[mood] + (withDate ? " · " + dateLabel(last.day) : "") : " ", 15, Normal, K.soft, M, { maxLines: lines });
    const chart = m => Chart(m, { type: "line", data: days.map(x => x.rate), color: K.accent, lineWidth: 2.5, smooth: true, xAxis: false, yAxis: false, fill: { from: 0.25, to: 0 }, mark: { at: -1, dot: 8 } });

    if (f === "small") {
      const hh = ih < 140 ? 32 : 40, s = Math.max(24, Math.min(iw, ih - 18 - hh - 22 - 14));
      return root(Column(M.fillMaxSize().padding(E), { verticalArrangement: gap(4) },
        label(name(iw)), Box(M.fillMaxWidth().weight(1), { contentAlignment: Alignment.Center }, coin(mood, s)), hero(hh), change(13)));
    }
    if (f === "wide" && H < 160) {   // 1 row: the coin, the rate, refresh
      const v = H < 130 ? 8 : 12, s = Math.min(H - 2 * v, 64), cw = iw - s - 36 - 24;
      return root(Row(M.fillMaxSize().padding({ horizontal: E, vertical: v }), { verticalAlignment: middle, horizontalArrangement: gap(12) },
        coin(mood, s), Column(M.weight(1), label(name(cw)), hero(Math.max(28, Math.min(52, H - 2 * v - 18 - 22 - 4))), change()), refresh));
    }
    if (f === "wide") {
      const s = Math.min(ih, Math.round(iw * 0.34)), cw = iw - s - 16, withMeta = ih >= 140;
      return root(Row(M.fillMaxSize().padding(E), { verticalAlignment: middle, horizontalArrangement: gap(16) },
        coin(mood, s),
        Column(M.weight(1).fillMaxHeight(), top(cw), Spacer(M.weight(1)), hero(Math.max(36, Math.min(72, ih - 36 - 22 - (withMeta ? 20 : 0) - 8))), change(), withMeta ? meta(cw >= 160) : null)));
    }
    if (f === "tall") {
      const s = Math.min(iw, Math.round(ih * 0.36)), rest = ih - 36 - 8 - s - 8 - 52 - 22 - 4 - 40 - 12;
      return root(Column(M.fillMaxSize().padding(E), top(iw), Spacer(M.height(8)),
        Box(M.fillMaxWidth(), { contentAlignment: Alignment.Center }, coin(mood, s)), Spacer(M.height(8)),
        hero(52), change(), Spacer(M.height(4)), meta(false, 2),
        days.length >= 3 && rest >= 48 ? chart(M.weight(1).fillMaxWidth().padding({ top: 12 })) : Spacer(M.weight(1))));
    }
    // large: the coin and the rate, 2 weeks as a line, then each day in a list
    const s = Math.round(Math.min(132, ih * 0.3, iw * 0.36)), headH = Math.max(s, 36 + 44 + 22 + 20), ch = days.length >= 3 && ih >= 320 ? Math.round(Math.min(72, ih * 0.16)) : 0;
    const listRoom = ih - headH - (ch ? ch + 12 : 0) - 12 - 16, k = fits(listRoom, 34, ctx), rows = [...days].reverse(), rs = iw < 280 ? 13 : 15;
    const row = r => Row(M.fillMaxWidth().fillParentMaxHeight(1 / k), { verticalAlignment: middle, horizontalArrangement: gap(8) },
      say(dateLabel(r.day), rs, r === last ? SemiBold : Normal, r === last ? K.ink : K.soft, M.weight(1)),
      say(group(r.rate), rs, SemiBold, K.ink, M, { fontFeatureSettings: "tnum" }),
      Row(M.width(rs < 15 ? 62 : 72), { verticalAlignment: middle, horizontalArrangement: gap(2, Alignment.End) },
        Icon(dirIcon(r.diff), M.size(20), { tint: r === last ? K.accent : K.soft, contentDescription: dirWord(r.diff) }), say(num(r.diff), rs, Medium, r === last ? K.accent : K.soft)));
    return root(Column(M.fillMaxSize().padding(E),
      Row(M.fillMaxWidth().height(headH), { verticalAlignment: middle, horizontalArrangement: gap(16) }, coin(mood, s),
        Column(M.weight(1), top(iw - s - 16), hero(44), change(), meta(false))),
      ch ? chart(M.fillMaxWidth().height(ch).padding({ top: 12 })) : null, Spacer(M.height(12)),
      days.length ? Column(M.weight(1).fillMaxWidth().background(K.box, RoundedCornerShape(16)).padding({ horizontal: 12, vertical: 8 }), LazyColumn(M.fillMaxSize(), items(rows, { key: r => r.day }, row)))
        : Box(M.weight(1).fillMaxWidth().background(K.box, RoundedCornerShape(16)), { contentAlignment: Alignment.Center }, label("Kunlar kutilmoqda"))));
  },
};
