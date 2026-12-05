# Music + SFX + voice for 41-mask. python3 audio.py -> build/mix.wav
import json, os, re, wave, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(here, 'build'); os.makedirs(B, exist_ok=True)
src = open(os.path.join(here, '../29-tanlov/audio.py')).read(); head = src[:src.index("vo = C['vo']")]
G = {'__file__': os.path.join(here, '../29-tanlov/audio.py')}; exec(head, G)
SR = G['SR']; TOT = json.load(open(os.path.join(here, 'timeline.json')))['total']; T = TOT + .2; N = int(T * SR); G['N'] = N; G['T'] = T
g = G.__getitem__; add = g('add')
kick, clap, hat, pluck, bass, pad, sweep, boom, ching, popf, tick, thud, click = [g(k) for k in 'kick clap hat pluck bass pad noise_sweep boom ching pop tick thud click'.split()]
cues = open(os.path.join(here, 'cues.js')).read(); ss = [float(x) for x in re.search(r'ss: \[([^\]]+)\]', cues, re.S).group(1).replace('\n', ' ').split(',')]
sub = {k: float(v) for k, v in re.findall(r'(\w+): ([\d.]+)', re.search(r'sub: \{([^}]+)\}', cues).group(1))}
BPM = 110; E8 = 60 / BPM / 2; BAR = E8 * 8
step_, slide_, clink_, rumble_, hiss_ = [g(k) for k in 'step slide clink rumble hiss'.split()]
UKA = 25.9; TE = [ss[10] + .35 + j * 1.15 for j in range(3)]; LIFT = ss[12] + 1.15; LOOP = TOT - .7
def beep(f, d=.09): n = int(d * SR); t = np.arange(n) / SR; return np.sign(np.sin(2 * np.pi * f * t)) * np.exp(-t * 14) * .18
M = np.zeros((N, 2)); CH = [(48, [60, 64, 67]), (43, [55, 59, 62]), (45, [57, 60, 64]), (41, [53, 57, 60])]
for b in range(int(T / E8) + 1):
    t = b * E8; pos = b % 8; root, tri = CH[int(t // BAR) % 4]
    if t > TOT - .3: break
    if ss[12] - .05 <= t < LIFT - .02: continue
    sec = 1 if t < ss[9] else 2 if t < ss[10] else 1 if t < ss[12] else 2
    if pos in (0, 4) or (sec == 2 and pos == 3): add(M, t, kick(.5 if sec == 2 else .38))
    if sec == 2 and pos in (2, 6): add(M, t, clap(), .2)
    add(M, t, hat(pos % 2 == 1), .22 if sec == 1 else .28, .3)
    add(M, t, bass(root - 12, E8 * 1.2), .5)
    add(M, t, pluck(tri[pos % 3] + (12 if pos in (3, 7) else 0), .25), .3 if sec == 1 else .38, -.3 if pos % 2 else .3)
    if pos == 0: add(M, t, pad(tri, BAR), .55)
X = np.zeros((N, 2))
for t0, full in ((0.1, True), (LOOP, False)):
    add(X, max(0, t0 - .05), thud(), .6)
    for k in range(1, 8):
        h = t0 + .15 + 3.2 * k / 7
        if full or h < TOT: add(X, h, thud(), .28); add(X, h + .01, click(), .25)
add(X, ss[1] - .2, sweep(.4, 600, 6000, .4), .4)
n0 = 0
for i in range(int(2.1 * 100)):
    t = ss[1] + .1 + i / 100; n = round((1 - (1 - min(1, i / 100 / 2.0)) ** 3) * 28)
    if n > n0 and n % 2 == 0: add(X, t, clink_(), .22, (n % 4 - 1.5) * .2)
    n0 = n
add(X, ss[1] + 2.1 + .5 * .364, ching(), .55); add(X, ss[1] + 2.2, popf(), .35)
add(X, ss[2] - .15, sweep(.4, 5000, 400, .4), .4); add(X, ss[2] + .05 + .8 * .364, thud(), .85); add(X, ss[2] + .05 + .8 * .364, boom(.4, .7), .45); add(X, ss[2] + .05 + .8 * .727, thud(), .35)
add(X, ss[3] - .2, sweep(.4, 600, 6000, .4), .4)
for j, f in enumerate([523, 659, 784, 1046, 784, 1046, 1318]): add(X, ss[3] + .2 + j * .11, beep(f), .5)
for j in range(5): add(X, ss[3] + 1.6 + j * .32, popf(), .45, (j - 2) * .2); add(X, ss[3] + 1.6 + j * .32 + .05, beep(1046 + j * 130, .06), .3)
add(X, ss[3] + 1.55 + 1.7, ching(), .6)
add(X, ss[4] - .1, sweep(1.1, 300, 3000, 1.1), .4); add(X, ss[4] + 1.1, thud(), .6)
add(X, ss[4] + .3, hiss_(3.5), .12); add(X, ss[4] + 1.5, hiss_(1.2), .18)
add(X, ss[5] - .2, sweep(.4, 600, 6000, .4), .4)
for k in np.arange(ss[5] + 1.8, ss[5] + 3.6, .125): add(X, k, tick(), .25)
for k in np.arange(ss[5] + 1.65, ss[5] + 3.8, .29): add(X, k, step_(.6), .3)
add(X, UKA - .2, sweep(.4, 600, 6000, .4), .4); add(X, UKA + .15, popf(), .45)
for k in np.arange(UKA + .6, UKA + 2.4, .085): add(X, k + (k * 37 % 1) * .03, click(), .14)
add(X, ss[6] + .05, boom(.4, 1.2), .35)
add(X, ss[7] - .2, sweep(.4, 600, 6000, .4), .4); add(X, ss[7] + .05 + .7 * .364, thud(), .8); add(X, ss[7] + .15 + 2.2, ching(), .65)
for j in range(6): add(X, ss[7] + .9 + j * .16, popf(), .25)
add(X, ss[8] + .05 + .7 * .364, thud(), .8); add(X, ss[8] + .15 + 2.0, ching(), .7); add(X, ss[8] + .15 + 2.05, ching(), .4)
for j in range(8): add(X, ss[8] + .8 + j * .14, popf(), .25)
add(X, ss[9] - .2, sweep(.4, 600, 6000, .4), .45)
for j in range(12): t = ss[9] + 1.0 + j * .2; add(X, t, slide_(), .25, -.4 if j % 2 else .4); add(X, t + .55, popf(), .3, -.5 if j % 2 else .5)
add(X, ss[10] - .2, sweep(.5, 6000, 300, .5), .4)
for te in TE: add(X, te - .9, sweep(.9, 150, 1500, .9), .4); add(X, te - .9, rumble_(.9), .35); add(X, te, boom(1.0, 1.6), .95); add(X, te, thud(), .7)
add(X, ss[11] - .1, sweep(.4, 600, 6000, .4), .3); add(X, ss[11] + .35 + .18, thud(), .85); add(X, ss[11] + .35 + .2, boom(.45, .8), .6)
add(X, ss[12] - .05, sweep(1.2, 80, 3000, 1.2), .5); add(X, ss[12] + .05, rumble_(1.1), .4)
add(X, LIFT, boom(1.0, 2.2), 1.0); add(X, LIFT, rumble_(3.0), .6); add(X, LIFT + .02, ching(), .4)
add(X, ss[13] - .1, sweep(.5, 600, 6000, .5), .35)
for q in range(5): add(X, ss[13] + .8 + q * .12, popf(), .5)
add(X, ss[14] + .1, ching(), .45)
add(X, ss[15] + .05, boom(.4, .8), .55); add(X, ss[15] + .1, ching(), .65)
for j in range(5): add(X, ss[15] + .1 + j * .06, popf(), .25)
add(X, LOOP - .05, sweep(.5, 600, 6000, .5), .4)
V = np.zeros(N); w = wave.open(os.path.join(here, 'voice', 'v0.wav')); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
assert w.getframerate() == SR, (w.getframerate(), SR)
V[:len(a[:N])] += a[:N]
G.update(M=M, X=X, V=V, wave=wave, B=B)
tail = src[src.index("def wr(name, x):"):].replace("print('mix ok', round(T, 2), 's')", "print('mix ok', round(T, 2))")
exec(tail, G)
