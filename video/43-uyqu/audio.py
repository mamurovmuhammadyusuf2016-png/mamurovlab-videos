# Music + SFX + voice for 43-uyqu. python3 audio.py -> build/mix.wav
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
clink_, rumble_, hiss_ = [g(k) for k in 'clink rumble hiss'.split()]
sub = {k: float(v) for k, v in re.findall(r'(\w+): ([\d.]+)', re.search(r'sub: \{([^}]+)\}', cues).group(1))}
LOOP = TOT - .7; CHG = [ss[2], ss[4], ss[7], ss[9], ss[11], LOOP]
def ring(d=1.0):
    n = int(d * SR); t = np.arange(n) / SR; f = np.where((t * 22) % 1 < .5, 2300, 2650); s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .5 + np.sin(2 * np.pi * np.cumsum(f) / SR) * .5
    return s * (.55 + .45 * (np.sin(2 * np.pi * 22 * t) > 0)) * np.minimum(1, t * 40) * np.minimum(1, (d - t) * 12) * .22
def blip(f, d=.07): n = int(d * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * f * t) * np.exp(-t * 40) * .4
M = np.zeros((N, 2)); CH = [(45, [57, 60, 64]), (41, [53, 57, 60]), (48, [55, 60, 64]), (43, [55, 59, 62])]
for b in range(int(T / E8) + 1):
    t = b * E8; pos = b % 8; root, tri = CH[int(t // BAR) % 4]
    if t > TOT - .3: break
    sec = 1 if t < ss[7] else 2 if t < ss[9] else 1
    if pos in (0, 4) or (sec == 2 and pos == 3): add(M, t, kick(.42 if sec == 2 else .34))
    if sec == 2 and pos in (2, 6): add(M, t, clap(), .16)
    add(M, t, hat(pos % 2 == 1), .18, .3)
    add(M, t, bass(root - 12, E8 * 1.2), .45)
    add(M, t, pluck(tri[pos % 3] + (12 if pos in (3, 7) else 0), .25), .26 if sec == 1 else .34, -.3 if pos % 2 else .3)
    if pos == 0: add(M, t, pad(tri, BAR), .6)
X = np.zeros((N, 2))
add(X, 0.0, ring(4.2), .55); add(X, LOOP, ring(.7), .5)
for k in np.arange(0.1, ss[2], .5): add(X, k, tick(), .3)
add(X, ss[1], thud(), .6); add(X, ss[1] + .02, ring(1.2), .4)
for c in CHG: add(X, c - .2, sweep(.4, 600, 6000, .4), .4)
for k in np.arange(ss[2] + .2, ss[3], .25): add(X, k, blip(880 + 400 * ((k - ss[2]) / (ss[3] - ss[2]))), .25)
add(X, ss[3] + .05, blip(1320), .4); add(X, ss[3] + 1.65, blip(660), .4); add(X, ss[3] + 3.3, blip(1320), .4)
for k in np.arange(ss[4] + .1, sub['strike'], .5): add(X, k, tick(), .3)
add(X, sub['strike'] - 1.1, sweep(1.1, 3000, 200, 1.1), .35)
add(X, sub['strike'], boom(.9, 1.2), .9); add(X, sub['strike'], ring(1.4), .55); add(X, sub['strike'], thud(), .7)
add(X, ss[5], sweep(.45, 200, 4000, .45), .5); add(X, ss[5], boom(.5, .7), .5)
for k in np.arange(ss[5], ss[5] + .45, .05): add(X, k, click(), .3)
add(X, ss[6] + .1, boom(.4, 1.2), .35)
for k in (sub['d6'], sub['d75'], sub['d9']): add(X, k, ching(), .45); add(X, k, popf(), .35)
add(X, ss[8] + .05, sweep(1.6, 300, 5000, 1.6), .3); add(X, ss[8] + 1.6, ching(), .4)
for j in range(3): add(X, ss[9] + .35 + j * .15, popf(), .45)
for k in np.arange(ss[10], ss[11], 1 / 2.2): add(X, k, click(), .3)
add(X, ss[11] + .05, ching(), .7); add(X, ss[11] + .4, popf(), .45); add(X, ss[11] + .1, boom(.4, .8), .4)
V = np.zeros(N); w = wave.open(os.path.join(here, 'voice', 'v0.wav')); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
assert w.getframerate() == SR, (w.getframerate(), SR)
V[:len(a[:N])] += a[:N]
G.update(M=M, X=X, V=V, wave=wave, B=B)
tail = src[src.index("def wr(name, x):"):].replace("print('mix ok', round(T, 2), 's')", "print('mix ok', round(T, 2))")
exec(tail, G)
