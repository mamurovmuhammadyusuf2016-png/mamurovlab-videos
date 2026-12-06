# Assembles scene.html from the shared engine of reel 07 + reel-25-specific objects.
import re, os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, '..', '07-hech-kim-olmasa', 'scene.html')).read()
head = src[:src.index('/* hourglass */')]
engine = src[src.index('<script>\nconst C = window.CUES'):src.index('// ---------- sprites: sand grain')]
tail = src[src.index("const far = $('far')"):src.index('// ---------- city buildings')]
render = src[src.index('window.render = (t) => {'):]

engine = re.sub(r"const A = \[.*?\];", "const A = [[0, 0], [0, 2600], [0, 2600], [0, 2600], [0, 0], [0, 0]];", engine)
engine = re.sub(r"const SCENE_BG = \[.*?\];", "const SCENE_BG = [['#1a0f06', '#4a2a10'], ['#160a04', '#5a3410'], ['#140806', '#5a2410'], ['#1a0606', '#6a1a12'], ['#1a0f06', '#4a2a10'], ['#1a0f06', '#4a2a10']];", engine)
engine = re.sub(r"function hold\(i, u\) \{.*?\n  return \{ x, y, z, roll \};\n\}", '''function shake(k, amp) { if (k <= 0 || k > 1.1) return [0, 0, 0]; const e = Math.exp(-k * 4.5); return [Math.sin(k * 80) * amp * e, Math.cos(k * 70) * amp * e, Math.sin(k * 55) * 1.2 * e]; }
function hold(i, u) {
  const d = sDur(i), p = E.io(cl(u / d));
  let [x, y] = A[i];
  let z = -1000 + 150 * p;
  x += Math.sin(u * 0.9 + i * 1.7) * 18; y += Math.cos(u * 0.7 + i * 2.3) * 12;
  let roll = Math.sin(u * 0.8 + i) * 1.1;
  let s = [0, 0, 0];
  if (i === 1) { s = shake(u - cue(1, 'non'), 10); }
  if (i === 2) { z = -1000 - 80 * p; s = shake(u - cue(2, 'x20'), 10); }
  if (i === 3) { z = -1080 + 160 * p; const a1 = shake(u - cue(3, 'n86'), 8), a2 = shake(u - cue(3, 'lose'), 12); s = [a1[0] + a2[0], a1[1] + a2[1], a1[2] + a2[2]]; }
  return { x: x + s[0], y: y + s[1], z, roll: roll + s[2] };
}''', engine, flags=re.S)

css = open(os.path.join(here, 'scene.css')).read()
body = open(os.path.join(here, 'scene.body.html')).read()
objs = open(os.path.join(here, 'scene.objects.js')).read()
head = head.replace('<script src="cues.js"></script>', '<script src="cues.js"></script>\n<script src="signtrack.js"></script>')
out = head + css + '\n</style></head>\n<body>\n' + body + '\n' + engine + objs + '\n' + tail + '\n' + render
out = out.replace('</body>', '<script>const __r = window.render; window.render = async (t, s, tot) => { __r(t, s, tot); await window.vidSet(t); };</script>\n</body>')
open(os.path.join(here, 'scene.html'), 'w').write(out)
print('scene.html', len(out))
