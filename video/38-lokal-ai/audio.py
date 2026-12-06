# Music + SFX + voice for 38-lokal-ai. python3 audio.py -> build/mix.wav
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
    sec = 0 if t < ss[2] else 1 if t < ss[9] else 2 if t < ss[19] else 1 if t < ss[27] else 2
    if sec and (pos in (0, 4) or (sec == 2 and pos == 3)): add(M, t, kick(.5))
    if sec >= 1 and pos in (2, 6): add(M, t, clap(), .2)
    add(M, t, hat(pos % 2 == 1), .26, .3)
    add(M, t, bass(root - 12, E8 * 1.2), .5)
    add(M, t, pluck(tri[pos % 3] + (12 if pos in (3, 7) else 0), .25), .38, -.3 if pos % 2 else .3)
    if pos == 0: add(M, t, pad(tri, BAR), .55)
X = np.zeros((N, 2))
add(X, 0.1, sweep(1.0, 300, 3000, 1.0), .45); add(X, 0.7, ching(), .45); add(X, 1.3, popf(), .5)
EV = [ss[2], ss[4], ss[6], ss[9], ss[11], ss[13], ss[15], ss[17], ss[19], ss[24], ss[26], ss[27]]
for e in EV: add(X, max(0, e - .2), sweep(.4, 600, 6000, .4), .45)
for j in range(3): add(X, ss[2] + .3 + j * .5, popf(), .35)
add(X, ss[3] + .9, thud(), .7); add(X, ss[5], boom(.4, .8), .6); add(X, ss[5] + .6, ching(), .4)
for j in range(3): add(X, ss[7] + .4 + j * .35, popf(), .5)
add(X, sub['kuchli'], sweep(.8, 3000, 300, .8), .5); add(X, sub['kuchli'] + .8, thud(), .9)
for k in np.arange(sub['kuchli'] + .9, ss[9] - .2, .25): add(X, k, click(), .25)
for i in (9, 11, 13, 15): add(X, ss[i] + .3, thud(), .5); add(X, ss[i + 1], ching(), .4)
add(X, ss[17] + .5, thud(), .8); add(X, ss[18] + .1, popf(), .5); add(X, ss[18] + .3, popf(), .5); add(X, ss[18] + .5, popf(), .5); add(X, ss[18] + .7, popf(), .5)
for i in range(20, 24): add(X, ss[i], popf(), .7); add(X, ss[i] + .1, ching(), .3)
add(X, ss[24] + .3, sweep(1.1, 400, 3000, 1.1), .4); add(X, ss[25] + .2, ching(), .5)
for j in range(4): add(X, ss[26] + .6 + j * .45, popf(), .35)
add(X, ss[26] + 3.5, click(), .7); add(X, ss[27] + .2, popf(), .7); add(X, ss[28], ching(), .5)
V = np.zeros(N); w = wave.open(os.path.join(here, 'voice', 'v0.wav')); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
assert w.getframerate() == SR, (w.getframerate(), SR)
V[:len(a[:N])] += a[:N]
G.update(M=M, X=X, V=V, wave=wave, B=B)
tail = src[src.index("def wr(name, x):"):].replace("print('mix ok', round(T, 2), 's')", "print('mix ok', round(T, 2))")
exec(tail, G)
