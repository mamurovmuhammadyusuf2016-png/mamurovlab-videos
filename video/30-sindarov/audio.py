# Music + SFX + voice for 30-sindarov. python3 audio.py -> build/mix.wav
import json, os, subprocess, wave, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(here, 'build'); os.makedirs(B, exist_ok=True)
src = open(os.path.join(here, '../29-tanlov/audio.py')).read(); head = src[:src.index("vo = C['vo']")]
G = {'__file__': os.path.join(here, '../29-tanlov/audio.py')}; exec(head, G)
SR = G['SR']; TOT = json.load(open(os.path.join(here, 'timeline.json')))['total']; T = TOT + .2; N = int(T * SR); G['N'] = N; G['T'] = T
g = G.__getitem__; add = g('add')
kick, clap, hat, pluck, bass, pad, sweep, boom, ching, popf, tick, thud, click = [g(k) for k in 'kick clap hat pluck bass pad noise_sweep boom ching pop tick thud click'.split()]
BPM = 124; E8 = 60 / BPM / 2; BAR = E8 * 8
M = np.zeros((N, 2)); CH = [(45, [57, 60, 64]), (41, [53, 57, 60]), (48, [55, 60, 64]), (43, [55, 59, 62])]
for b in range(int(T / E8) + 1):
    t = b * E8; pos = b % 8; root, tri = CH[int(t // BAR) % 4]
    if t > TOT - .3: break
    if pos in (0, 3, 4, 6): add(M, t, kick(.6))
    if pos in (2, 6): add(M, t, clap(), .3)
    add(M, t, hat(pos % 2 == 1), .4, .3)
    add(M, t, bass(root - 12, E8 * 1.2), .7)
    add(M, t, pluck(tri[pos % 3] + (12 if pos in (3, 7) else 0), .25), .55, -.3 if pos % 2 else .3)
    if pos == 0: add(M, t, pad(tri, BAR), .7)
X = np.zeros((N, 2))
add(X, 0, boom(.9), 1); add(X, 0, ching(), .5)
for k in np.arange(.1, 2.4, .25): add(X, k, ching(), .12, (k * 3) % 2 - 1)
for c in (2.6, 4.7, 6.15, 8.8, 10.55, 12.3, 14.35, 16.6, 18.2, 20.45): add(X, c - .15, sweep(.25, 800, 7000, .3), 1)
add(X, 2.85, boom(.6, .8), 1); add(X, 4.7, thud(), .9); add(X, 4.7, ching(), .3); add(X, 5.95, popf(), .7)
for i in range(4): add(X, 6.3 + i * .22, click(), .6)
add(X, 7.75, boom(.6, .8), 1); add(X, 7.75, ching(), .5); add(X, 8.15, popf(), .4); add(X, 8.3, popf(), .4)
add(X, 8.85, thud(), .7); add(X, 9.4, ching(), .5)
for k in np.arange(10.6, 11.8, .045): add(X, k, tick(), .25, .2)
add(X, 11.8, ching(), .6)
for i in range(8): add(X, 12.35 + i * .07, click(), .5)
add(X, 13.3, popf(), .6); add(X, 14.9, popf(), .6); add(X, 15.3, thud(), .8)
add(X, 16.6, thud(), .7); add(X, 18.3, popf(), .5); add(X, 19.0, popf(), .5); add(X, 19.2, popf(), .5)
add(X, 20.5, boom(.5, .8), 1); add(X, 21.0, popf(), .6)
V = np.zeros(N); w = wave.open(os.path.join(here, 'voice', 'v0.wav')); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
V[:len(a[:N])] += a[:N]
G.update(M=M, X=X, V=V, wave=wave, B=B)
tail = src[src.index("def wr(name, x):"):].replace("print('mix ok', round(T, 2), 's')", "print('mix ok', round(T, 2))")
exec(tail, G)
