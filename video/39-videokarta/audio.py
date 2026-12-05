# Music + SFX + voice for 39-videokarta. python3 audio.py -> build/mix.wav
import json, os, re, wave, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(here, 'build'); os.makedirs(B, exist_ok=True)
src = open(os.path.join(here, '../29-tanlov/audio.py')).read(); head = src[:src.index("vo = C['vo']")]
G = {'__file__': os.path.join(here, '../29-tanlov/audio.py')}; exec(head, G)
SR = G['SR']; TOT = json.load(open(os.path.join(here, 'timeline.json')))['total']; T = TOT + .2; N = int(T * SR); G['N'] = N; G['T'] = T
g = G.__getitem__; add = g('add')
kick, clap, hat, pluck, bass, pad, sweep, boom, ching, popf, tick, thud, click = [g(k) for k in 'kick clap hat pluck bass pad noise_sweep boom ching pop tick thud click'.split()]
cues = open(os.path.join(here, 'cues.js')).read(); ss = [float(x) for x in re.search(r'ss: \[([^\]]+)\]', cues, re.S).group(1).replace('\n', ' ').split(',')]
sub = {k: float(v) for k, v in re.findall(r'(\w+): ([\d.]+)', re.search(r'sub: \{([^}]+)\}', cues).group(1))}
BPM = 100; E8 = 60 / BPM / 2; BAR = E8 * 8
M = np.zeros((N, 2)); CH = [(45, [57, 60, 64]), (41, [53, 57, 60]), (48, [55, 60, 64]), (43, [55, 59, 62])]
for b in range(int(T / E8) + 1):
    t = b * E8; pos = b % 8; root, tri = CH[int(t // BAR) % 4]
    if t > TOT - .3: break
    sec = 0 if t < ss[1] else 1 if t < ss[9] else 2 if t < ss[21] else 1 if t < ss[24] else 2
    if sec and (pos in (0, 4) or (sec == 2 and pos == 3)): add(M, t, kick(.5))
    if sec >= 1 and pos in (2, 6): add(M, t, clap(), .2)
    add(M, t, hat(pos % 2 == 1), .26, .3)
    add(M, t, bass(root - 12, E8 * 1.2), .5)
    add(M, t, pluck(tri[pos % 3] + (12 if pos in (3, 7) else 0), .25), .38, -.3 if pos % 2 else .3)
    if pos == 0: add(M, t, pad(tri, BAR), .55)
X = np.zeros((N, 2)); R = np.random.default_rng(3)
add(X, 0.1, sweep(1.0, 300, 3000, 1.0), .45); add(X, 0.7, ching(), .45); add(X, 1.3, popf(), .5)
for i in (1, 4, 6, 9, 13, 17, 21, 24, 27, 28, 30, 32): add(X, max(0, ss[i] - .2), sweep(.4, 600, 6000, .4), .45)
p0 = ss[2] - 1.3
for j in range(14): add(X, p0 + R.random() * .8, popf(), .3)
add(X, ss[2], ching(), .5); add(X, ss[3] + .2, thud(), .7)
for i in (3, 8, 12, 16, 20, 23, 26): add(X, ss[i] + .1, ching(), .45); add(X, ss[i] + .1, popf(), .4)
for k in np.arange(ss[6] + .1, ss[7] - .1, .2): add(X, k, click(), .3)
add(X, ss[6] + 1.8, thud(), .8); add(X, ss[7], sweep(.7, 400, 5000, .7), .5); add(X, ss[8], boom(.4, .8), .55)
add(X, ss[10] + .3, sweep(.8, 2000, 6000, .8), .3)
for j in range(5): add(X, ss[11] + .3 + j * .15, popf(), .4)
for y in range(2, 14): add(X, ss[14] + .4 + y * .09, tick(), .35)
add(X, ss[15] + .1, sweep(1.0, 500, 4000, 1.0), .35)
for j in range(3): add(X, ss[17] + .3 + j * .5, popf(), .5)
add(X, ss[18] + .1, thud(), .6)
for j in range(8): add(X, ss[19] + .3 + j * .12, popf(), .45)
add(X, ss[21] + .2, sweep(1.2, 3000, 400, 1.2), .45)
for d in (.9, 1.8, 2.7): add(X, ss[22] + d, thud(), .8)
add(X, ss[24] + .4, thud(), .6)
for n in range(3): add(X, ss[25] + .4 + n * 3.0, click(), .7); add(X, ss[25] + .4 + n * 3.0, popf(), .35)
for k in np.arange(ss[27] + .1, ss[28] - .2, .11): add(X, k, tick(), .12)
add(X, ss[28] + .8, sweep(3.5, 200, 2500, 3.5), .35); add(X, ss[29] + .1, boom(.4, .8), .6); add(X, ss[29] + .2, ching(), .4)
for j in range(3): add(X, ss[30] + .2 + j * .15, popf(), .6)
add(X, ss[31], ching(), .5); add(X, ss[32] + .2, ching(), .6)
for j in range(8): add(X, ss[32] + .2 + R.random() * .8, popf(), .3)
V = np.zeros(N); w = wave.open(os.path.join(here, 'voice', 'v0.wav')); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
assert w.getframerate() == SR, (w.getframerate(), SR)
V[:len(a[:N])] += a[:N]
G.update(M=M, X=X, V=V, wave=wave, B=B)
tail = src[src.index("def wr(name, x):"):].replace("print('mix ok', round(T, 2), 's')", "print('mix ok', round(T, 2))")
exec(tail, G)
