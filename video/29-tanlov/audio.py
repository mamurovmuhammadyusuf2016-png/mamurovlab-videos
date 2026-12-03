# Synthesises music + SFX on the shared timeline and mixes them with the voice.
# Usage: python3 audio.py  -> build/music.wav, build/sfx.wav, build/voice.wav, build/mix.wav
import json, os, subprocess, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(here, 'build'); os.makedirs(B, exist_ok=True)
C = json.load(open(os.path.join(here, 'timeline.json')))
SR = 48000; ST = C['starts']; T = C['total'] + 0.3; N = int(T * SR)
rng = np.random.default_rng(5)
BPM = 112; BEAT = 60 / BPM; E8 = BEAT / 2; BAR = BEAT * 4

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



def bellshop():
    n = int(1.2 * SR); t = tl(n); s = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in ((2349, 4), (3136, 5), (4699, 7)))
    return s * .25
def hiss(dur=1.0):
    n = int(dur * SR); x = hp(rng.standard_normal(n), .45); e = np.minimum(1, tl(n) / .05) * np.exp(-tl(n) * 2.2); return x * e * .35
def squeal(dur=1.0):
    n = int(dur * SR); t = tl(n); f = 2600 - 500 * t / dur; s = np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 + .3 * np.sin(2 * np.pi * 13 * t))
    return s * np.minimum(1, t / .1) * np.minimum(1, (dur - t) / .2) * .12
def slide():
    n = int(.4 * SR); return onepole(rng.standard_normal(n), .08) * np.sin(np.pi * np.linspace(0, 1, n)) * .8
def step(g=1.0):
    n = int(.08 * SR); t = tl(n); return (np.sin(2 * np.pi * 90 * t) * np.exp(-t * 60) + onepole(rng.standard_normal(n), .3) * np.exp(-t * 80) * .5) * g
def clink():
    n = int(.4 * SR); t = tl(n); return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 14) for f in (1900, 2870, 4100)) * .15
def whistle(dur=.9):
    n = int(dur * SR); t = tl(n); f = 1180 + 20 * np.sin(2 * np.pi * 6 * t)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) + .5 * np.sin(2 * np.pi * np.cumsum(f * 1.26) / SR) + .1 * rng.standard_normal(n)
    return s * np.minimum(1, t / .05) * np.minimum(1, (dur - t) / .1) * .18
def tock(hi=True):
    n = int(.05 * SR); t = tl(n); return np.sin(2 * np.pi * (1500 if hi else 1100) * t) * np.exp(-t * 120) * .4
def rumble(dur):
    n = int(dur * SR); t = tl(n); x = onepole(rng.standard_normal(n), .02) * 3; clack = np.zeros(n)
    for k in np.arange(0, dur, .55): i = int(k * SR); clack[i:i + 2000] += np.exp(-tl(min(2000, n - i)) * 60)[:len(clack[i:i + 2000])]
    return (x * .3 + onepole(clack * rng.standard_normal(n), .2) * .5) * np.minimum(1, t / .3)
vo = C['vo']; L = C['lens']; TOT = C['total']
# ---------- music: playful plucks, C F Am G ----------
M = np.zeros((N, 2))
CH = [(48, [48, 52, 55]), (41, [41, 45, 48]), (45, [45, 48, 52]), (43, [43, 47, 50])]
ARP = [0, 2, 1, 2, 0, 2, 1, 2]
for b in range(int(T / E8) + 1):
    t = b * E8; bar = int(t // BAR); root, tri = CH[bar % 4]; pos = b % 8
    if t > TOT - .4: break
    tense = 8.2 <= t < 15.6
    if pos in (0, 4): add(M, t, kick(.5))
    if pos in (2, 6): add(M, t, clap(), .25)
    add(M, t, hat(), .35, .3)
    if pos % 2 == 0: add(M, t, bass(root - 12, E8 * 1.6), .7)
    m = tri[ARP[pos] % 3] + (12 if pos in (3, 7) else 0)
    add(M, t, pluck(m + 12 + (1 if tense and pos == 5 else 0), .35), .8, -.3 if pos % 2 else .3)
    if tense and pos % 2 == 1: add(M, t, pluck(m + 24, .15), .3, .5)
    if pos == 0 and t >= 15.6: add(M, t, pad([x + 12 for x in tri], BAR), .9)
add(M, 5.75, noise_sweep(.5, 400, 6000, .25), 1); add(M, 5.95, pad([60, 64, 67, 72], 2.0), 1.4)
add(M, TOT - .5, pad([48 + 12, 52 + 12, 55 + 12], 1.0), 1.2)
# ---------- SFX ----------
X = np.zeros((N, 2))
add(X, 0.0, rumble(2.2), .6); add(X, .9, squeal(1.2), 1, -.3); add(X, 1.6, hiss(1.2), .8, -.4)
add(X, 2.1, slide(), .7, -.2)
for k in np.arange(2.75, 4.5, .26): add(X, k, step(.5), 1, -.2 + .1 * ((k * 4) % 2))
add(X, 4.5, bellshop(), .7, .2); add(X, 4.5, slide(), .4)
for k in np.arange(4.6, 5.7, .26): add(X, k, step(.45), 1)
add(X, 5.95, ching(), .35)
for c in range(4): add(X, 8.2 + c * 1.1 + .25, clink(), .9, .3); add(X, 8.2 + c * 1.1 + .9, clink(), .6, .3)
for i in range(3): add(X, 8.5 + i * .35, pop(), .5, -.5 + i * .5)
for k in np.arange(8.2, 11.7, .5): add(X, k, tock(int(k * 2) % 2 == 0), .7, .4)
add(X, 11.7, whistle(.7), .8, -.4)
add(X, 13.75, clink(), .8); add(X, 13.7, noise_sweep(.35, 600, 5000, .3), 1)
for k in np.arange(13.8, 15.4, .14): add(X, k, step(.55), 1, -.3 + .6 * ((k * 7) % 2 > 1))
add(X, 14.3, whistle(1.0), 1, -.5); add(X, 14.4, hiss(.8), .5, -.5)
add(X, 15.45, slide(), .7); add(X, 15.6, rumble(TOT - 15.6), .55)
add(X, vo[2] + .2, ching(), .6); add(X, vo[2] + .2, pop(), .5); add(X, vo[2] + 1.7, pop(), .4)
for s_ in (2.7, 4.5, 5.7, 8.2, 10.0, 11.7, 13.6, 14.5, 15.6): add(X, s_ - .12, noise_sweep(.25, 800, 6000, .25), 1)

# ---------- voice ----------
V = np.zeros(N)
import wave
for i, s in enumerate(vo):
    w = wave.open(os.path.join(here, 'voice', f'v{i}.wav')); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
    if w.getnchannels() == 2: a = a.reshape(-1, 2).mean(1)
    j = int(s * SR); V[j:j + len(a)] += a[:N - j]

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
