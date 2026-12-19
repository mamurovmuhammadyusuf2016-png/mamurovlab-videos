# Reel 54 mix: narration + music bed (ducked) + SFX on events -> build/mix.wav (-14 LUFS)
import json, subprocess, os, numpy as np
SR = 48000; A = '../49-it-2015'
def load(p, ss=0, t=None, af=None):
    a = ['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(ss)] + (['-t', str(t)] if t else []) + ['-i', p] + (['-af', af] if af else []) + ['-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(a, capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
C = json.load(open('build/cues.json')); PH = C['ph']; TOT = C['total']
p = lambda k: PH[k][0]
n = int(TOT * SR); mix = np.zeros((n, 2), np.float32)
def put(a, t, db=0):
    s = int(t * SR)
    if s < 0: a = a[-s:]; s = 0
    e = min(n, s + len(a))
    if e > s: mix[s:e] += a[:e - s] * 10 ** (db / 20)
voice = load('voice/vo.wav'); vl = min(len(voice), n)
m = load(os.environ.get('MUSIC', f'{A}/music/5_glimmer_of_hope.mp3'), float(os.environ.get('MOFF', '0')), TOT + 1)[:n]
if len(m) < n: m = np.pad(m, ((0, n - len(m)), (0, 0)))
env = np.abs(voice[:vl, 0]); k = int(.08 * SR)
env = np.convolve(env, np.ones(k) / k, 'same'); env = np.convolve(env, np.ones(k) / k, 'same')
env = np.pad(env / (env.max() + 1e-9), (0, n - vl)); duck = 1 - .55 * np.clip(env * 3.2, 0, 1)
tt = np.arange(n) / SR
g = np.interp(tt, [0, p(14) - .3, p(14) + .3, p(18) - .3, p(18), p(38) - .3, p(38) + .3, p(40) - .2, p(40) + .2, TOT - .5, TOT],
                  [.9, .9, .55, .55, .95, .95, .5, .5, .95, 1.0, .85])
mix += m * (10 ** (-13 / 20)) * (duck * g)[:, None]
mix[:vl] += voice[:vl]
cache = {}
def sfx(name, t, db=0, align='onset', dur=None, fadeout=.4):
    if name not in cache: cache[name] = load(f'{A}/sfx/{name}.wav')
    a = cache[name]
    if dur: a = a[:int(dur * SR)].copy(); f = int(min(fadeout, dur) * SR); a[-f:] *= np.linspace(1, 0, f)[:, None]
    lv = np.abs(a[:, 0]); off = int(np.argmax(lv > lv.max() * (.8 if align == 'peak' else .05)))
    put(a, t - off / SR, db)
cuts = [p(k) for k in (3, 6, 8, 12, 14, 18, 20, 23, 25, 29, 31, 32, 35, 37, 40, 42, 43, 48)]
for i, t in enumerate(cuts): sfx(['wh1', 'wh2', 'wh3'][i % 3], t, -19, 'peak')
E = [('imp3', 0, -14, 'peak'), ('cash', p(2) + .1, -13),
     ('hitbass', p(5), -10), ('imp4', p(5), -12, 'peak'), ('hitbass', p(7), -10), ('imp4', p(7), -11, 'peak'),
     ('ping', p(9), -14), ('typing', p(10), -20, 'onset', 2.0, .5),
     ('sparkle', p(12) + .25, -15), ('page', p(14), -18),
     ('glitch', p(18), -16), ('glitchhit', p(18) + .1, -16), ('ding', p(18) + .15, -18), ('ding', p(18) + .5, -18), ('ding', p(18) + .85, -18), ('imp4', p(18) + .6, -12, 'peak'),
     ('hitbass', p(21), -11), ('sent', p(23) + .35, -13), ('ping', p(24), -13),
     ('imp3', p(26), -14, 'peak'), ('swipe', p(26) + .25, -16), ('imp3', p(27), -14, 'peak'), ('swipe', p(27) + .25, -16), ('imp3', p(28), -13, 'peak'), ('swipe', p(28) + .25, -16),
     ('riser', p(31), -14, 'peak'), ('confetti', p(31), -15), ('cheer', p(31), -21, 'onset', 1.8, .7),
     ('subdrop', p(32), -9), ('riserhit', p(34), -11, 'peak'), ('cash', p(34) + .1, -12), ('coin', p(34) + .4, -14),
     ('laugh', p(35) + .3, -22, 'onset', 1.4, .6), ('imp5', p(37), -13, 'peak'), ('shimmer', p(38), -16), ('shimmer', p(39), -18),
     ('datamosh', p(42) + .75, -15), ('glitchhit', p(42) + .75, -13),
     ('cheer', p(43), -22, 'onset', 2.0, .8), ('hitbass', p(44), -10), ('ping', p(45), -15), ('ping', p(45) + .45, -14), ('sent', p(46), -13),
     ('imp3', TOT - 1.3, -16, 'peak')]
for e in E: sfx(*e)
mix = np.clip(mix, -1, 1)
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', 'build/pre.wav'], input=mix.tobytes())
r = subprocess.run(['ffmpeg', '-nostdin', '-i', 'build/pre.wav', '-af', 'loudnorm=I=-14:TP=-2.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
mj = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-2.5:LRA=11:measured_I={mj['input_i']}:measured_TP={mj['input_tp']}:measured_LRA={mj['input_lra']}:measured_thresh={mj['input_thresh']}:offset={mj['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'build/pre.wav', '-af', af, '-ar', str(SR), 'build/mix.wav'])
print('ok', TOT)
