# Music + SFX + voice for 36-aravacha. python3 audio.py -> build/mix.wav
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
    sec = 0 if t < ss[2] else 1 if t < ss[6] else 2
    if sec and (pos in (0, 4) or (sec == 2 and pos == 3)): add(M, t, kick(.5))
    if sec >= 1 and pos in (2, 6): add(M, t, clap(), .2)
    add(M, t, hat(pos % 2 == 1), .28, .3)
    add(M, t, bass(root - 12, E8 * 1.2), .55)
    add(M, t, pluck(tri[pos % 3] + (12 if pos in (3, 7) else 0), .25), .42, -.3 if pos % 2 else .3)
    if pos == 0: add(M, t, pad(tri, BAR), .6)
X = np.zeros((N, 2))
add(X, 0.1, sweep(1.0, 300, 3000, 1.0), .5)
for k in (0.6, 1.4, 2.3): add(X, k, click(), .35)
add(X, ss[1], sweep(.6, 500, 7000, .6), .7); add(X, ss[1] + .5, ching(), .4)
add(X, ss[2], sweep(.5, 6000, 400, .5), .6)
for i in range(14): add(X, ss[2] + .4 + i * .06, popf(), .25, (i % 2) * .8 - .4)
add(X, ss[3] + .4, popf(), .7)
for k in np.arange(ss[4] + .8, ss[4] + 4.2, .35): add(X, k, tick(), .35)
add(X, ss[4] + 3.6, thud(), .7)
add(X, ss[5], sweep(.5, 400, 6000, .5), .7); add(X, ss[5] + .35, boom(.5, .8), .8)
for k in np.arange(ss[6] + .5, ss[6] + 5.6, .07): add(X, k, click(), .22, .3 * np.sin(k * 7))
add(X, ss[6] + 5.6, ching(), .6); add(X, sub['arava'], thud(), .9)
for i in range(30): add(X, sub['kocha'] + i * .05, popf(), .2, (i % 2) * .8 - .4)
add(X, ss[7], sweep(.6, 2000, 300, .6), .6); add(X, ss[7] + .6, thud(), .8)
add(X, ss[8] + .3, popf(), .8); add(X, ss[8] + .3, ching(), .4)
add(X, ss[9], sweep(.5, 600, 6000, .5), .6); add(X, ss[10], boom(.5, .8), .8); add(X, ss[10] + .3, popf(), .7)
add(X, ss[11], ching(), .7); add(X, ss[11], boom(.4, .8), .7)
V = np.zeros(N); w = wave.open(os.path.join(here, 'voice', 'v0.wav')); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
assert w.getframerate() == SR, (w.getframerate(), SR)
V[:len(a[:N])] += a[:N]
G.update(M=M, X=X, V=V, wave=wave, B=B)
tail = src[src.index("def wr(name, x):"):].replace("print('mix ok', round(T, 2), 's')", "print('mix ok', round(T, 2))")
exec(tail, G)
