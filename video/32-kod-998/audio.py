# Music + SFX + voice for 32-kod-998. python3 audio.py -> build/mix.wav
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
sub = {k: float(v) for k, v in re.findall(r'(\w+): ([\d.]+)', re.search(r'sub: \{([^}]+)\}', cues).group(1))}
for k in np.arange(0.1, sub['globe'], .9): add(X, k, tick(), .5); add(X, k + .12, tick(), .4)
add(X, sub['globe'], boom(.7, .8), 1); add(X, sub['globe'], sweep(.4, 600, 6000, .4), .6)
for i in range(14): add(X, sub['globe'] + i * .05, popf(), .25, (i % 2) * .8 - .4)
add(X, ss[1], thud(), .6); add(X, ss[2], ching(), .5)
for k in np.arange(ss[3] + .1, ss[3] + 1.5, .06): add(X, k, tick(), .22)
add(X, ss[3] + 1.5, boom(.5, .8), .8); add(X, ss[4], sweep(.8, 300, 3000, .8), .5)
add(X, ss[5], boom(.6, .8), .9)
for i in range(9): add(X, ss[5] + .3 + i * .08, popf(), .3)
add(X, ss[6], thud(), .8); add(X, ss[6], ching(), .4)
for k in (ss[7], sub['z34'], sub['z7'], sub['z9']): add(X, k, popf(), .7); add(X, k - .15, sweep(.25, 800, 7000, .3), .6)
add(X, ss[8], boom(.7, .8), 1); add(X, sub['plus7'], thud(), 1)
add(X, ss[9], sweep(.4, 2000, 300, .4), .7)
for i in range(15): add(X, ss[9] + .2 + i * .1, click(), .4, (i % 2) * .6 - .3)
add(X, sub['ukr'], ching(), .4); add(X, sub['osiyo'], ching(), .5); add(X, sub['n99'], popf(), .6)
for i in range(11, 17): add(X, ss[i], popf(), .7); add(X, ss[i] - .1, sweep(.2, 900, 6000, .2), .5)
add(X, ss[11], ching(), .6)
add(X, ss[17], boom(.5, .8), .8); add(X, ss[18], thud(), .9)
for k in (ss[19] + .1, ss[19] + .3, ss[19] + .5, ss[19] + .7, sub['n71'] + .05, sub['n71'] + .25): add(X, k, click(), .8)
add(X, sub['n71'] + .3, ching(), .5); add(X, ss[21], popf(), .6); add(X, ss[22], boom(.5, .8), .8)
for k in np.arange(ss[22] + .2, TOT, .9): add(X, k, tick(), .5); add(X, k + .12, tick(), .4)
V = np.zeros(N); w = wave.open(os.path.join(here, 'voice', 'v0.wav')); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
assert w.getframerate() == SR, (w.getframerate(), SR)
V[:len(a[:N])] += a[:N]
G.update(M=M, X=X, V=V, wave=wave, B=B)
tail = src[src.index("def wr(name, x):"):].replace("print('mix ok', round(T, 2), 's')", "print('mix ok', round(T, 2))")
exec(tail, G)
