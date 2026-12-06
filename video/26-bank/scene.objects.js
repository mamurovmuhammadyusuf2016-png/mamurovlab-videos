function drawNotes(t) {}
const pop = (u, t0, d = .35) => E.back(seg(u, t0, d)), vis = (u, t0) => cl(seg(u, t0, .1));
const stamp = (u, t0) => 2.1 - 1.1 * E.back(seg(u, t0, .3));
// ---------- Flow footage: A = crowd at the bank (S0, darkened again in S3 for the loop), B = empty vault (S2) ----------
const VID = $('vid'), FL = $('flash'), FPSV = 24, NA = 192, NB = 192;
function vidPick(t) {
  const i = sceneAt(t);
  if (i === 0) return ['fa', Math.min(NA, 1 + Math.floor(t * FPSV * 1.06))];
  if (i === 2) return ['fb', Math.min(NB, 40 + Math.floor((t - ST[2]) * FPSV * 1.2))];
  if (i === 3) return ['fa', Math.min(NA, 1 + Math.floor((t - ST[3]) * FPSV * 0.85))];
  return null;
}
function placeSign(el, tr, n, extraBlur) {
  const k = tr[n - 1]; if (!k || k[0] < -400 || k[0] > 1480 || k[1] < -300 || k[1] > 2200) { el.style.display = 'none'; return; }
  el.style.display = 'block'; el.style.transform = `translate(${k[0]}px,${k[1]}px) translate(-50%,-50%) scale(${k[2]})`;
  el.style.filter = `blur(${(0.6 + extraBlur).toFixed(2)}px)`;
}
window.vidSet = async (t) => {
  const p = vidPick(t), on = !!p, i = sceneAt(t);
  VID.style.display = on ? '' : 'none'; $('vshade').style.display = on ? '' : 'none'; $('far').style.opacity = on ? 0 : 1; $('bg').style.opacity = on ? 0 : 1;
  $('signA').style.display = 'none'; $('signB').style.display = 'none';
  if (on && p[0] === 'fa') placeSign($('signA'), window.SA, p[1], 0);
  if (on && p[0] === 'fb') placeSign($('signB'), window.SB, p[1], 2.6 * cl((p[1] - 140) / 50));
  $('vdark').style.opacity = i === 3 ? cl(seg(t, ST[3], .35)) : 0;
  VID.style.filter = i === 3 ? `blur(${(5 * cl(seg(t, ST[3], .35))).toFixed(1)}px)` : '';
  let f = 0; ST.forEach((s) => { if (s > 0) f = Math.max(f, 1 - Math.abs(t - s) / 0.12); });
  f = Math.max(f, cl((t - (TOTAL - 0.12)) / 0.12)); FL.style.opacity = Math.max(0, f) * .5;
  if (!on) return;
  const u = t - ST[i];
  $('vwrap').style.transform = `scale(${1.03 + 0.05 * cl(u / sDur(i)) + 0.06 * Math.max(0, 1 - u / 0.25)})`;
  const src = `build/${p[0]}/${String(p[1]).padStart(4, '0')}.jpg`;
  if (VID.getAttribute('src') !== src) { VID.setAttribute('src', src); try { await VID.decode(); } catch (e) {} }
};
// ---------- S1: 100 coins -> 10 stay in the cash desk, 90 fly away as loans ----------
const COINS = [...document.querySelectorAll('.coin')];
function objects(t) {
  const u = t - ST[1], [x0, y0] = A[1], on = t > ST[1] - .6 && t < ST[2] + .4 ? 1 : 0;
  const k10 = cue(1, 'n10'), k90 = cue(1, 'n90'), kr = cue(1, 'kr');
  COINS.forEach((el, k) => {
    const r = Math.floor(k / 10), c = k % 10, top = r === 0;
    let x = x0 + (c - 4.5) * 80, y = y0 + 170 + (r - 4.5) * 80, sc = pop(u, .1 + k * .012, .3), op = on * vis(u, .1 + k * .012), rot = 0;
    if (top) { const g = E.out(seg(u, k10 - .1, .5)); y -= 60 * g; sc *= 1 + .25 * g + .05 * Math.sin(u * 6 + c) * g; }
    else {
      op *= 1 - .55 * cl(seg(u, k10, .3));
      const f = E.io(seg(u, k90 - .1 + (k % 7) * .02, .7)); const a = (k * 2.399) % (Math.PI * 2);
      x += Math.cos(a) * 900 * f; y += 500 * f + Math.sin(a) * 400 * f; rot = 400 * f * (k % 2 ? 1 : -1); op *= 1 - f;
    }
    put(el, x, y, 0, sc, rot, op);
  });
  put('kassa', x0, y0 - 380, -40, .8 * stamp(u, k10 + .1), -2, on * cl(seg(u, k10 + .1, .08)));
  put('kredit', x0, y0 + 620, -40, .8 * stamp(u, k90 + .2), 2, on * cl(seg(u, k90 + .2, .08)));
  [['e1', -260], ['e2', 0], ['e3', 260]].forEach(([id, dx], j) => put(id, x0 + dx, y0 + 200, -60, pop(u, kr - .2 + j * .12) * (1 + .04 * Math.sin(u * 5 + j)), (j - 1) * 8, on * vis(u, kr - .2 + j * .12)));
}
