# Reel 52 mix: narration + music bed (cut at the power-off, back with the candle) + SFX -> build/mix.wav (-14 LUFS)
# MUSIC=<file> MOFF=<s> python3 audio.py ; NOMUSIC=1 -> voice + SFX only
import json, subprocess, os, numpy as np
SR = 48000; A = '../49-it-2015'
def load(p, ss=0, t=None):
    a = ['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(ss)] + (['-t', str(t)] if t else []) + ['-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(a, capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
TOT = json.load(open('build/seg.json'))['total']
n = int(TOT * SR); mix = np.zeros((n, 2), np.float32)
voice = load('voice/vo.wav'); vl = min(len(voice), n)
MUSIC = os.environ.get('MUSIC', f'{A}/music/5_glimmer_of_hope.mp3'); MOFF = float(os.environ.get('MOFF', '0'))
m = load(MUSIC, MOFF, TOT + 1)[:n]
if len(m) < n: m = np.pad(m, ((0, n - len(m)), (0, 0)))
env = np.abs(voice[:vl, 0]); k = int(.08 * SR)
env = np.convolve(env, np.ones(k) / k, 'same'); env = np.convolve(env, np.ones(k) / k, 'same')
env = np.pad(env / (env.max() + 1e-9), (0, n - vl))
duck = 1 - .55 * np.clip(env * 3.2, 0, 1)
tt = np.arange(n) / SR
g = np.interp(tt, [0, 10.85, 11.0, 17.3, 19.0, 24.3, 24.5, TOT - .6, TOT], [.7, .7, 0, 0, 1, 1, 1.15, 1.15, .7])
if os.environ.get('NOMUSIC') != '1': mix += m * (10 ** (-12 / 20)) * (duck * g)[:, None]
mix[:vl] += voice[:vl]
cache = {}
def sfx(name, t, db=0, align='onset', dur=None, fadeout=.4):
    if name not in cache: cache[name] = load(f'{A}/sfx/{name}.wav')
    a = cache[name]
    if dur: a = a[:int(dur * SR)].copy(); f = int(min(fadeout, dur) * SR); a[-f:] *= np.linspace(1, 0, f)[:, None]
    lv = np.abs(a[:, 0]); off = int(np.argmax(lv > lv.max() * (.8 if align == 'peak' else .05)))
    s = int(t * SR) - off
    if s < 0: a = a[-s:]; s = 0
    e = min(n, s + len(a))
    if e > s: mix[s:e] += a[:e - s] * 10 ** (db / 20)
E = [
    ('imp3', 0, -16, 'peak'), ('ping', .35, -19), ('ping', 1.5, -21), ('ping', 2.7, -20), ('ping', 4.6, -22), ('ping', 6.9, -22),
    ('wh1', 9.3, -18, 'peak'),
    ('glitchhit', 10.95, -10), ('subdrop', 11.0, -9),
    ('glitch', 11.64, -13), ('glitch', 13.84, -14), ('sent', 12.9, -20),
    ('shimmer', 17.4, -15),
    ('laugh', 19.9, -17, 'onset', 3.0, 1.0), ('ffwd', 19.6, -22, 'onset', 2.6, .5), ('ding', 22.3, -18),
    ('riser', 24.42, -14, 'peak'), ('imp4', 24.45, -9, 'peak'), ('ding', 24.6, -15),
    ('wh2', 26.0, -13, 'peak'), ('sparkle', 27.9, -12), ('ding', 27.95, -16), ('imp3', 27.4, -13, 'peak'),
    ('wh1', 29.0, -16, 'peak'), ('page', 30.9, -16),
    *[('ping', 32.3 + .18 * i, -16 + i) for i in range(4)], ('sent', 34.55, -13),
    ('wh2', TOT - .15, -14, 'peak'),
]
for e in E: sfx(*e)
mix = np.clip(mix, -1, 1)
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', 'build/pre.wav'], input=mix.tobytes())
r = subprocess.run(['ffmpeg', '-nostdin', '-i', 'build/pre.wav', '-af', 'loudnorm=I=-14:TP=-2.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
mj = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-2.5:LRA=11:measured_I={mj['input_i']}:measured_TP={mj['input_tp']}:measured_LRA={mj['input_lra']}:measured_thresh={mj['input_thresh']}:offset={mj['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'build/pre.wav', '-af', af, '-ar', str(SR), 'build/mix.wav'])
print('ok', TOT, MUSIC, MOFF)
