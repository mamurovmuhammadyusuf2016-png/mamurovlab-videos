# Reel 27 score: soft piano + strings (Am F C G), swells at the turn (24 s) and the hug (32 s); voice ducks music.
import json, os, subprocess, wave
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(here, 'timeline.json')))
SR = 48000; T = C['total'] + 0.5; N = int(T * SR); rng = np.random.default_rng(7)
tl = lambda n: np.arange(n) / SR
mtof = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(buf, t, sig, g=1.0, pan=0.0):
    i = int(t * SR); sig = sig[:max(0, N - i)] * g
    if i >= N or len(sig) == 0: return
    buf[i:i + len(sig), 0] += sig * (1 - pan) ** .5 * 1.0; buf[i:i + len(sig), 1] += sig * (1 + pan) ** .5 * 1.0
def piano(m, dur=3.0, v=1.0):
    n = int(dur * SR); t = tl(n); f = mtof(m); s = np.zeros(n)
    for k, a in enumerate([1, .5, .28, .16, .09, .05]):
        s += a * np.sin(2 * np.pi * f * (k + 1) * t * (1 + .0004 * k * k)) * np.exp(-t * (1.6 + k * .9))
    att = np.minimum(1, t / .004)
    return s * att * .16 * v
def strings(ms, dur, att=1.2):
    n = int(dur * SR); t = tl(n); s = np.zeros(n)
    for m in ms:
        for d in (-.07, 0, .06):
            f = mtof(m) * 2 ** (d / 12); ph = 2 * np.pi * f * t + .3 * np.sin(2 * np.pi * 5.1 * t)
            s += (2 * ((f * t + .1 * np.sin(2 * np.pi * 5.1 * t) / (2 * np.pi)) % 1) - 1) * .3 + np.sin(ph) * .7
    y = np.zeros(n); a = .06; acc = 0.0
    for i in range(0, n, 64):  # cheap block lowpass
        seg = s[i:i + 64]; acc = acc + a * (seg.mean() - acc); y[i:i + 64] = seg * .25 + acc * .75
    env = np.minimum(1, t / att) * np.minimum(1, (dur - t) / .8).clip(0)
    return y * env * .035 / max(1, len(ms) / 3)
def reverb(x, mix=.28):
    out = x.copy()
    for d, g in [(.031, .5), (.047, .45), (.071, .4), (.113, .35), (.173, .3), (.251, .25), (.367, .2)]:
        k = int(d * SR); out[k:] += x[:-k] * g * mix
    return out
M = np.zeros((N, 2))
CH = [(57, [45, 52, 57, 60, 64]), (53, [41, 48, 53, 57, 60]), (48, [36, 43, 48, 52, 55]), (55, [43, 50, 55, 59, 62])]  # Am F C G
BAR = 4 * 60 / 70; t = 0.0; b = 0
while t < C['total'] - .5:
    root, ch = CH[b % 4]; lift = t >= C['turn'] - .2; hug = t >= C['hug'] - .2
    add(M, t, piano(ch[0] - 12, 4.0, .9), 1, -.2)
    for k, m in enumerate([ch[2], ch[3], ch[4], ch[3]]):
        add(M, t + k * BAR / 4 + (rng.random() - .5) * .015, piano(m + (12 if hug and k == 2 else 0), 2.6, .55 + .1 * (k == 0)), 1, (.25 if k % 2 else -.1))
    if t >= 8 - .1: add(M, t, strings([m + 12 for m in ch[1:4]], BAR + .6, 1.5), 1.0 + .8 * lift + .8 * hug)
    if lift: add(M, t, strings([ch[4] + 12, ch[2] + 24], BAR + .6, 2.0), .8 + .8 * hug, .2)
    t += BAR; b += 1
# gentle chime on the turn and the hug, soft final note under the question
for tt in (C['turn'], C['hug']):
    for j, m in enumerate([76, 79, 84]): add(M, tt + j * .12, piano(m, 3.5, .45), 1, .3)
add(M, C['q'], piano(57, 5, .8), 1); add(M, C['q'] + .05, piano(64, 5, .5), 1, .2)
fade = np.ones(N); fs = int((C['total'] - 1.2) * SR); fade[fs:] = np.linspace(1, 0, N - fs); M *= fade[:, None]
M[:, 0] = reverb(M[:, 0]); M[:, 1] = reverb(M[:, 1][::-1])[::-1] * 0 + reverb(M[:, 1])
# voice + ducking
V = np.zeros(N)
for i, s in enumerate(C['vo']):
    w = wave.open(os.path.join(here, 'voice', f'v{i}.wav')); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
    if w.getnchannels() == 2: a = a.reshape(-1, 2).mean(1)
    j = int(s * SR); V[j:j + len(a)] += a[:N - j]
env = np.abs(V); k = int(.25 * SR); env = np.convolve(env, np.ones(k) / k, mode='same'); duck = 1 - .45 * np.clip(env / (env.max() + 1e-9) * 3, 0, 1)
mix = M * duck[:, None] * 1.0 + V[:, None] * 1.0
os.makedirs(os.path.join(here, 'build'), exist_ok=True)
raw = os.path.join(here, 'build', 'mix_raw.wav')
w = wave.open(raw, 'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix / (np.abs(mix).max() + 1e-9) * .8, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
st = subprocess.run(['ffmpeg', '-hide_banner', '-i', raw, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(st[st.rindex('{'):st.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', af, '-ar', '48000', os.path.join(here, 'build', 'mix.wav')], check=True)
print('mix ok', round(T, 2), 's')
