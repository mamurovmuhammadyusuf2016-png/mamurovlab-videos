# Reel 56 mix: narration + epic music bed (ducked) + SFX on chain events -> build/mix.wav (-14 LUFS)
import json, subprocess, os, numpy as np
SR = 48000; A = '../49-it-2015'
def load(p, ss=0, t=None):
    a = ['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(ss)] + (['-t', str(t)] if t else []) + ['-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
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
m = load(f'{A}/music/6_epic_synth.mp3', 0, TOT + 1)[:n]
if len(m) < n: m = np.pad(m, ((0, n - len(m)), (0, 0)))
f = int(1.2 * SR); m[-f:] *= np.linspace(1, 0, f)[:, None]
env = np.abs(voice[:vl, 0]); k = int(.08 * SR)
env = np.convolve(env, np.ones(k) / k, 'same'); env = np.convolve(env, np.ones(k) / k, 'same')
env = np.pad(env / (env.max() + 1e-9), (0, n - vl)); duck = 1 - .55 * np.clip(env * 3.2, 0, 1)
tt = np.arange(n) / SR
# dip on the "kira olmadi" fall, lift for the comeback and the final question
g = np.interp(tt, [0, p(25) - .2, p(26), p(27) - .1, p(27) + .3, TOT], [.95, .95, .45, .45, 1.0, 1.0])
mix += m * (10 ** (-12 / 20)) * (duck * g)[:, None]
mix[:vl] += voice[:vl]
cache = {}
def sfx(name, t, db=0, align='onset', dur=None, fadeout=.4):
    if name not in cache: cache[name] = load(f'{A}/sfx/{name}.wav')
    a = cache[name]
    if dur: a = a[:int(dur * SR)].copy(); fo = int(min(fadeout, dur) * SR); a[-fo:] *= np.linspace(1, 0, fo)[:, None]
    lv = np.abs(a[:, 0]); off = int(np.argmax(lv > lv.max() * (.8 if align == 'peak' else .05)))
    put(a, t - off / SR, db)
# chain moves: whoosh on every node arrival
moves = [p(k) for k in (7, 8, 10, 11, 13, 14, 17, 18, 21, 22, 25, 27)]
for i, t in enumerate(moves): sfx(['wh1', 'wh2', 'wh3'][i % 3], t + .1, -17, 'peak')
E = [('imp3', 0.05, -12, 'peak'), ('heart', .6, -14), ('heart', 1.4, -15),
     ('glitchhit', p(2), -15), ('imp4', p(3), -11, 'peak'), ('shimmer', p(3), -16),
     ('slide', p(4), -12), ('hitbass', p(4) + .4, -11), ('slide', p(5), -13), ('imp5', p(6), -14, 'peak'),
     ('sparkle', p(9), -16), ('imp4', p(10) + .5, -13, 'peak'), ('shimmer', p(11) + .45, -15), ('ping', p(12), -15),
     ('coin', p(13) + .3, -15), ('imp3', p(13) + 1.0, -12, 'peak'),
     ('riser', p(15) - .1, -14, 'peak'), ('riserhit', p(15) - .05, -10, 'peak'), ('confetti', p(15), -13), ('cheer', p(15), -18, 'onset', 2.2, .8),
     ('glitch', p(16), -15), ('wh1', p(16) + .15, -13, 'peak'),
     ('ping', p(19), -16), ('page', p(20), -17),
     ('shimmer', p(21) + .4, -15), ('ping', p(23), -15), ('imp4', p(24) + .5, -12, 'peak'),
     ('subdrop', p(26), -8), ('imp3', p(26), -11, 'peak'),
     ('swipe', p(27) + .5, -14), ('ding', p(27) + .55, -17), ('swipe', p(28), -14), ('ding', p(28) + .05, -16), ('swipe', p(29), -14), ('sparkle', p(29) + .1, -14),
     ('imp4', p(30), -11, 'peak'), ('confetti', p(29) + .2, -16),
     ('hitbass', p(31), -11), ('confetti', p(32), -15), ('imp5', p(34) - .2, -12, 'peak'),
     ('riser', p(36), -14, 'peak'), ('imp3', p(36) + .5, -12, 'peak'), ('shimmer', p(37) + .2, -15),
     ('imp4', p(39) - .1, -11, 'peak'), ('heart', p(40), -15), ('ping', p(41), -14), ('sent', p(42), -13)]
for e in E: sfx(*e)
mix = np.clip(mix, -1, 1)
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', 'build/pre.wav'], input=mix.tobytes())
r = subprocess.run(['ffmpeg', '-nostdin', '-i', 'build/pre.wav', '-af', 'loudnorm=I=-14:TP=-2.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
mj = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-2.5:LRA=11:measured_I={mj['input_i']}:measured_TP={mj['input_tp']}:measured_LRA={mj['input_lra']}:measured_thresh={mj['input_thresh']}:offset={mj['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'build/pre.wav', '-af', af, '-ar', str(SR), 'build/mix.wav'])
print('ok', TOT)
