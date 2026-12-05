# Music + SFX + voice for 40-euv. python3 audio.py -> build/mix.wav
import json, os, re, wave, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(here, 'build'); os.makedirs(B, exist_ok=True)
src = open(os.path.join(here, '../29-tanlov/audio.py')).read(); head = src[:src.index("vo = C['vo']")]
G = {'__file__': os.path.join(here, '../29-tanlov/audio.py')}; exec(head, G)
SR = G['SR']; TOT = json.load(open(os.path.join(here, 'timeline.json')))['total']; T = TOT + .2; N = int(T * SR); G['N'] = N; G['T'] = T
g = G.__getitem__; add = g('add')
kick, clap, hat, pluck, bass, pad, sweep, boom, ching, popf, tick, thud, click = [g(k) for k in 'kick clap hat pluck bass pad noise_sweep boom ching pop tick thud click'.split()]
cues = open(os.path.join(here, 'cues.js')).read(); ss = [float(x) for x in re.search(r'ss: \[([^\]]+)\]', cues, re.S).group(1).replace('\n', ' ').split(',')]
sub = {k: float(v) for k, v in re.findall(r'(\w+): ([\d.]+)', re.search(r'sub: \{([^}]+)\}', cues).group(1))}
BPM = 120; E8 = 60 / BPM / 2; BAR = E8 * 8
M = np.zeros((N, 2)); CH = [(45, [57, 60, 64]), (41, [53, 57, 60]), (48, [55, 60, 64]), (43, [55, 59, 62])]
for b in range(int(T / E8) + 1):
    t = b * E8; pos = b % 8; root, tri = CH[int(t // BAR) % 4]
    if t > TOT - .3: break
    sec = 1 if t < ss[3] else 2 if t < ss[10] else 1 if t < ss[12] else 0 if t < ss[14] else 2
    if sec and (pos in (0, 4) or (sec == 2 and pos == 3)): add(M, t, kick(.5))
    if sec >= 1 and pos in (2, 6): add(M, t, clap(), .2)
    add(M, t, hat(pos % 2 == 1), .26, .3)
    add(M, t, bass(root - 12, E8 * 1.2), .5)
    add(M, t, pluck(tri[pos % 3] + (12 if pos in (3, 7) else 0), .25), .38, -.3 if pos % 2 else .3)
    if pos == 0: add(M, t, pad(tri, BAR), .55)
X = np.zeros((N, 2)); R = np.random.default_rng(3)
add(X, 0.05, boom(.4, .8), .5); add(X, 0.15, ching(), .55); add(X, 0.5, popf(), .4)
for i in (3, 4, 5, 7, 10, 11, 12, 14): add(X, max(0, ss[i] - .2), sweep(.4, 600, 6000, .4), .45)
add(X, ss[1] + .3, popf(), .5); add(X, ss[2], thud(), .7); add(X, ss[2] + .05, popf(), .4)
for j in range(6): add(X, ss[3] + .05 + (j // 2) * .08 + (j % 2) * .25 + .4, popf(), .35)
add(X, ss[3] + .85, sweep(2.0, 90, 900, 2.0), .55)
add(X, ss[4], boom(.5, .9), .7); add(X, ss[4] + .05, sweep(.8, 3000, 300, .8), .35)
for k in np.arange(ss[4] + .1, ss[4] + 1.4, .06): add(X, k, tick(), .22)
add(X, ss[4] + .5, popf(), .4)
t0 = ss[5]; base = t0 - .4; hits = []
k = 1
while True:
    h = base + k / .9
    if h >= t0 + 1.4: break
    hits.append(h); k += 1
h = t0 + 1.4 + (1 - ((t0 + 1.4 - base) * .9) % 1) / 6
while h < ss[7] - .1: hits.append(h); h += 1 / 6
for h in hits: add(X, h, click(), .35 if h < t0 + 1.4 else .2)
for h in hits[:2]: add(X, h, boom(.25, .6), .45)
add(X, ss[6] + .1, boom(.5, .9), .6); add(X, ss[6] + 1.0, ching(), .4); add(X, ss[6] + 1.9, thud(), .6)
add(X, ss[7] + .1, sweep(1.4, 2000, 7000, 1.4), .3)
gm = ss[7] + 1.75; add(X, gm, ching(), .5); add(X, gm + .5, popf(), .4)
add(X, ss[8] + .15, thud(), .6); add(X, ss[9] + .1, ching(), .5); add(X, ss[9] + .1, popf(), .4)
add(X, ss[10] + .1, popf(), .5); add(X, ss[10] + 1.1, popf(), .5); add(X, ss[10] + .4, ching(), .3); add(X, ss[10] + 1.4, ching(), .3)
add(X, ss[10] + 2.3, thud(), .7)
add(X, ss[11] - .1, sweep(1.1, 120, 500, 1.1), .45); add(X, ss[11] + .75, thud(), .8); add(X, ss[11] + .95, boom(.45, .8), .7)
for q in range(4): add(X, ss[12] + .8 + q * .12, popf(), .5)
add(X, ss[13] + .1, ching(), .5)
add(X, ss[14] + .05, boom(.4, .8), .55); add(X, ss[14] + .15, ching(), .6)
for j in range(10): add(X, ss[14] + .15 + j * .05, popf(), .25)
add(X, TOT - .7, sweep(.5, 600, 6000, .5), .4)
V = np.zeros(N); w = wave.open(os.path.join(here, 'voice', 'v0.wav')); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
assert w.getframerate() == SR, (w.getframerate(), SR)
V[:len(a[:N])] += a[:N]
G.update(M=M, X=X, V=V, wave=wave, B=B)
tail = src[src.index("def wr(name, x):"):].replace("print('mix ok', round(T, 2), 's')", "print('mix ok', round(T, 2))")
exec(tail, G)
