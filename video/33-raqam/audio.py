# Music + SFX + voice for 33-raqam. python3 audio.py -> build/mix.wav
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
    sec = 0 if t < ss[3] else 1 if t < ss[10] else 2
    if pos in (0, 4) or (sec and pos == 3): add(M, t, kick(.5))
    if sec >= 1 and pos in (2, 6): add(M, t, clap(), .22)
    add(M, t, hat(pos % 2 == 1), .3, .3)
    add(M, t, bass(root - 12, E8 * 1.2), .6)
    add(M, t, pluck(tri[pos % 3] + (12 if pos in (3, 7) else 0), .25), .45, -.3 if pos % 2 else .3)
    if pos == 0: add(M, t, pad(tri, BAR), .6)
X = np.zeros((N, 2))
sub = {k: float(v) for k, v in re.findall(r'(\w+): ([\d.]+)', re.search(r'sub: \{([^}]+)\}', cues).group(1))}
regs = [float(x) for x in re.findall(r"\[([\d.]+), 'uz-", cues)]
for k in np.arange(0.2, ss[1], .5): add(X, k, sweep(.5, 200, 900, .5), .25)
add(X, 0.1, boom(.6, .8), .8); add(X, ss[1] - .3, sweep(.35, 600, 7000, .35), .8); add(X, ss[1], thud(), .9)
add(X, ss[2], ching(), .5)
for k in regs: add(X, k, popf(), .7); add(X, k, click(), .4)
add(X, ss[3], sweep(.3, 900, 6000, .3), .6)
for i in (5, 6, 7, 9, 10, 11, 12): add(X, ss[i] - .2, sweep(.25, 800, 7000, .3), .7)
for i in range(3): add(X, ss[5] + .3 + i, click(), .7)
add(X, ss[5] + 3.5, ching(), .5); add(X, sub['firma'], thud(), .8)
add(X, ss[7] + .6, ching(), .6); add(X, sub['elektro'], popf(), .7); add(X, ss[8], click(), .6); add(X, sub['y2023'], popf(), .7)
for k in (sub['elchi'], sub['bmt'], sub['sariq']): add(X, k, sweep(.3, 3000, 400, .3), .6); add(X, k + .3, thud(), .7)
add(X, ss[11], boom(.7, .8), 1)
for i in range(12): add(X, ss[11] + i * .09, ching(), .15, (i % 2) * .8 - .4)
for k in np.arange(sub['price'] - .3, sub['price'] + 1.3, .05): add(X, k, tick(), .2)
add(X, sub['price'] + 1.3, boom(.6, .8), 1); add(X, sub['price'] + 1.3, ching(), .6)
add(X, ss[12], popf(), .6); add(X, ss[13], boom(.5, .8), .8)
V = np.zeros(N); w = wave.open(os.path.join(here, 'voice', 'v0.wav')); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
assert w.getframerate() == SR, (w.getframerate(), SR)
V[:len(a[:N])] += a[:N]
G.update(M=M, X=X, V=V, wave=wave, B=B)
tail = src[src.index("def wr(name, x):"):].replace("print('mix ok', round(T, 2), 's')", "print('mix ok', round(T, 2))")
exec(tail, G)
