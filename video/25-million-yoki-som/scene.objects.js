// ---------- no particles in this reel ----------
function drawNotes(t) {}
const pop = (u, t0, d = .35) => E.back(seg(u, t0, d)), vis = (u, t0) => cl(seg(u, t0, .1));
// ---------- Veo footage: clip A (choice, S0), clip B (coin avalanche, S4-S5) ----------
const VID = $('vid'), FL = $('flash'), FPSV = 24, NA = 240, NB = 240;
function vidPick(t) {
  const i = sceneAt(t);
  if (i === 0) return ['fa', Math.min(NA, 1 + Math.floor(t * FPSV * 1.38))];
  if (i >= 4) return ['fb', Math.min(NB, 1 + Math.floor((t - ST[4]) * FPSV * 0.86))];
  return null;
}
window.vidSet = async (t) => {
  const p = vidPick(t), on = !!p;
  VID.style.display = on ? '' : 'none'; const SG = $('sign'), sOn = on && p[0] === 'fa'; SG.style.display = sOn ? '' : 'none';
  if (sOn) { const k = window.SIGNTR[p[1] - 1]; SG.style.transform = `translate(${k[0]}px,${k[1]}px) translate(-50%,-50%) scale(${k[2]})`; } $('vshade').style.display = on ? '' : 'none'; $('far').style.opacity = on ? 0 : 1; $('bg').style.opacity = on ? 0 : 1;
  $('vdark').style.opacity = sceneAt(t) === 5 ? cl(seg(t, ST[5], .4)) : 0;
  let f = 0; ST.forEach((s) => { if (s > 0) f = Math.max(f, 1 - Math.abs(t - s) / 0.12); });
  f = Math.max(f, cl((t - (TOTAL - 0.12)) / 0.12));   // loop flash back into the first frame
  FL.style.opacity = Math.max(0, f) * .5;
  if (!on) return;
  const i = sceneAt(t), u = t - ST[i];
  $('vwrap').style.transform = `scale(${1.03 + 0.05 * cl(u / sDur(i)) + 0.06 * Math.max(0, 1 - u / 0.25)})`;
  const src = `build/${p[0]}/${String(p[1]).padStart(4, '0')}.jpg`;
  if (VID.getAttribute('src') !== src) { VID.setAttribute('src', src); try { await VID.decode(); } catch (e) {} }
};
const stamp = (u, t0) => 2.1 - 1.1 * E.back(seg(u, t0, .3));
// chart: shared by S1-S3; bars grow from baseline (world y0 = 2600 + 600), max height = 12 mlrd
const BY = 2600 + 600, BH = 760, R12 = 12.0e9;
const fmtS = v => v < 1e6 ? fmt(v) + " SO'M" : v < 1e9 ? (v / 1e6).toFixed(0) + ' MLN' : (v / 1e9).toFixed(1).replace('.', ',') + ' MLRD';
function somAt(t) {   // animated value: rolls between day values on each scene's number cue
  const keys = [[ST[1] + cue(1, 'n512') - .5, 1, 512], [ST[2] + cue(2, 'n537') - .5, 512, 536870912], [ST[3] + cue(3, 'n86') - .5, 536870912, 8589934592]];
  let v = 1;
  for (const [t0, a, b] of keys) if (t > t0) { const p = E.out(seg(t, t0, .9)); v = Math.exp(Math.log(a) + (Math.log(b) - Math.log(a)) * p); }
  return v;
}
function objects(t) {
  const L = i => t - ST[i], on = t > ST[1] - .6 && t < ST[4] + .4 ? 1 : 0, u1 = L(1);
  const g = on * vis(u1, 0), cx = 0, xs = cx - 180, xd = cx + 180;
  // chart frame
  put('base', cx, BY + 5, 0, E.out(seg(u1, 0, .4)), 0, g);
  const hd = BH * E.out(seg(u1, .1, .6));
  $('barD').style.height = Math.max(1, hd) + 'px'; put('barD', xd, BY - hd / 2, 0, 1, 0, g);
  put('line12', cx, BY - BH, 10, 1, 0, g * .9 * cl(seg(u1, .5, .3)));
  put('lblD', xd, BY - hd - 90, 0, .9, 0, g * cl(seg(u1, .5, .3)));
  const v = somAt(t), hs = Math.max(14, BH * v / R12);
  $('barS').style.height = hs + 'px'; put('barS', xs, BY - hs / 2, 0, 1, 0, g);
  $('valS').textContent = fmtS(v);
  put('lblS', xs, BY - hs - 90, 0, .9, 0, g * cl(seg(u1, .3, .3)));
  put('icCoin', xs, BY + 110, 0, pop(u1, .2), Math.sin(t * 3) * 8, g);
  put('icCase', xd, BY + 115, 0, pop(u1, .3), 0, g);
  // S1: not even one bread
  { const u = L(1), o = t > ST[1] - .3 && t < ST[2] + .3 ? 1 : 0, k = cue(1, 'non');
    put('icNon', cx - 110, 2600 - 120, -60, pop(u, k - .35) * (1 + .03 * Math.sin(u * 4)), -6, o * vis(u, k - .35));
    put('icX', cx - 110, 2600 - 120, -120, .8 * stamp(u, k + .1), 0, o * cl(seg(u, k + .1, .08))); }
  // S2: million dollar still ~20x bigger
  { const u = L(2), o = t > ST[2] - .3 && t < ST[3] + .3 ? 1 : 0, k = cue(2, 'x20');
    put('x20', cx, 2600 - 120, -100, .8 * stamp(u, k), -4, o * cl(seg(u, k, .08))); }
  // S3: still losing
  { const u = L(3), o = t > ST[3] - .3 && t < ST[4] + .3 ? 1 : 0, k = cue(3, 'lose');
    put('icSad', xs, BY - BH * somAt(t) / R12 - 270, -40, pop(u, k - .1) * (1 + .04 * Math.sin(u * 5)), Math.sin(u * 6) * 5, o * vis(u, k - .1)); }
}
