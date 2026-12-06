# Reel 45 mix: voice + licensed CC0 music/SFX (Freesound) -> build/mix.wav (-14 LUFS)
import json, subprocess, re, numpy as np
SR = 48000
def load(p, ss=0, t=None):
    a = ['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(ss)] + (['-t', str(t)] if t else []) + ['-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(a, capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
cues = json.loads(subprocess.run(['node', '-e', "global.window={};require('./cues.js');console.log(JSON.stringify(window.CUES))"], capture_output=True, text=True).stdout)
TOT, SS, SUB = cues['total'], cues['ss'], cues['sub']; LOOP = TOT - .7
n = int(TOT * SR)
mix = np.zeros((n, 2), np.float32)
voice = load('voice/v1.wav'); vl = min(len(voice), n)
# music bed with ducking
mus = load('sfx/music.wav', 119.6, TOT + 1)[:n]
mus = np.pad(mus, ((0, n - len(mus)), (0, 0)))
env = np.abs(voice[:vl, 0]); k = int(.08 * SR)
env = np.convolve(env, np.ones(k) / k, 'same'); env = np.convolve(env, np.ones(k) / k, 'same')
env = np.pad(env / (env.max() + 1e-9), (0, n - vl))
duck = 1 - .62 * np.clip(env * 3.2, 0, 1)
fade = np.ones(n); fi = int(.25 * SR); fade[:fi] = np.linspace(.4, 1, fi); fo = int(.35 * SR); fade[-fo:] = np.linspace(1, .55, fo)
mix += mus * (10 ** (-9 / 20)) * (duck * fade)[:, None]
mix[:vl] += voice[:vl] * 1.0
cache = {}
def sfx(name, t, db=0, align='onset', dur=None, fadeout=.4):
    if name not in cache: cache[name] = load(f'sfx/{name}.wav')
    a = cache[name]
    if dur: a = a[:int(dur * SR)].copy(); f = int(min(fadeout, dur) * SR); a[-f:] *= np.linspace(1, 0, f)[:, None]
    if align == 'peak': off = int(np.argmax(np.abs(a[:, 0]) > np.abs(a[:, 0]).max() * .8))
    else: off = int(np.argmax(np.abs(a[:, 0]) > np.abs(a[:, 0]).max() * .05))
    s = int(t * SR) - off
    if s < 0: a = a[-s:]; s = 0
    e = min(n, s + len(a)); mix[s:e] += a[:e - s] * 10 ** (db / 20)
E = [
    ('imp1', .0, -6), ('drone', .0, -16, 'onset', 6, 2), ('shimmer', .15, -18),
    ('glitch', SS[1], -10), ('whpass', SS[2], -14, 'peak'), ('data', SUB['deg'], -12), ('imp5', SUB['deg'], -14),
    ('whpass', SS[3], -14, 'peak'), ('whfast', SUB['sharq'], -12, 'peak'),
    ('whfast', SS[4], -14, 'peak'),
    *[('click', SUB[k], -9) for k in ('bom', 'pes', 'asr', 'shom', 'xuf')],
    ('whpass', SS[5], -13, 'peak'), ('riser', SUB['soat'], -16, 'peak'), ('imp4', SUB['soat'], -10),
    ('data', SS[6], -11), ('sparkle', SUB['km'], -12),
    ('stream', SS[7] + .15, -15), ('data', SUB['min'], -13), ('stream', SUB['min'] + 1.2, -17),
    ('riser', SUB['nol'], -16, 'peak'), ('imp1', SUB['nol'], -8), ('shimmer', SUB['nol'] + .05, -14),
    ('glitch', SS[9], -11), ('imp5', SUB['k28'], -9),
    ('sparkle', SS[10] + .3, -12), ('whfast', SS[10], -13, 'peak'),
    ('riser', SS[11], -14, 'peak'), ('glitch', SS[11], -12),
    ('whpass', SS[12], -13, 'peak'), ('imp4', SS[13], -13), ('shimmer', SUB['quruq'], -16),
    ('whpass', SS[14], -13, 'peak'), ('click', SS[14] + .15, -10), ('click', SUB['dost'], -9),
    ('riser', SS[15], -15, 'peak'), ('imp1', SS[15], -9), ('chime', SUB['ha'], -9), ('sparkle', SUB['har'], -15),
    ('whfast', LOOP, -12, 'peak'),
]
for e in E: sfx(*e)
mix = np.clip(mix, -1, 1)
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', 'build/pre.wav'], input=mix.tobytes())
# two-pass loudnorm
r = subprocess.run(['ffmpeg', '-nostdin', '-i', 'build/pre.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'build/pre.wav', '-af', af, '-ar', str(SR), 'build/mix.wav'])
print('ok', TOT)
