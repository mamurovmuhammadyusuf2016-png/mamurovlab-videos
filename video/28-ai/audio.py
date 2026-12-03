# Synthesises music + SFX on the shared timeline and mixes them with the voice.
# Usage: python3 audio.py  -> build/music.wav, build/sfx.wav, build/voice.wav, build/mix.wav
import json, os, subprocess, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(here, 'build'); os.makedirs(B, exist_ok=True)
C = json.load(open(os.path.join(here, 'timeline.json')))
SR = 48000; ST = C['starts']; T = C['total'] + 0.6; N = int(T * SR)
rng = np.random.default_rng(5)
BPM = 120; BEAT = 60 / BPM; E8 = BEAT / 2; BAR = BEAT * 4

def tl(n): return np.arange(n) / SR
def add(buf, t, sig, g=1.0, pan=0.0):
    i = int(round(t * SR));
    if i >= N: return
    if i < 0: sig = sig[-i:]; i = 0
    sig = sig[:N - i]; l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    buf[i:i + len(sig), 0] += sig * g * l * 1.414; buf[i:i + len(sig), 1] += sig * g * r * 1.414
def onepole(x, a):  # simple lowpass, a in (0,1): higher = brighter
    y = np.empty_like(x); s = 0.0
    for k in range(len(x)): s += a * (x[k] - s); y[k] = s
    return y
def hp(x, a): return x - onepole(x, a)
def env(n, att, dec):
    t = tl(n); return np.minimum(1, t / max(att, 1e-4)) * np.exp(-t / dec)
mtof = lambda m: 440 * 2 ** ((m - 69) / 12)

# ---------- instruments ----------
def kick(g=1.0):
    n = int(.35 * SR); t = tl(n); f = 45 + 110 * np.exp(-t * 28)
    ph = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(ph) * np.exp(-t * 9) + 0.3 * rng.standard_normal(n) * np.exp(-t * 250)) * g
def clap():
    n = int(.22 * SR); x = rng.standard_normal(n); e = np.zeros(n)
    for o in (0, .012, .024): i = int(o * SR); e[i:] += np.exp(-tl(n - i) * 38)
    return hp(onepole(x, .5), .08) * e * .5
def hat(open_=False):
    n = int((.16 if open_ else .05) * SR); return onepole(hp(rng.standard_normal(n), .35), .6) * np.exp(-tl(n) * (18 if open_ else 70)) * .2
def pluck(m, dur=.45):
    n = int(dur * SR); t = tl(n); f = mtof(m)
    s = np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 14) + .18 * np.sin(2 * np.pi * 4.02 * f * t) * np.exp(-t * 30)
    return s * env(n, .003, .16) * .32
def bass(m, dur):
    n = int(dur * SR); t = tl(n); f = mtof(m); s = sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, 7))
    return s * env(n, .005, dur * .7) * .32
def pad(ms, dur):
    n = int(dur * SR); t = tl(n); s = np.zeros(n)
    for m in ms:
        for d in (-.12, .12):
            f = mtof(m + d / 1); s += sum(np.sin(2 * np.pi * f * k * t + k) / k ** 1.4 for k in range(1, 5))
    a = np.minimum(1, t / .5) * np.minimum(1, (dur - t) / .6); return s * a * .06
def noise_sweep(dur, f0, f1, g=1.0, up=True):
    n = int(dur * SR); x = rng.standard_normal(n); y = np.zeros(n); s1 = s2 = 0.0
    for k in range(n):
        p = k / n; f = f0 * (f1 / f0) ** p; a = min(.99, 2 * np.pi * f / SR)
        s1 += a * (x[k] - s1); s2 += a * (s1 - s2); y[k] = s1 - s2 * .6
    e = np.sin(np.pi * np.linspace(0, 1, n)) ** (1.5 if up else .8)
    return y * e * g
def boom(g=1.0, dur=1.2):
    n = int(dur * SR); t = tl(n); f = 32 + 70 * np.exp(-t * 7)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.6)
    return (s + onepole(rng.standard_normal(n), .2) * np.exp(-t * 7) * .6) * g
def ching():
    n = int(.9 * SR); t = tl(n); s = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in ((2093, 5), (2637, 6), (3136, 7), (4186, 9)))
    return (s * .22 + hp(rng.standard_normal(n), .4) * np.exp(-t * 90) * .4)
def click(): n = int(.03 * SR); return hp(rng.standard_normal(n), .5) * np.exp(-tl(n) * 220) * .8
def paper(): n = int(.05 * SR); return onepole(hp(rng.standard_normal(n), .15), .35) * np.exp(-tl(n) * 90) * .9  # soft paper rustle
def tick(): n = int(.12 * SR); t = tl(n); return np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 60) * .35 + hp(rng.standard_normal(n), .3) * np.exp(-t * 40) * .25
def pop(): n = int(.12 * SR); t = tl(n); f = 900 * np.exp(-t * 18) + 300; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 30) * .5
def thud(): n = int(.4 * SR); t = tl(n); return np.sin(2 * np.pi * np.cumsum(40 + 60 * np.exp(-t * 20)) / SR) * np.exp(-t * 10)


def glitch(dur=.35):
    n = int(dur * SR); t = tl(n); sq = np.sign(np.sin(2 * np.pi * (220 + 900 * rng.random()) * t))
    gate = (np.floor(t * 40) % 2) * (rng.random(n) > .3)
    return (sq * .5 + rng.standard_normal(n) * .4) * gate * np.exp(-t * 6) * .5
def buzz():
    n = int(.14 * SR); t = tl(n); s = 2 * ((110 * t) % 1) - 1 + 2 * ((113 * t) % 1) - 1
    return onepole(s, .3) * np.exp(-t * 14) * .5
def ding(f=1568):
    n = int(.3 * SR); t = tl(n); return (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * 2 * f * t)) * np.exp(-t * 14) * .3
def zap():
    n = int(.18 * SR); t = tl(n); f = 2400 * np.exp(-t * 25) + 200
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 18) * .35 + hp(rng.standard_normal(n), .5) * np.exp(-t * 60) * .15

VO = C['VO']
cu = lambda s, k: ST[s] + VO + C['s%d' % s][k]
a, b, c, d = ST[1], ST[2], ST[3], ST[4]; TOT = C['total']; LOOP = TOT - .38
# ---------- music ----------
M = np.zeros((N, 2))
CH = [(45, [45, 48, 52]), (41, [41, 45, 48]), (48, [48, 52, 55]), (43, [43, 47, 50])]   # Am F C G
ARP = [0, 1, 2, 1, 2, 0, 1, 2]
BIL = cu(0, 'bil')
for bb in range(int(T / E8) + 1):
    t = bb * E8; bar = int(t // BAR); root, tri = CH[bar % 4]; pos = bb % 8
    if t > LOOP - .02: break
    if BIL - .5 < t < BIL + .45: continue                     # drop before the "bilmaydi" hit
    intro = t < 1.0
    if pos % 2 == 0 and not intro: add(M, t, kick(.95))
    if pos in (2, 6) and not intro: add(M, t, clap(), .45, .1)
    add(M, t + (E8 / 2 if pos % 2 == 0 else 0), hat(pos == 7), .6, -.3)
    add(M, t, bass(root - 12 + (12 if pos in (3, 7) else 0), E8 * .95), .85)
    m = tri[ARP[pos] % 3] + (12 if pos in (4, 5) else 0)
    add(M, t, pluck(m + 24 if t > c else m + 12, .45), .7, .35 if pos % 2 else -.35)
    if pos == 0: add(M, t, pad([x + 12 for x in tri], BAR), .9)
# risers + impacts on scene changes
for tt in (a, b, c, d):
    add(M, tt - .7, noise_sweep(.75, 300, 7000, .25), 1)
    add(M, tt, boom(.7, 1.0))
add(M, BIL, boom(1.1, 1.5)); add(M, BIL, noise_sweep(1.0, 9000, 300, .2, up=False), 1, .2)
add(M, LOOP - .9, noise_sweep(.95, 200, 9000, .35), 1)
add(M, LOOP, boom(1.0, 1.2))

# ---------- SFX ----------
X = np.zeros((N, 2))
add(X, 0.0, thud(), .9); add(X, 0.0, ching(), .5); add(X, 0.0, glitch(.25), .5)
add(X, 1.0, noise_sweep(1.3, 2000, 9000, .25), 1, .3)
for j in range(14): add(X, 1.05 + j * .09, tick(), .18, -.7 + j * .1)
add(X, BIL, glitch(.5), 1.0); add(X, BIL, thud(), 1.0)
add(X, cu(0, 'one'), thud(), .9); add(X, cu(0, 'one') + .02, ching(), .55)
for tt, pan in ((a, -.4), (b, .4), (c, -.4), (d, .4)): add(X, tt - .45, noise_sweep(.6, 500, 6000, .5), 1, pan); add(X, tt, click(), .8)
# S1
add(X, a - .1, pop(), .6)
for j in range(3): add(X, a + .15 + j * .12, pop(), .45, -.5 + j * .5)
for j in range(8): add(X, cu(1, 'osh') - .1 + j * .065, click(), .35, .2)
for k, pan in (('m', -.5), ('i', 0), ('s', .5)): add(X, cu(1, k), pop(), .7, pan); add(X, cu(1, k), tick(), .4, pan)
for j in range(16): add(X, cu(1, 'eh') + j * .06, tick(), .22, -.5 + (j % 3) * .5)
add(X, cu(1, 'pick') + .35, ching(), .75); add(X, cu(1, 'pick') + .35, thud(), .8)
# S2
add(X, cu(2, 'num'), glitch(.3), .6)
for j in range(6): add(X, cu(2, 'num') + .05 + j * .04, pop(), .45, -.6 + j * .24)
t0 = cu(2, 'num') + 1.0; per = 1.1
for w in range(8):
    s_ = t0 + w * per * (.75 if w > 2 else 1)
    if s_ < c: add(X, s_, zap(), .6, (-.4, .4)[w % 2]); add(X, s_ + .3, zap(), .35, (.4, -.4)[w % 2])
add(X, cu(2, 'neu'), thud(), .8)
# S3: books drop, counter, error/correct cycles
for i in range(0, 82, 2): add(X, c + .05 + i * .052 + .3, paper(), .45, (-.3, .3)[i % 4 == 0]); 
for i in range(0, 82, 8): add(X, c + .05 + i * .052 + .32, thud(), .25)
for j in range(20): add(X, cu(3, 'yil') + j * .065, tick(), .2, .3)
add(X, cu(3, 'yil') + 1.3, ching(), .6)
ERR = cu(3, 'err'); D = max(.5, d - ERR)
def phase(u):
    k = min(u, D); return 1.1 * k + (9 - 1.1) * k * k / (2 * D) + (9 * (u - D) if u > D else 0)
last = -1
for k in range(int((d - ERR) * 1000)):
    u = k / 1000; hp_ = phase(u) * 2; idx = int(hp_)
    if idx != last:
        last = idx; g = max(.25, 1 - phase(u) / 30)
        add(X, ERR + u, buzz() if idx % 2 == 0 else ding(1568 + 200 * (idx % 3)), .55 * g, (-.3, .3)[idx % 2])
add(X, cu(3, 'mlrd'), thud(), .9); add(X, cu(3, 'mlrd'), ching(), .5)
# S4
MW = 10; nat = cu(4, 'nat'); q = cu(4, 'q')
for j in range(MW * 3): add(X, nat + .3 + j * (q - nat - .8) / (MW * 3), click(), .25, .2)
add(X, q, thud(), .7)
for j in range(12): add(X, q + .15 + j * .035, pop(), .18, -.5 + j * .08)
add(X, cu(4, 'ha'), pop(), .6); add(X, cu(4, 'ha') + .2, thud(), .5)
for j in range(int((LOOP - cu(4, 'ha') - .4) / .2)): add(X, cu(4, 'ha') + .4 + j * .2, tick(), .15, (-.4, .4)[j % 2])
add(X, cu(4, 'ha') + 1.3, pop(), .6, .4)
add(X, LOOP, thud(), .9); add(X, LOOP, ching(), .6)

# ---------- voice ----------
V = np.zeros(N)
import wave
for i, s in enumerate(ST):
    w = wave.open(os.path.join(here, 'voice', f'v{i}.wav')); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
    if w.getnchannels() == 2: a = a.reshape(-1, 2).mean(1)
    j = int((s + C['VO']) * SR); V[j:j + len(a)] += a[:N - j]

def wr(name, x):
    x = np.clip(x, -1, 1); x = (x * 32767).astype(np.int16)
    w = wave.open(os.path.join(B, name), 'wb'); w.setnchannels(x.shape[1] if x.ndim == 2 else 1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes()); w.close()
pk = lambda x: np.max(np.abs(x)) + 1e-9
OUT = os.environ.get('MIXOUT', 'mix.wav')
wr('music.wav', M / pk(M) * .7); wr('sfx.wav', X / pk(X) * .7); wr('voice.wav', V / pk(V) * .9)
# duck music under voice, then mix and loudness-normalise for Instagram (-14 LUFS)
pre = os.path.join(B, 'premix.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(B, 'music.wav'), '-i', os.path.join(B, 'voice.wav'), '-i', os.path.join(B, 'sfx.wav'), '-filter_complex',
  '[1:a]asplit=2[vk][vm];[vk]aformat=channel_layouts=stereo[vks];[0:a]volume=0.33[m];[m][vks]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=280[md];'
  '[vm]aformat=channel_layouts=stereo,volume=1.0[v];[2:a]volume=0.55[s];[md][v][s]amix=inputs=3:normalize=0,alimiter=limit=0.7:level=false[a]',
  '-map', '[a]', '-ar', '48000', '-ac', '2', pre], check=True)
# two-pass loudnorm (linear) -> -14 LUFS, true peak <= -1.5 dBTP
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', pre, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
ln = f"loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pre, '-af', ln, '-ar', '48000', os.path.join(B, OUT)], check=True)
print('mix ok', round(T, 2), 's')
