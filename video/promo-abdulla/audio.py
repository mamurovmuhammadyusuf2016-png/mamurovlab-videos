# Promo teaser mix: voice + music bed + SFX -> build/mix.wav (-14 LUFS)
# MUSIC=<file> MOFF=<seconds> python3 audio.py ; NOMUSIC=1 -> voice + SFX only
import json, subprocess, os, numpy as np
SR = 48000
A = '../49-it-2015'
def load(p, ss=0, t=None):
    a = ['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(ss)] + (['-t', str(t)] if t else []) + ['-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(a, capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
cues = json.loads(subprocess.run(['node', '-e', "global.window={};require('./cues.js');console.log(JSON.stringify(window.CUES))"], capture_output=True, text=True).stdout)
TOT, S = cues['total'], cues['sub']
n = int(TOT * SR)
mix = np.zeros((n, 2), np.float32)
voice = load('voice/vo.wav'); vl = min(len(voice), n)

MUSIC = os.environ.get('MUSIC', f'{A}/music/6_epic_synth.mp3'); MOFF = float(os.environ.get('MOFF', '20'))
m = load(MUSIC, MOFF, TOT + 1)[:n]
if len(m) < n: m = np.pad(m, ((0, n - len(m)), (0, 0)))
env = np.abs(voice[:vl, 0]); k = int(.08 * SR)
env = np.convolve(env, np.ones(k) / k, 'same'); env = np.convolve(env, np.ones(k) / k, 'same')
env = np.pad(env / (env.max() + 1e-9), (0, n - vl))
duck = 1 - .6 * np.clip(env * 3.2, 0, 1)
tt = np.arange(n) / SR
g = np.ones(n)
g *= np.interp(tt, [0, .05, S['s2'] - .1, S['s3']], [.6, .6, .6, 1])               # sad start, lifts at "har hafta"
g *= np.interp(tt, [S['s5'], S['s5'] + .1, S['s6']], [1, 1.25, 1.1])
g *= np.interp(tt, [TOT - .5, TOT], [1, .6])
if os.environ.get('NOMUSIC') != '1': mix += m * (10 ** (-11 / 20)) * (duck * g)[:, None]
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
    ('hitbass', 0, -8), ('shimmer', .08, -19), ('imp4', 1.95, -8, 'peak'), ('subdrop', 2.0, -14),
    ('wh2', S['s2'], -13, 'peak'), ('slide', S['s2'] + .3, -15),
    ('wh3', S['s3'], -13, 'peak'), ('ping', S['s3'] + .4, -13), ('swipe', S['s3'] + 1.2, -17),
    *[('heart', S['s3'] + .9 + .55 * i, -12) for i in range(5)],
    ('ffwd', S['s3'] + .6, -18, 'onset', 2.6, .5), ('coin', S['s4'] - .4, -14),
    ('wh2', S['s4'], -13, 'peak'), ('ping', S['s4'] + 1.1, -11), ('ping', S['s4'] + 1.5, -10), ('ping', S['s4'] + 1.9, -9),
    ('riserhit', S['s5'] + .1, -9, 'peak'), ('imp3', S['s5'] + .1, -7, 'peak'), ('sparkle', S['s5'] + .15, -15),
    ('wh1', S['s6'], -14, 'peak'), ('shimmer', S['s6'] + .1, -14), ('ding', S['s6'] + 1.6, -15),
    ('wh2', TOT - .15, -13, 'peak'),
]
for e in E: sfx(*e)
mix = np.clip(mix, -1, 1)
os.makedirs('build', exist_ok=True)
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', 'build/pre.wav'], input=mix.tobytes())
r = subprocess.run(['ffmpeg', '-nostdin', '-i', 'build/pre.wav', '-af', 'loudnorm=I=-14:TP=-2.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
mj = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-2.5:LRA=11:measured_I={mj['input_i']}:measured_TP={mj['input_tp']}:measured_LRA={mj['input_lra']}:measured_thresh={mj['input_thresh']}:offset={mj['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'build/pre.wav', '-af', af, '-ar', str(SR), 'build/mix.wav'])
print('ok', TOT, MUSIC, MOFF)
