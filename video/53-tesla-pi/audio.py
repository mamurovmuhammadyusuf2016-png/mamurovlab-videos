# Reel 53 mix: voice + CC0 music bed (ducked) + SFX on scene events -> build/mix.wav (-14 LUFS)
import json, subprocess, os, numpy as np
SR = 48000; K = 1.2; TOT = 34.30 * K
def load(p, ss=0, t=None):
    a = ['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(ss)] + (['-t', str(t)] if t else []) + ['-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(a, capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
n = int(TOT * SR); mix = np.zeros((n, 2), np.float32)
voice = load('voice/v3.wav'); vl = min(len(voice), n); f = int(.03 * SR); voice[vl - f:vl] *= np.linspace(1, 0, f)[:, None]
m = load('sfx/music.wav', float(os.environ.get('MOFF', '0')), TOT + 1)[:n]
if len(m) < n: m = np.pad(m, ((0, n - len(m)), (0, 0)))
env = np.abs(voice[:vl, 0]); k = int(.08 * SR)
env = np.convolve(env, np.ones(k) / k, 'same'); env = np.convolve(env, np.ones(k) / k, 'same')
env = np.pad(env / (env.max() + 1e-9), (0, n - vl))
duck = 1 - .6 * np.clip(env * 3.2, 0, 1)
tt = np.arange(n) / SR
g = np.interp(tt, [0, .05, 21.45 * K, 21.55 * K, 21.9 * K, TOT - .5, TOT], [.0, 1, 1, .35, 1, 1, .8])
mix += m * (10 ** (-11 / 20)) * (duck * g)[:, None]
mix[:vl] += voice[:vl]
cache = {}
def sfx(name, t, db=0, align='onset', dur=None, fadeout=.4):
    if name not in cache: cache[name] = load(f'sfx/{name}.wav')
    a = cache[name]
    if dur: a = a[:int(dur * SR)].copy(); fo = int(min(fadeout, dur) * SR); a[-fo:] *= np.linspace(1, 0, fo)[:, None]
    lv = np.abs(a[:, 0]); off = int(np.argmax(lv > lv.max() * (.8 if align == 'peak' else .05)))
    s = int(t * K * SR) - off
    if s < 0: a = a[-s:]; s = 0
    e = min(n, s + len(a))
    if e > s: mix[s:e] += a[:e - s] * 10 ** (db / 20)
E = [
    ('imp3', 0, -14, 'peak', 2.5, 1), ('shimmer', .1, -20, 'onset', 2.5, 1),
    ('swipe', 1.30, -14), ('click', 1.40, -14), ('swipe', 2.17, -14), ('click', 2.27, -14),
    ('whfast', 3.05, -12, 'peak'), ('data', 3.25, -18),
    ('click', 4.50, -20), ('wh1', 5.6, -22, 'onset', 1.5, .6),
    ('riser', 6.91, -16, 'peak'), ('imp4', 6.95, -12, 'peak', 2.5, 1),
    *[('click', 6.95 + i * .05, -24) for i in range(0, 8, 2)],
    ('whfast', 7.60, -13, 'peak'), ('chime', 8.2, -16), ('sparkle', 8.91, -15),
    ('whfast', 11.40, -13, 'peak'), ('shimmer', 11.5, -16, 'onset', 1.4, .5), ('ping', 12.35, -16),
    ('glitch', 12.85, -15), ('data', 13.0, -17), ('ping', 15.70, -16),
    ('whfast', 17.10, -14, 'peak'), ('sparkle', 17.25, -16),
    ('wh1', 18.6, -14, 'onset', 1.2, .5), ('shimmer', 19.1, -18, 'onset', 1.2, .5),
    ('whfast', 19.95, -14, 'peak'), ('sent', 20.6, -14), ('chime', 21.0, -18),
    ('subdrop', 21.5, -10, 'onset', 3, 1), ('imp3', 21.57, -9, 'peak', 3, 1),
    ('click', 22.11, -16), ('sparkle', 23.67, -14),
    ('whfast', 24.6, -14, 'peak'), ('ping', 24.75, -18),
    *[('swipe', 25.05 + i * .3, -20) for i in range(4)], ('ping', 26.3, -18),
    ('chime', 26.98, -14),
    ('whfast', 28.0, -14, 'peak'), *[('click', 28.08 + i * .07, -20) for i in range(7)],
    ('ping', 29.07, -16), ('sent', 29.84, -13),
    ('whfast', 31.25, -14, 'peak'), ('imp4', 31.33, -10, 'peak', 2.5, 1), ('cash', 31.5, -18, 'onset', 1.5, .5),
    ('click', 33.43, -14), ('click', 33.55, -14),
    ('whfast', 34.30 - .1, -13, 'peak'),
]
for e in E: sfx(*e)
mix = np.clip(mix, -1, 1)
os.makedirs('build', exist_ok=True)
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', 'build/pre.wav'], input=mix.tobytes())
r = subprocess.run(['ffmpeg', '-nostdin', '-i', 'build/pre.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
mj = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={mj['input_i']}:measured_TP={mj['input_tp']}:measured_LRA={mj['input_lra']}:measured_thresh={mj['input_thresh']}:offset={mj['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'build/pre.wav', '-af', af, '-ar', str(SR), 'build/mix.wav'])
print('ok', TOT)
