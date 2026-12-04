# Music + SFX + voice for 34-bir-soniya. python3 audio.py -> build/mix.wav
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
    sec = 0 if t < ss[1] else 1 if t < ss[10] else 2
    if sec and (pos in (0, 4) or (sec == 2 and pos == 3)): add(M, t, kick(.5))
    if sec >= 1 and pos in (2, 6): add(M, t, clap(), .2)
    add(M, t, hat(pos % 2 == 1), .28, .3)
    add(M, t, bass(root - 12, E8 * 1.2), .55)
    add(M, t, pluck(tri[pos % 3] + (12 if pos in (3, 7) else 0), .25), .42, -.3 if pos % 2 else .3)
    if pos == 0: add(M, t, pad(tri, BAR), .6)
X = np.zeros((N, 2))
for k in np.arange(0.6, ss[1] - .3, .5): add(X, k, tick(), .55)
add(X, ss[1], boom(.6, .8), .9)
for i in range(4): add(X, ss[1] + .15 + i * .12, popf(), .6)
for k in (sub['osiyo'], sub['afrika'], sub['amerika']): add(X, k, sweep(.3, 700, 5000, .3), .5); add(X, k + .3, popf(), .5)
add(X, ss[3], thud(), .6)
for k, n in ((ss[4], 14), (sub['sms'], 12), (sub['tvit'], 10)):
    add(X, k, sweep(.25, 900, 7000, .25), .45)
    for i in range(n): add(X, k + .2 + i * .05, click(), .3, (i % 2) * .6 - .3)
add(X, ss[5], ching(), .55)
for i in range(6, 10):
    add(X, ss[i], sweep(.25, 800, 6000, .25), .5)
    for j in range(10): add(X, ss[i] + .15 + j * .08, popf(), .28, (j % 2) * .8 - .4)
add(X, ss[10], boom(.8, .8), 1)
for k in np.arange(ss[10] + .1, ss[11] - .2, 1 / 2.2): add(X, k, thud(), .35)
add(X, ss[11], sweep(.5, 300, 6000, .5), .6)
for i in range(7): add(X, ss[11] + .2 + i * (ss[12] - ss[11] - .6) / 7, ching(), .25)
add(X, ss[12], sweep(.9, 2000, 200, .9), .6); add(X, ss[13], boom(.9, .9), 1.1); add(X, ss[13] + .3, thud(), .8)
add(X, ss[14] + 1, boom(.4, .8), .9); add(X, ss[14] + 1, thud(), 1)
add(X, ss[15], thud(), .6)
for j in range(12): add(X, ss[15] + .15 + j * .06, popf(), .25)
add(X, ss[16], sweep(.8, 200, 1500, .8), .6); add(X, ss[17], ching(), .5)
for j in range(10): add(X, ss[17] + .5 + j * .09, popf(), .35)
for k in (ss[18], sub['amazon']): add(X, k, ching(), .7)
for j in range(16): add(X, ss[18] + .2 + j * .05, click(), .3)
add(X, ss[20], sweep(.3, 900, 7000, .3), .5)
for j in range(20): add(X, ss[20] + .1 + j * .05, popf(), .3, (j % 2) * .8 - .4)
add(X, ss[21], boom(.6, .8), .9); add(X, ss[21] + .2, popf(), .9); add(X, ss[22], sweep(.4, 600, 8000, .4), .7)
V = np.zeros(N); w = wave.open(os.path.join(here, 'voice', 'v0.wav')); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
assert w.getframerate() == SR, (w.getframerate(), SR)
V[:len(a[:N])] += a[:N]
G.update(M=M, X=X, V=V, wave=wave, B=B)
tail = src[src.index("def wr(name, x):"):].replace("print('mix ok', round(T, 2), 's')", "print('mix ok', round(T, 2))")
exec(tail, G)
