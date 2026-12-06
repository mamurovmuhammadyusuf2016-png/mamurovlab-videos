// ---------- no particles in this reel ----------
function drawNotes(t) {}
const pop = (u, t0, d = .35) => E.back(seg(u, t0, d)), vis = (u, t0) => cl(seg(u, t0, .1));
// ---------- Veo footage: clip A (airport, S0), clip B (one coin over Earth shatters, S4) ----------
const VID = $('vid'), FL = $('flash'), FPSV = 24, NA = 240, NB = 240;
function vidPick(t) {
  const i = sceneAt(t);
  if (i === 0) return ['fa', Math.min(NA, 1 + Math.floor(t * FPSV * 1.15))];
  if (i === 4) return ['fb', Math.min(NB, 1 + Math.floor((t - ST[4]) * FPSV * 1.3))];
  return null;
}
window.vidSet = async (t) => {
  const p = vidPick(t), on = !!p;
  VID.style.display = on ? '' : 'none'; $('vshade').style.display = on ? '' : 'none'; $('far').style.opacity = on ? 0 : 1; $('bg').style.opacity = on ? 0 : 1;
  let f = 0; ST.forEach((s) => { if (s > 0) f = Math.max(f, 1 - Math.abs(t - s) / 0.12); }); FL.style.opacity = Math.max(0, f) * .5;
  if (!on) return;
  const i = sceneAt(t), u = t - ST[i];
  VID.style.transform = `scale(${1.03 + 0.05 * cl(u / sDur(i)) + 0.06 * Math.max(0, 1 - u / 0.25)})`;
  const src = `build/${p[0]}/${String(p[1]).padStart(4, '0')}.jpg`;
  if (VID.getAttribute('src') !== src) { VID.setAttribute('src', src); try { await VID.decode(); } catch (e) {} }
};
const stamp = (u, t0) => 2.1 - 1.1 * E.back(seg(u, t0, .3));
const ORB = [...document.querySelectorAll('.orb')];
function objects(t) {
  const L = i => t - ST[i];
  // S1: globe with currencies orbiting
  { const u = L(1), [x, y] = A[1], on = t > ST[1] - .6 && t < ST[2] + .4 ? 1 : 0, n = cue(1, 'n180');
    put('globe', x, y + 260, 0, pop(u, .05) * (1 + .03 * Math.sin(u * 3)), u * 8, on * vis(u, .05));
    ORB.forEach((el, k) => { const a = k / ORB.length * Math.PI * 2 + u * 1.1, r = 360 * E.out(seg(u, .15 + k * .06, .5));
      put(el, x + Math.cos(a) * r, y + 260 + Math.sin(a) * r * .55, Math.sin(a) * 180, .9, Math.sin(u * 2 + k) * 10, on * vis(u, .15 + k * .06)); });
    put('c180', x, y - 280, -40, .8 * stamp(u, n), -2, on * cl(seg(u, n, .08))); }
  // S2: four crisis steps tick in on the voice
  { const u = L(2), [x, y] = A[2], on = t > ST[2] - .6 && t < ST[3] + .4 ? 1 : 0;
    [['k1', 'dev', -260], ['k2', 'cheap', -80], ['k3', 'buy', 100], ['k4', 'up', 280]].forEach(([id, k, dy], i) => { const k0 = cue(2, k) - .12, p = E.out(seg(u, k0, .4));
      put(id, x + 900 * (1 - p), y + dy, -20, .86 * (.7 + .3 * E.back(seg(u, k0, .4))) * (id === 'k4' ? 1 + .06 * Math.max(0, Math.sin((u - k0) * 6)) : 1), (i % 2 ? 1.5 : -1.5), on * vis(u, k0)); }); }
  // S3: Greece locked inside the euro, unemployment 27%
  { const u = L(3), [x, y] = A[3], on = t > ST[3] - .6 && t < ST[4] + .4 ? 1 : 0, g = cue(3, 'gr'), lk = cue(3, 'lock'), uu = cue(3, 'u27');
    put('gr', x - 160, y - 120, 0, pop(u, g - .2), -4, on * vis(u, g - .2));
    put('eur', x + 200, y - 120, -20, pop(u, g + .2), 6, on * vis(u, g + .2));
    put('lock', x + 20, y - 40, -80, 2 - E.back(seg(u, lk, .3)), 0, on * cl(seg(u, lk, .08)));
    put('u27', x, y + 380, -40, .9 * stamp(u, uu), -3, on * cl(seg(u, uu, .08))); }
}
