# Reel 53 mix: narration + music bed + clip-A foley (sniff/pop) + SFX on events -> build/mix.wav (-14 LUFS)
import json, subprocess, os, numpy as np
SR = 48000; A = '../49-it-2015'
def load(p, ss=0, t=None, af=None):
    a = ['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(ss)] + (['-t', str(t)] if t else []) + ['-i', p] + (['-af', af] if af else []) + ['-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(a, capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
C = json.load(open('build/cues.json')); CU = C['cues']; CL = json.load(open('build/clips.json')); TOT = C['total']
c = lambda i: CU[i][0]; ce = lambda i: CU[i][1]; sp = lambda i, raw: CU[i][0] + (raw - CU[i][2]) / C.get("tempo", 1.2)
A1, B0, B1, PUFF = CL['A1'], CL['B0'], CL['B1'], CL['PUFF']
NM, UY, TS, SHK, HN, LK = sp(6, 15.25), sp(6, 17.15), sp(8, 24.05), sp(8, 25.35), sp(8, 28.3), sp(23, 71.6)
n = int(TOT * SR); mix = np.zeros((n, 2), np.float32)
def put(a, t, db=0):
    s = int(t * SR)
    if s < 0: a = a[-s:]; s = 0
    e = min(n, s + len(a))
    if e > s: mix[s:e] += a[:e - s] * 10 ** (db / 20)
voice = load('voice/vo.wav'); vl = min(len(voice), n)
m = load(os.environ.get('MUSIC', f'{A}/music/1_brave_journey.mp3'), float(os.environ.get('MOFF', '0')), TOT + 1)[:n]
if len(m) < n: m = np.pad(m, ((0, n - len(m)), (0, 0)))
env = np.abs(voice[:vl, 0]); k = int(.08 * SR)
env = np.convolve(env, np.ones(k) / k, 'same'); env = np.convolve(env, np.ones(k) / k, 'same')
env = np.pad(env / (env.max() + 1e-9), (0, n - vl)); duck = 1 - .55 * np.clip(env * 3.2, 0, 1)
tt = np.arange(n) / SR
g = np.interp(tt, [0, B0 - .3, B0 + .2, B1 - .4, B1, TOT - .5, TOT], [.85, .85, .35, .35, 1.1, 1.0, .8])
if os.environ.get('NOMUSIC') != '1': mix += m * (10 ** (-13 / 20)) * (duck * g)[:, None]
mix[:vl] += voice[:vl]
# clip A foley, retimed like the picture (tempo-only, pitch kept)
for (cl, a, b, s, e) in CL['seg']:
    if cl != 'a': continue
    k = (b - a) / (e - s); put(load('clips/a.mp4', a, b - a, f'atempo={k:.4f}'), s, -7)
put(load('clips/a.mp4', 1.0, 1.6), c(32) + .05, -9)   # one more sniff on "hidlab ko'ring" (loop)
cache = {}
def sfx(name, t, db=0, align='onset', dur=None, fadeout=.4):
    if name not in cache: cache[name] = load(f'{A}/sfx/{name}.wav')
    a = cache[name]
    if dur: a = a[:int(dur * SR)].copy(); f = int(min(fadeout, dur) * SR); a[-f:] *= np.linspace(1, 0, f)[:, None]
    lv = np.abs(a[:, 0]); off = int(np.argmax(lv > lv.max() * (.8 if align == 'peak' else .05)))
    put(a, t - off / SR, db)
cuts = [A1, NM, ce(7) + .15, TS, ce(8) + .2, ce(11) + .2, c(14), c(15) - .05, B0, c(22), c(23), c(24) - .05, c(25), c(26), c(28), c(31)]
for i, t in enumerate(cuts): sfx(['wh1', 'wh2', 'wh3'][i % 3], t, -19, 'peak')
TORCH = B0 + (1.5 - .2) / ((9.9 - .2) / (B1 - B0))
E = [('imp3', 0, -15, 'peak'), ('sparkle', UY, -14), ('imp4', c(7) + .35, -12, 'peak'), ('laugh', c(7) + .5, -21, 'onset', 1.8, .8),
     ('subdrop', ce(7) + .15, -9), ('hitbass', ce(7) + .15, -12),
     ('ding', SHK, -17), ('ding', SHK + .85, -16), ('ding', SHK + 1.7, -15), ('cash', HN, -14),
     ('glitch', ce(8) + .2, -19), ('hitbass', c(11) + .9, -10), ('imp4', c(11) + .85, -11, 'peak'),
     ('hitbass', ce(13) - .2, -9), ('imp3', c(14), -14, 'peak'), ('imp4', c(15) + 1.1, -11, 'peak'),
     ('riser', TORCH, -13, 'peak'), ('subdrop', TORCH, -8), ('imp5', TORCH, -12, 'peak'), ('imp5', c(19), -13, 'peak'),
     ('riserhit', B1, -10, 'peak'), ('cheer', c(21), -21, 'onset', 2.2, .8), ('imp5', c(22) + .3, -14, 'peak'),
     ('alarm', c(23), -25, 'onset', .7, .3), ('laugh', LK + .2, -21, 'onset', 1.6, .7),
     ('shimmer', c(25), -16), ('coin', c(27) + .2, -12), ('cash', c(27) + 1.0, -14),
     ('hitbass', c(28), -10), ('cheer', c(28), -22, 'onset', 2.0, .8), ('ping', c(28) + .15, -16), ('ping', c(29), -15), ('sent', c(30), -13)]
for e in E: sfx(*e)
mix = np.clip(mix, -1, 1)
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', 'build/pre.wav'], input=mix.tobytes())
r = subprocess.run(['ffmpeg', '-nostdin', '-i', 'build/pre.wav', '-af', 'loudnorm=I=-14:TP=-2.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
mj = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-2.5:LRA=11:measured_I={mj['input_i']}:measured_TP={mj['input_tp']}:measured_LRA={mj['input_lra']}:measured_thresh={mj['input_thresh']}:offset={mj['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'build/pre.wav', '-af', af, '-ar', str(SR), 'build/mix.wav'])
print('ok', TOT)
