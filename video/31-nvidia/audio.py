# Music + SFX + voice for 31-nvidia. python3 audio.py -> build/mix.wav
import json, os, re, wave, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(here, 'build'); os.makedirs(B, exist_ok=True)
src = open(os.path.join(here, '../29-tanlov/audio.py')).read(); head = src[:src.index("vo = C['vo']")]
G = {'__file__': os.path.join(here, '../29-tanlov/audio.py')}; exec(head, G)
SR = G['SR']; TOT = json.load(open(os.path.join(here, 'timeline.json')))['total']; T = TOT + .2; N = int(T * SR); G['N'] = N; G['T'] = T
g = G.__getitem__; add = g('add')
kick, clap, hat, pluck, bass, pad, sweep, boom, ching, popf, tick, thud, click = [g(k) for k in 'kick clap hat pluck bass pad noise_sweep boom ching pop tick thud click'.split()]
cues = open(os.path.join(here, 'cues.js')).read(); ss = [float(x) for x in re.search(r'ss: \[([^\]]+)\]', cues, re.S).group(1).replace('\n', ' ').split(',')]
BPM = 104; E8 = 60 / BPM / 2; BAR = E8 * 8
M = np.zeros((N, 2)); CH = [(45, [57, 60, 64]), (41, [53, 57, 60]), (48, [55, 60, 64]), (43, [55, 59, 62])]
for b in range(int(T / E8) + 1):
    t = b * E8; pos = b % 8; root, tri = CH[int(t // BAR) % 4]
    if t > TOT - .4: break
    sec = 0 if t < ss[6] else 1 if t < ss[14] else 2
    if pos in (0, 4) or (sec and pos == 3): add(M, t, kick(.5))
    if sec >= 1 and pos in (2, 6): add(M, t, clap(), .22)
    add(M, t, hat(pos % 2 == 1), .3, .3)
    add(M, t, bass(root - 12, E8 * 1.2), .6)
    add(M, t, pluck(tri[pos % 3] + (12 if pos in (3, 7) else 0), .25), .45, -.3 if pos % 2 else .3)
    if pos == 0: add(M, t, pad(tri, BAR), .6)
X = np.zeros((N, 2))
shots = [0, 1, 2, 3, 4, 6, 8, 11, 12, 13, 14, 16, 17, 19, 20, 21, 22, 24, 27, 29, 30, 31]
for i in shots[1:]: add(X, ss[i] - .2, sweep(.25, 800, 7000, .3), .8)
add(X, 0.1, boom(.9), 1); add(X, 0.1, ching(), .4)
for k in (0.2, 1.4, 2.5): add(X, k, popf(), .5)
add(X, ss[1] + 1.5, thud(), .7)
for i in range(10): add(X, ss[2] + .2 + i * .12, click(), .5, (i % 2) * .6 - .3)
add(X, ss[2] + 1.5, ching(), .5)
add(X, ss[3] + .4, sweep(.5, 400, 3000, .5), .6)
add(X, ss[4] + .9, thud(), .8)
for k in np.arange(ss[4] + .9, ss[5], .33): add(X, k, tick(), .3)
add(X, ss[5], boom(.6, .8), 1)
add(X, ss[7] + 1.6, sweep(.6, 300, 4000, .6), .6); add(X, ss[7] + 4.8, ching(), .4)
add(X, ss[11], thud(), .7); add(X, ss[12], boom(.5, .8), .9)
for k in np.arange(ss[12] + .2, ss[12] + 2.0, .05): add(X, k, tick(), .18, .2)
add(X, ss[13] + .6, ching(), .5)
for i in (14, 17, 22): add(X, ss[i], boom(.6, .8), 1); add(X, ss[i], ching(), .3)
for k in np.arange(ss[15], ss[16], 1 / 2.2): add(X, k, click(), .6)
add(X, ss[19], thud(), .8)
for k in np.arange(ss[20], ss[21], 1 / 3): add(X, k, popf(), .35, .1)
add(X, ss[21] + .3, ching(), .6)
add(X, ss[23] + 1.5, thud(), .6); add(X, ss[25], popf(), .6)
for k in np.arange(ss[26] + .3, ss[27], .18): add(X, k, tick(), .2, -.2)
for i in range(20): add(X, ss[27] + i * .06, click(), .3)
add(X, ss[29] + .3, thud(), .6); add(X, ss[30], boom(.5, .8), .8)
for i, k in enumerate((ss[30] + 2.6, ss[30] + 3.5, ss[30] + 4.4)): add(X, k, popf(), .6)
add(X, ss[31], ching(), .5); add(X, ss[32], boom(.5, .8), .8)
V = np.zeros(N); w = wave.open(os.path.join(here, 'voice', 'v0.wav')); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
assert w.getframerate() == SR, (w.getframerate(), SR)
V[:len(a[:N])] += a[:N]
G.update(M=M, X=X, V=V, wave=wave, B=B)
tail = src[src.index("def wr(name, x):"):].replace("print('mix ok', round(T, 2), 's')", "print('mix ok', round(T, 2))")
exec(tail, G)
