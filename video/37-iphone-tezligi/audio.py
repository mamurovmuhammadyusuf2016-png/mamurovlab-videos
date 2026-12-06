# Music + SFX + voice for 37-iphone-tezligi. python3 audio.py -> build/mix.wav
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
    sec = 0 if t < ss[2] else 1 if t < ss[12] else 2 if t < ss[26] else 1
    if sec and (pos in (0, 4) or (sec == 2 and pos == 3)): add(M, t, kick(.5))
    if sec >= 1 and pos in (2, 6): add(M, t, clap(), .2)
    add(M, t, hat(pos % 2 == 1), .26, .3)
    add(M, t, bass(root - 12, E8 * 1.2), .5)
    add(M, t, pluck(tri[pos % 3] + (12 if pos in (3, 7) else 0), .25), .38, -.3 if pos % 2 else .3)
    if pos == 0: add(M, t, pad(tri, BAR), .55)
X = np.zeros((N, 2))
# hook race
add(X, 0.1, sweep(1.2, 300, 3000, 1.2), .45)
for k in np.arange(.3, 4.6, .5): add(X, k, tick(), .25)
add(X, 3.9, ching(), .45)
# stage changes (whoosh) + pops
EV = [ss[2], ss[3], sub['oila'] - .15, ss[6], ss[7], ss[8], ss[9], ss[10], ss[11], ss[12], ss[13], ss[14], ss[16], ss[17], ss[18], ss[19], ss[22], ss[24], ss[25], ss[26]]
for e in EV: add(X, max(0, e - .2), sweep(.35, 600, 6000, .35), .45)
for j in range(3): add(X, ss[2] + .55 + j * .28, thud(), .6)
for c in (ss[3], ss[12], ss[18]): add(X, c + .5, thud(), .8); add(X, c + .3, ching(), .35)
add(X, ss[4] + 1.1, popf(), .7); add(X, ss[5] + .8, popf(), .7)
add(X, ss[9] + .6, popf(), .6); add(X, sub['kvalkom'] + .7, popf(), .6); add(X, sub['kvalkom'] + 1.9, popf(), .6)
for k in np.arange(ss[11] + .3, ss[11] + 3.5, .09): add(X, k, click(), .18, .3 * np.sin(k * 7))
for j in range(8): add(X, ss[14] + j * .38, popf(), .35, (j % 2) * .6 - .3)
add(X, ss[15] - 1.3, sweep(1.1, 400, 2500, 1.1), .5)
for j in range(10): add(X, ss[15] + j * .2, popf(), .3, (j % 2) * .6 - .3)
add(X, sub['sekin'], boom(.5, .8), .8)
for j in range(4): add(X, ss[16] + j * .9 + .2, popf(), .35); add(X, ss[16] + j * .9 + .7, click(), .3)
add(X, sub['harbir'] + .2, ching(), .5); add(X, sub['oshxona'] + .2, ching(), .5); add(X, ss[16] + .8, ching(), .4)
for j in range(4): add(X, ss[19] + .3 + j * .22, tick(), .5)
add(X, ss[21] + .1, sweep(.6, 500, 7000, .6), .6); add(X, ss[21] + .5, ching(), .4)
for j in range(5): add(X, ss[22] + .1 + j * .15, thud(), .45)
for j in range(4): add(X, ss[23] + .3 + j * .35, ching(), .3)
add(X, ss[24] + 1.0, thud(), .8); add(X, ss[25] + .3, boom(.5, .8), .7); add(X, ss[25] + .9, ching(), .5)
add(X, ss[26] + .2, popf(), .7); add(X, ss[27], ching(), .6)
V = np.zeros(N); w = wave.open(os.path.join(here, 'voice', 'v0.wav')); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
assert w.getframerate() == SR, (w.getframerate(), SR)
V[:len(a[:N])] += a[:N]
G.update(M=M, X=X, V=V, wave=wave, B=B)
tail = src[src.index("def wr(name, x):"):].replace("print('mix ok', round(T, 2), 's')", "print('mix ok', round(T, 2))")
exec(tail, G)
