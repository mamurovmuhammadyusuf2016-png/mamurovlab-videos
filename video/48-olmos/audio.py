# Music + SFX (+ optional voice) for 48-olmos. python3 audio.py -> build/mix.wav
import json, os, re, wave, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(here, 'build'); os.makedirs(B, exist_ok=True)
# reuse the shared synth engine (SR, add, instruments) from 29-tanlov, minus its voice config
src = open(os.path.join(here, '../29-tanlov/audio.py')).read(); head = src[:src.index("vo = C['vo']")]
G = {'__file__': os.path.join(here, '../29-tanlov/audio.py')}; exec(head, G)
SR = G['SR']; TOT = json.load(open(os.path.join(here, 'timeline.json')))['total']; T = TOT + .2; N = int(T * SR); G['N'] = N; G['T'] = T
g = G.__getitem__; add = g('add')
kick, clap, hat, pluck, bass, pad, sweep, boom, ching = [g(k) for k in 'kick clap hat pluck bass pad noise_sweep boom ching'.split()]
pop, tick, thud, click, hiss, slide, clink, rumble, bell, squeal = [g(k) for k in 'pop tick thud click hiss slide clink rumble bellshop squeal'.split()]
cues = open(os.path.join(here, 'cues.js')).read()
ss = [float(x) for x in re.search(r'ss: \[([^\]]+)\]', cues, re.S).group(1).replace('\n', ' ').split(',')]
sub = {k: float(v) for k, v in re.findall(r'(\w+): ([\d.]+)', re.search(r'sub: \{([^}]+)\}', cues, re.S).group(1))}
LOOP = sub['loop']

def pdown(d=.7, f0=900):  # falling pitch (crash/impact)
    n = int(d * SR); t = np.arange(n) / SR; f = f0 * np.exp(-t * 5) + 40
    ph = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(ph) + .3 * np.sign(np.sin(ph))) * (1 - t / d) * .35
def shimmer(f=2200, d=.6):  # diamond chime up-sparkle
    n = int(d * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * k * t) / k for k in (1, 2, 3)) * np.exp(-t * 6)
    return s * .18

# ---------- MUSIC: dark luxury trap, 128 BPM ----------
BPM = 128; E8 = 60 / BPM / 2; BAR = E8 * 8
CH = [(45, [57, 60, 64]), (41, [53, 57, 60]), (43, [55, 59, 62]), (48, [60, 64, 67])]
M = np.zeros((N, 2))
for b_ in range(int(T / E8) + 1):
    t = b_ * E8; pos = b_ % 8; bar = int(t // BAR); root, tri = CH[bar % 4]
    if t > TOT - .15: break
    inten = 1.0
    if t < ss[1] - .1: inten = .72          # hook lighter
    if t >= ss[7]: inten = .74              # question airy
    heavy = ss[5] <= t < ss[7]             # crash..loss heavier
    if pos in (0, 4) or (heavy and pos == 6): add(M, t, kick(.52 if heavy else .42), inten)
    if pos in (2, 6): add(M, t, clap(), .2 * inten)
    add(M, t, hat(pos % 2 == 1), .19 * inten, .3)
    add(M, t, bass(root - 12, E8 * 1.3), .52 * inten)
    if pos in (0, 3, 6): add(M, t, pluck(tri[pos % 3] + (12 if pos == 3 else 0), .3), .3 * inten, -.3 if pos % 2 else .3)
    if pos == 0: add(M, t, pad(tri, BAR), .55 * inten)
    if pos in (0, 4) and not heavy: add(M, t, bell(), .16 * inten, .2)   # diamond chime

# ---------- SFX ----------
X = np.zeros((N, 2))
def whoosh(t): add(X, t - .2, sweep(.42, 600, 6000, .4), .4)
# S0 hook
add(X, .05, thud(), .5); add(X, .08, shimmer(2600, .8), .5)
add(X, sub['bang'], boom(.5, 1.0), .8); add(X, sub['bang'], thud(), .5); add(X, sub['bang'] + .03, ching(), .6)
add(X, sub['cmp'], click(), .5); add(X, sub['cmp'] + .02, thud(), .3)
# S1 identical / -80%
whoosh(ss[1]); add(X, sub['lab'], ching(), .5); add(X, sub['lab'] + .02, shimmer(1900, .5), .35)
add(X, sub['disc'], boom(.5, .9), .7); add(X, sub['disc'], thud(), .6); add(X, sub['disc'] + .03, pdown(.45, 700), .5)
# S2 1947 / slogan
whoosh(ss[2]); add(X, ss[2] + .2, boom(.45, .8), .55); add(X, ss[2] + .22, thud(), .4)
add(X, sub['slogan'], ching(), .6); add(X, sub['slogan'] + .02, bell(), .5, .2); add(X, sub['slogan'] + .04, shimmer(2400, .7), .4)
# S3 ring / strike
whoosh(ss[3]); add(X, ss[3] + .25, ching(), .45); add(X, ss[3] + .27, shimmer(2000, .5), .3)
add(X, sub['rule'], squeal(.22), .5); add(X, sub['rule'] + .05, thud(), .6); add(X, sub['rule'] + .05, clink(), .4, .3)
# S4 counter to 90%
whoosh(ss[4])
for k in np.arange(ss[4] + .3, ss[4] + 1.9, .11): add(X, k, tick(), .22, ((k * 53) % 1 - .5) * .5)
add(X, ss[4] + 1.95, boom(.4, .8), .55); add(X, ss[4] + 1.97, ching(), .5)
# S5 crash
whoosh(ss[5])
# shatter at crack
for j in range(6): add(X, sub['crack'] + j * .04, clink(), .3, (j % 3 - 1) * .5)
add(X, sub['crack'], hiss(.5), .3); add(X, sub['crack'] + .02, thud(), .5)
# price fall = the drop
add(X, sub['fall'], rumble(1.1), .5); add(X, sub['fall'], pdown(.8, 900), .7); add(X, sub['fall'] + .02, boom(.5, 1.0), .7)
# S6 -6.8 bln
add(X, sub['loss'], boom(.55, 1.2), .95); add(X, sub['loss'], thud(), .7); add(X, sub['loss'] + .02, pdown(.5, 600), .5)
# S7 question + loop
whoosh(ss[7]); add(X, ss[7] + .2, shimmer(2600, .9), .45); add(X, ss[7] + .25, ching(), .45)
add(X, LOOP - .25, sweep(.5, 300, 6000, .5), .5); add(X, LOOP, boom(.4, .7), .55); add(X, LOOP + .02, shimmer(3000, .8), .5)

# ---------- VOICE (optional until TTS is available) ----------
V = np.zeros(N)
vp = os.path.join(here, 'voice', 'v0.wav')
if os.path.exists(vp):
    w = wave.open(vp); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
    assert w.getframerate() == SR, (w.getframerate(), SR); V[:len(a[:N])] += a[:N]
    print('voice: loaded', round(len(a) / SR, 2), 's')
else:
    print('voice: NONE (music+sfx only) — add voice/v0.wav and re-run')

G.update(M=M, X=X, V=V, wave=wave, B=B)
tail = src[src.index("def wr(name, x):"):]
exec(tail, G)
