# Reel 41 score: playful plucked melody (D Phrygian-dominant flavour) + doira groove at 124 BPM,
# music stops dead on "Tegma!", lifts to a brighter groove after the cash; SFX on story events; voice ducks music.
import json, os, subprocess, wave
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(here, 'timeline.json'))); E = C['ev']
R = lambda x: float(np.interp(x, C['ko'], C['kn']))       # story time -> real time
SR = 48000; T = C['total'] + .3; N = int(T * SR); rng = np.random.default_rng(41)
tl = lambda n: np.arange(n) / SR
mtof = lambda m: 440 * 2 ** ((m - 69) / 12)
M = np.zeros((N, 2)); S = np.zeros((N, 2))
def add(buf, t, sig, g=1.0, pan=0.0):  # t in story time
    addR(buf, R(t), sig, g, pan)
def addR(buf, t, sig, g=1.0, pan=0.0):  # t in real time
    i = int(t * SR); sig = sig[:max(0, N - i)] * g
    if i >= N or len(sig) == 0 or i < 0: return
    buf[i:i + len(sig), 0] += sig * np.sqrt((1 - pan) / 2) * 1.41; buf[i:i + len(sig), 1] += sig * np.sqrt((1 + pan) / 2) * 1.41
def lp(x, a):  # one-pole lowpass, a in (0,1]
    y = np.zeros_like(x); acc = 0.0
    for i in range(0, len(x), 32): acc += a * (x[i:i + 32].mean() - acc); y[i:i + 32] = acc
    return y
def pluck(m, dur=.5, b=.996):  # Karplus-Strong
    f = mtof(m); p = max(2, int(SR / f)); n = int(dur * SR); buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n): j = i % p; out[i] = buf[j]; buf[j] = b * .5 * (buf[j] + buf[(j + 1) % p])
    return out * np.minimum(1, (dur - tl(n)) / .05) * .35
def bassp(m, dur=.3):
    n = int(dur * SR); t = tl(n); f = mtof(m); s = np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t)
    return s * np.exp(-t * 7) * np.minimum(1, t / .004) * .45
def dum(): n = int(.35 * SR); t = tl(n); f = 70 + 60 * np.exp(-t * 30); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11) * .9
def tak(g=1.0): n = int(.09 * SR); t = tl(n); x = rng.uniform(-1, 1, n); x = x - lp(x, .5); return x * np.exp(-t * 60) * .5 * g
def bell(f, dur=1.2, g=1.0):
    n = int(dur * SR); t = tl(n); s = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * d) for r, a, d in [(1, 1, 3), (2.76, .5, 5), (5.4, .25, 8), (8.9, .12, 12)])
    return s * np.minimum(1, t / .002) * .3 * g
def noise(d, hp=.0, lpa=1.0, env=None):
    n = int(d * SR); x = rng.uniform(-1, 1, n)
    if lpa < 1: x = lp(x, lpa)
    if hp: x = x - lp(x, hp)
    e = env(tl(n)) if env else np.ones(n); return x * e
def whoosh(d=.35, g=.5): return noise(d, .05, .35, lambda t: np.sin(np.pi * t / d) ** 2) * g
def pop(g=.5): n = int(.08 * SR); t = tl(n); f = 900 - 6000 * t; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 45) * g
def hit(g=1.0): return (dum() * 1.2 + np.pad(noise(.12, .3, 1, lambda t: np.exp(-t * 40)), (0, int(.23 * SR)))[:int(.35 * SR)] * .6) * g
def shimmer(d=1.4, g=.5):
    out = np.zeros(int(d * SR))
    for k, m in enumerate([88, 91, 95, 98, 100, 103, 107]):
        s = bell(mtof(m), .6, .5); i = int(k * .07 * SR); out[i:i + len(s)] += s[:len(out) - i]
    return out * g

# ---------- music ----------
BPM = 124; B = 60 / BPM
SCALE = [62, 63, 66, 67, 69, 70, 72, 74]           # D Phrygian dominant
MEL_A = [0, 2, 3, 4, 3, 2, 1, 0, 4, 5, 4, 3, 2, -1, 0, -1]   # 16 eighths, -1 = rest
MEL_B = [4, 5, 7, 5, 4, 3, 4, -1, 3, 2, 3, 4, 2, 1, 0, -1]
MAJ = [62, 64, 66, 67, 69, 71, 73, 74]              # D major for the happy part
def groove(t0, t1, scale, mel_sets, g=1.0, dense=False):
    t, bar = t0, 0
    while t < t1 - .05:
        mel = mel_sets[bar % len(mel_sets)]
        for k in range(8):                           # doira: DUM . tak tak DUM tak . tak
            tt = t + k * B / 2
            if tt >= t1: break
            pat = [('d', 1), None, ('t', .8), ('t', .5), ('d', .8), ('t', .9), None, ('t', .6)][k]
            if pat: addR(M, tt, dum() if pat[0] == 'd' else tak(pat[1]), g * (.8 if pat[0] == 'd' else .7), 0 if pat[0] == 'd' else .25)
            if dense and k % 2: addR(M, tt + B / 4, tak(.35), g * .5, -.3)
        for k in range(16):
            tt = t + k * (B / 4)
            if tt >= t1: break
            n = mel[k]
            if n >= 0: addR(M, tt, pluck(scale[n] + 12, .35), g * .55, .15 * np.sin(k))
        for k, deg in enumerate([0, 0, 4, 3]):
            tt = t + k * B
            if tt < t1: addR(M, tt, bassp(scale[deg] - 24, B * .9), g * .9)
        t += 4 * B; bar += 1
groove(0.0, R(3.40), SCALE, [MEL_A])
groove(R(4.05), R(15.45), SCALE, [MEL_A, MEL_B])
groove(R(16.4), R(22.6), SCALE, [MEL_B, MEL_A], g=.85)
groove(R(23.0), R(E['card'] + .05), MAJ, [MEL_A, MEL_B], g=1.0, dense=True)
groove(R(E['card'] + .9), C['total'], MAJ, [MEL_B], g=.75)
# button hits
add(M, 3.40, hit(1.4)); add(M, 3.40, bell(mtof(50), 1.0, .6))
add(M, E['card'], hit(1.3)); [add(M, E['card'] + k * .07, pluck(m, 1.4), .7, .2 * (k - 1)) for k, m in enumerate([74, 78, 81, 86])]
fade = np.ones(N); fs = int((C['total'] - .5) * SR); fade[fs:] = np.linspace(1, .35, N - fs); M *= fade[:, None]

# ---------- SFX ----------
add(S, 0.0, shimmer(1.2, .35), 1, .3)
add(S, 3.42, whoosh(.25, .3)); add(S, 3.83, dum() * .9, 1, -.3); add(S, 3.83, noise(.15, .2, .6, lambda t: np.exp(-t * 25)) * .4, 1, -.3)
for tt in (5.5, 10.4, 13.05, 24.85, 27.2): add(S, tt - .05, whoosh(.32, .55), 1, .2)
for k in range(6): add(S, 5.55 + k * .065, noise(.06, .4, 1, lambda t: np.exp(-t * 50)) * .35, 1, -.2)
add(S, 5.72, noise(.32, .15, .5, lambda t: (t / .32) ** 1.5 * np.exp(-t * 2)) * .7, 1, -.15)       # "ha-"
add(S, 6.0, noise(.22, .55, 1, lambda t: np.exp(-t * 14)) * 1.1, 1, -.15)                           # "-CHI!"
add(S, 6.0, pop(.5)); add(S, 6.45, pop(.4)); add(S, 10.6, pop(.4))
add(S, 10.45, bell(mtof(96), .9, .8), 1, .3); add(S, 10.5, bell(mtof(100), .8, .6), 1, .35)
add(S, 14.15, pop(.7)); add(S, 14.17, noise(.18, .5, 1, lambda t: np.exp(-t * 18) * (1 + np.sin(t * 900))) * .35, 1, -.2)
add(S, 15.5, bell(mtof(76), 1.3, 1.6), 1, .4); add(S, 15.85, bell(mtof(72), 1.6, 1.6), 1, .4)
n = int(.55 * SR); tt = tl(n); f = 420 + 160 * np.sin(tt * 9) + 200 * tt; creak = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .5 + np.sin(2 * np.pi * np.cumsum(f * 2) / SR) * .3
add(S, 15.95, lp(creak, .25) * np.sin(np.pi * tt / .55) * .35, 1, .45)
for k in range(4): add(S, 16.1 + k * .27, dum() * .25, 1, .4 - k * .1)
OW, OL = C['vo'][5], C['lens'][5]
for f in (0, .1, .19, .3, .55): add(S, OW + f * OL, pop(.4), 1, -.3)
add(S, 17.3, shimmer(2.0, .7), 1, .1); add(S, 18.3, shimmer(1.5, .5), 1, -.1)
add(S, 19.45, bell(mtof(91), .6, .5), 1, .3)
n = int(1.4 * SR); tt = tl(n); scrib = noise(1.4, .45, 1) * (.5 + .5 * np.sign(np.sin(tt * 2 * np.pi * 7))) * .18; add(S, 19.75, scrib, 1, .2)
add(S, 21.15, noise(.25, .3, .8, lambda t: np.sin(np.pi * t / .25)) * .45, 1, .2)
add(S, 22.3, whoosh(.4, .4)); add(S, 22.75, bell(mtof(93), 1.4, 1.4), 1, -.1); add(S, 22.83, bell(mtof(98), 1.4, 1.1), 1, .1)
add(S, 22.72, noise(.05, .3, 1, lambda t: np.exp(-t * 80)) * .6); add(S, 22.9, noise(.4, .3, .9, lambda t: np.exp(-t * 6) * (1 + np.sin(t * 160))) * .25)
add(S, 23.2, pop(.5)); add(S, 23.85, pop(.5))
n = int(.4 * SR); tt = tl(n); scr = np.sin(2 * np.pi * np.cumsum(300 + 1400 * np.abs(np.sin(tt * 9))) / SR) * noise(.4, 0, .6) * 2; add(S, 24.75, scr * np.sin(np.pi * tt / .4) * .35)
add(S, 27.32, hit(.9)); add(S, 27.45, pop(.5))
add(S, E['card'] + .45, pop(.5), 1, -.3); add(S, E['card'] + .6, pop(.5), 1, .3); add(S, E['card'] + 1.0, whoosh(.3, .4)); add(S, E['card'] + 1.6, pop(.5))
addR(S, C['total'] - .45, whoosh(.4, .45))

# ---------- voice + ducking ----------
V = np.zeros(N)
for i, s in enumerate(C['vn']):
    w = wave.open(os.path.join(here, 'voice', f'v{i}.wav')); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
    assert w.getframerate() == SR
    j = int(s * SR); V[j:j + len(a)] += a[:N - j] * (1.15 if C['spk'][i] == 'K' else 1.0)
env = np.abs(V); k = int(.2 * SR); env = np.convolve(env, np.ones(k) / k, mode='same'); duck = 1 - .6 * np.clip(env / (env.max() + 1e-9) * 4, 0, 1)
mix = M * .45 * duck[:, None] + S * .55 + V[:, None] * 1.0
os.makedirs(os.path.join(here, 'build'), exist_ok=True)
raw = os.path.join(here, 'build', 'mix_raw.wav')
w = wave.open(raw, 'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix / (np.abs(mix).max() + 1e-9) * .8, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
st = subprocess.run(['ffmpeg', '-hide_banner', '-i', raw, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(st[st.rindex('{'):st.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', af, '-ar', '48000', os.path.join(here, 'build', 'mix.wav')], check=True)
print('mix ok', round(T, 2), 's')
