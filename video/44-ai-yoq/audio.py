# Music + SFX + voice for 44-ai-yoq. python3 audio.py -> build/mix.wav
import json, os, re, wave, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(here, 'build'); os.makedirs(B, exist_ok=True)
src = open(os.path.join(here, '../29-tanlov/audio.py')).read(); head = src[:src.index("vo = C['vo']")]
G = {'__file__': os.path.join(here, '../29-tanlov/audio.py')}; exec(head, G)
SR = G['SR']; TOT = json.load(open(os.path.join(here, 'timeline.json')))['total']; T = TOT + .2; N = int(T * SR); G['N'] = N; G['T'] = T
g = G.__getitem__; add = g('add')
kick, clap, hat, pluck, bass, pad, sweep, boom, ching, popf, tick, thud, click = [g(k) for k in 'kick clap hat pluck bass pad noise_sweep boom ching pop tick thud click'.split()]
cues = open(os.path.join(here, 'cues.js')).read(); ss = [float(x) for x in re.search(r'ss: \[([^\]]+)\]', cues, re.S).group(1).replace('\n', ' ').split(',')]
sub = {k: float(v) for k, v in re.findall(r'(\w+): ([\d.]+)', re.search(r'sub: \{([^}]+)\}', cues).group(1))}
BPM = 112; E8 = 60 / BPM / 2; BAR = E8 * 8
step_, slide_, clink_, rumble_, hiss_ = [g(k) for k in 'step slide clink rumble hiss'.split()]
LOOP = TOT - .7; OFF = sub['off']
def beep(f, d=.09, dec=14): n = int(d * SR); t = np.arange(n) / SR; return np.sign(np.sin(2 * np.pi * f * t)) * np.exp(-t * dec) * .18
def sine(f, d=.3, dec=6): n = int(d * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * f * t) * np.exp(-t * dec) * .5
def pdown(d=.7): n = int(d * SR); t = np.arange(n) / SR; f = 900 * np.exp(-t * 5) + 40; ph = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(ph) + .3 * np.sign(np.sin(ph))) * (1 - t / d) * .35
M = np.zeros((N, 2)); CH = [(45, [57, 60, 64]), (41, [53, 57, 60]), (48, [60, 64, 67]), (43, [55, 59, 62])]
for b_ in range(int(T / E8) + 1):
    t = b_ * E8; pos = b_ % 8; root, tri = CH[int(t // BAR) % 4]
    if t > TOT - .3: break
    if OFF - .02 <= t < OFF + BAR / 2: continue
    off = OFF <= t < ss[10] and not (ss[2] <= t < ss[3])
    big = t >= ss[12] or t >= ss[10] and t < ss[12]
    g_ = .55 if off else 1.0
    if pos in (0, 4) or (big and pos == 3): add(M, t, kick(.48 if big else .4), g_)
    if not off and pos in (2, 6): add(M, t, clap(), .2)
    add(M, t, hat(pos % 2 == 1), (.14 if off else .26), .3)
    add(M, t, bass(root - 12, E8 * 1.2), .5 * g_)
    if not off or pos in (0, 3, 6): add(M, t, pluck(tri[pos % 3] + (12 if pos in (3, 7) else 0), .25), (.22 if off else .36), -.3 if pos % 2 else .3)
    if pos == 0: add(M, t, pad(tri, BAR), .5 if off else .6)
X = np.zeros((N, 2))
add(X, 0.05, thud(), .5); add(X, .1, hiss_(1.6), .05)
add(X, OFF - .27, click(), .7); add(X, OFF - .25, thud(), .4); add(X, OFF, pdown(.8), .9); add(X, OFF, boom(.5, 1.0), .7)
for j in range(4): add(X, OFF + .08 * j, click(), .2, (j - 1.5) * .3)
add(X, ss[1] - .05, hiss_(1.0), .35); add(X, ss[1] + .4, hiss_(.4), .2); add(X, ss[1] + .9, beep(180, .25, 4), .5)
add(X, ss[2] - .2, sweep(.4, 600, 6000, .4), .4)
for j in range(16): add(X, ss[2] + .2 + j * .2, slide_(), .18, -.5 if j % 2 else .5); add(X, ss[2] + .3 + j * .2, popf(), .12)
add(X, ss[3] - .2, sweep(.4, 600, 6000, .4), .4)
for j in range(6): add(X, ss[3] + .4 + j * .45, slide_(), .12, (j % 3 - 1) * .4)
J = sub['jam']; add(X, J - .4, rumble_(1.2), .4)
for j, (f, pn) in enumerate([(440, -.5), (523, .5), (392, -.2), (466, .3), (440, .6), (349, -.6)]): add(X, J + .1 + j * .32, beep(f, .22, 3), .45, pn); add(X, J + .2 + j * .32, beep(f * 1.26, .18, 3), .3, pn)
add(X, ss[4] - .2, sweep(.4, 6000, 500, .4), .4)
import random; rr = random.Random(44)
for i in range(70):
    ts = rr.random() * 4.6
    if i % 3 == 0: add(X, ss[4] + .1 + ts + .7, popf(), .16, rr.uniform(-.6, .6))
    if i % 7 == 0: add(X, ss[4] + .1 + ts + .7, tick(), .2, rr.uniform(-.6, .6))
add(X, ss[5] + .05, ching(), .55); add(X, ss[5] + .1, sweep(.5, 300, 3000, .5), .3)
add(X, ss[5] + 2.4, thud(), .9); add(X, ss[5] + 2.4, boom(.5, 1.0), .6); add(X, ss[5] + 2.42, clink_(), .5); add(X, ss[5] + 2.5, clink_(), .4, .4)
add(X, ss[6] - .2, sweep(.4, 600, 6000, .4), .4)
for k in np.arange(ss[6] + .1, ss[6] + 2.4, .28): add(X, k, step_(.5), .3)
C_ = sub['card']; add(X, C_ + .05, sweep(.4, 3000, 300, .4), .3); add(X, C_ + .45, thud(), 1.0); add(X, C_ + .45, clink_(), .6); add(X, C_ + .5, boom(.4, .8), .5)
for j in range(6): add(X, C_ + .6 + j * .27, beep(880 if j % 2 == 0 else 660, .24, 2), .32)
add(X, ss[7] - .2, sweep(.4, 600, 6000, .4), .4)
for k in np.arange(ss[7] + .1, sub['jim'] - .2, .09): add(X, k + (k * 37 % 1) * .03, click(), .12)
for j in range(14): add(X, ss[7] + .1 + j * .14, tick(), .18)
add(X, sub['jim'], beep(220, .4, 3), .6); add(X, sub['jim'] + .02, thud(), .6)
for j in range(4): add(X, ss[8] + j * .12, popf(), .4, (j - 1.5) * .4)
for j in range(4): add(X, ss[8] + .2 + j * .1, thud(), .25)
add(X, ss[9] - .2, sweep(.4, 600, 6000, .4), .35)
for ts in (ss[9] + .15, sub['g2'] + .1, sub['g3'] + .4): add(X, ts, pdown(.4), .6); add(X, ts + .05, thud(), .45)
add(X, sub['g4'], boom(.4, .7), .4)
add(X, ss[10] - .25, sweep(.6, 200, 5000, .6), .5); add(X, ss[10] + .05, ching(), .55); add(X, ss[10] + .05, boom(.4, .8), .45)
for j in range(5): add(X, ss[10] + .4 + j * .3, slide_(), .12, (j % 2 - .5) * .8)
add(X, ss[11] - .2, sweep(.4, 600, 6000, .4), .35)
for k in np.arange(ss[11] + .3, ss[11] + 2.9, .22): add(X, k, hiss_(.12), .25)
add(X, ss[12] - .2, sweep(.5, 600, 6000, .5), .4)
for q in range(2): add(X, ss[12] + .8 + q * .15, popf(), .55, (q - .5) * .6)
add(X, ss[13] + .1, ching(), .45)
add(X, ss[14] + .05, boom(.4, .9), .6); add(X, ss[14] + .1, ching(), .7); add(X, ss[14] + .12, popf(), .4)
add(X, ss[15] - .2, sweep(.5, 300, 6000, .5), .45); add(X, ss[15] + .05, ching(), .5)
add(X, LOOP - .1, sweep(.4, 600, 6000, .4), .4)
V = np.zeros(N); w = wave.open(os.path.join(here, 'voice', 'v0.wav')); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
assert w.getframerate() == SR, (w.getframerate(), SR)
V[:len(a[:N])] += a[:N]
G.update(M=M, X=X, V=V, wave=wave, B=B)
tail = src[src.index("def wr(name, x):"):].replace("print('mix ok', round(T, 2), 's')", "print('mix ok', round(T, 2))")
exec(tail, G)
