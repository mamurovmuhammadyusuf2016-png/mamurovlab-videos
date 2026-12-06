# Music + SFX + voice for 35-terafab. python3 audio.py -> build/mix.wav
import json, os, re, wave, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(here, 'build'); os.makedirs(B, exist_ok=True)
src = open(os.path.join(here, '../29-tanlov/audio.py')).read(); head = src[:src.index("vo = C['vo']")]
G = {'__file__': os.path.join(here, '../29-tanlov/audio.py')}; exec(head, G)
SR = G['SR']; TOT = json.load(open(os.path.join(here, 'timeline.json')))['total']; T = TOT + .2; N = int(T * SR); G['N'] = N; G['T'] = T
g = G.__getitem__; add = g('add')
kick, clap, hat, pluck, bass, pad, sweep, boom, ching, popf, tick, thud, click = [g(k) for k in 'kick clap hat pluck bass pad noise_sweep boom ching pop tick thud click'.split()]
cues = open(os.path.join(here, 'cues.js')).read(); ss = [float(x) for x in re.search(r'ss: \[([^\]]+)\]', cues, re.S).group(1).replace('\n', ' ').split(',')]
sub = {k: float(v) for k, v in re.findall(r'(\w+): ([\d.]+)', re.search(r'sub: \{([^}]+)\}', cues).group(1))}
BPM = 104; E8 = 60 / BPM / 2; BAR = E8 * 8
M = np.zeros((N, 2)); CH = [(45, [57, 60, 64]), (41, [53, 57, 60]), (48, [55, 60, 64]), (43, [55, 59, 62])]
for b in range(int(T / E8) + 1):
    t = b * E8; pos = b % 8; root, tri = CH[int(t // BAR) % 4]
    if t > TOT - .4: break
    sec = 0 if t < ss[2] else 1 if t < ss[14] else 2
    if sec and (pos in (0, 4) or (sec == 2 and pos == 3)): add(M, t, kick(.5))
    if sec >= 1 and pos in (2, 6): add(M, t, clap(), .2)
    add(M, t, hat(pos % 2 == 1), .28, .3)
    add(M, t, bass(root - 12, E8 * 1.2), .55)
    add(M, t, pluck(tri[pos % 3] + (12 if pos in (3, 7) else 0), .25), .42, -.3 if pos % 2 else .3)
    if pos == 0: add(M, t, pad(tri, BAR), .6)
X = np.zeros((N, 2))
add(X, 0.1, boom(.7, .8), 1); add(X, 0.1, sweep(1.2, 200, 3000, 1.2), .5)
for i in range(10): add(X, .3 + i * .12, click(), .35)
add(X, ss[1] + .9, thud(), .8)
for i in range(2): add(X, ss[2] + .15 + i * .35, popf(), .7)
add(X, ss[3], sweep(.4, 2000, 300, .4), .6); add(X, ss[3] + .9, ching(), .5)
add(X, ss[4], popf(), .7)
for i in range(40): add(X, sub['fields'] + .05 + i * .025, click(), .18, (i % 2) * .6 - .3)
add(X, ss[5], ching(), .6)
for k in np.arange(ss[5] + .3, ss[5] + 2.5, .12): add(X, k, tick(), .3)
add(X, ss[6], thud(), .8); add(X, ss[7], sweep(.4, 600, 6000, .4), .5)
add(X, ss[8], boom(.5, .8), .8); add(X, ss[8] + (ss[9] - ss[8]) * .45, popf(), .6)
add(X, ss[9], sweep(.8, 300, 5000, .8), .6)
for k in np.arange(ss[9] + .2, ss[10] - .3, .07): add(X, k, tick(), .18)
add(X, ss[10], popf(), .6)
for i in range(9): add(X, ss[10] + 1.2 + i * .18, click(), .5)
add(X, ss[10] + (ss[11] - ss[10]) * .6, thud(), 1)
add(X, ss[11] + 1.6, sweep(1.4, 200, 4000, 1.4), .6); add(X, ss[11] + 2.6, boom(.5, .8), .9)
for i in range(50): add(X, ss[12] + .1 + i * .03, popf(), .15, (i % 2) * .8 - .4)
add(X, sub['bitta'], thud(), .8); add(X, ss[13], ching(), .5)
add(X, ss[14], boom(.7, .8), 1); add(X, ss[15] + .2, sweep(1.6, 300, 6000, 1.6), .6)
add(X, ss[16] - .25, sweep(.5, 6000, 200, .5), .8); add(X, ss[16], boom(1.2, .9), 1.1)
add(X, ss[17], thud(), .9); add(X, ss[18], ching(), .5); add(X, sub['quyosh'], sweep(.9, 400, 8000, .9), .5)
add(X, ss[19] + 1.6, popf(), .8)
add(X, ss[20] - .25, sweep(.5, 6000, 200, .5), .8); add(X, ss[20], thud(), 1)
for k in np.arange(ss[21] + .4, ss[21] + 1.6, .05): add(X, k, click(), .2)
add(X, sub['tsmc2'], popf(), .7)
add(X, ss[22] + .2, sweep(2, 3000, 200, 2), .5); add(X, ss[22] + (ss[23] - ss[22]) * .55, thud(), 1)
add(X, ss[23], boom(.6, .8), .9); add(X, ss[24], thud(), .8)
for i in range(4): add(X, ss[25] + .6 + i * .25, click(), .7)
add(X, ss[25] + 2.2, ching(), .6)
V = np.zeros(N); w = wave.open(os.path.join(here, 'voice', 'v0.wav')); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
assert w.getframerate() == SR, (w.getframerate(), SR)
V[:len(a[:N])] += a[:N]
G.update(M=M, X=X, V=V, wave=wave, B=B)
tail = src[src.index("def wr(name, x):"):].replace("print('mix ok', round(T, 2), 's')", "print('mix ok', round(T, 2))")
exec(tail, G)
