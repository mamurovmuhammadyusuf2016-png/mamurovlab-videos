# Reel 53 mix -> build/mix.wav (-14 LUFS)
# Music: lazy lofi on the sofa -> silence + heartbeat + ticks on the countdown -> energetic track from the jump.
# Layers: narration (voice/vo.wav), Flow clips' own sound (build/clipaud.wav, ducked), SFX (CC0, ../49-it-2015/sfx) + synthesized ticks.
import json, subprocess, os, numpy as np
SR = 48000; A = '../49-it-2015'
def load(p, ss=0, t=None):
    a = ['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(ss)] + (['-t', str(t)] if t else []) + ['-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(a, capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
TOT = json.load(open('build/seg.json'))['total']; V = json.load(open('build/vo.json'))
n = int(TOT * SR); mix = np.zeros((n, 2), np.float32); tt = np.arange(n) / SR
def put(a, t, db=0):
    s = int(t * SR)
    if s < 0: a = a[-s:]; s = 0
    e = min(n, s + len(a))
    if e > s: mix[s:e] += a[:e - s] * 10 ** (db / 20)
voice = load('voice/vo.wav'); vl = min(len(voice), n)
env = np.abs(voice[:vl, 0]); k = int(.08 * SR)
env = np.convolve(env, np.ones(k) / k, 'same'); env = np.convolve(env, np.ones(k) / k, 'same')
env = np.pad(env / (env.max() + 1e-9), (0, n - vl)); duck = 1 - .6 * np.clip(env * 3.2, 0, 1)
CUT, DROP = V['teskari'][0] - .1, 22.88
# part 1: lofi groove (from its full section at 19 s), fades out into the countdown
m1 = load(f'{A}/music/7_lofi_chill.mp3', 19.0, CUT + 1.0)[:n]; m1 = np.pad(m1, ((0, n - len(m1)), (0, 0)))
g1 = np.interp(tt, [0, CUT - .25, CUT + .3], [1, 1, 0])
# part 2: energetic track, its first downbeat on the jump
m2 = load(f'{A}/music/6_epic_synth.mp3', 0.07, TOT - DROP + .1); m2 = np.pad(m2, ((int(DROP * SR), 0), (0, 0)))[:n]
m2 = np.pad(m2, ((0, n - len(m2)), (0, 0)))
g2 = np.interp(tt, [0, DROP - .01, DROP, TOT - .5, TOT], [0, 0, 1, 1, .7])
if os.environ.get('NOMUSIC') != '1':
    mix += m1 * (10 ** (-13 / 20)) * (g1 * duck)[:, None]
    mix += m2 * (10 ** (-14 / 20)) * (g2 * (1 - .5 * (1 - duck)))[:, None]
# Flow clips' own sound (sighs, cushions, finger ticks, footsteps), under the voice
ca = load('build/clipaud.wav')[:n]; ca = np.pad(ca, ((0, n - len(ca)), (0, 0)))
mix += ca * (10 ** (-9 / 20)) * (1 - .75 * (1 - duck))[:, None]
mix[:vl] += voice[:vl]
cache = {}
def sfx(name, t, db=0, align='onset', dur=None, fadeout=.4):
    if name not in cache: cache[name] = load(f'{A}/sfx/{name}.wav')
    a = cache[name]
    if dur: a = a[:int(dur * SR)].copy(); f = int(min(fadeout, dur) * SR); a[-f:] *= np.linspace(1, 0, f)[:, None]
    lv = np.abs(a[:, 0]); off = int(np.argmax(lv > lv.max() * (.8 if align == 'peak' else .05)))
    put(a, t - off / SR, db)
def tick(t, db=-14, f0=2400):
    L = int(.06 * SR); x = np.arange(L) / SR
    w = (np.sin(2 * np.pi * f0 * x) * .6 + np.random.default_rng(1).normal(0, .4, L)) * np.exp(-x * 90)
    put(np.stack([w, w], 1).astype(np.float32), t, db)
def boom(t, db=-8):   # low punch for the stamp
    L = int(.5 * SR); x = np.arange(L) / SR; f = 120 * np.exp(-x * 9) + 45
    w = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 7)
    put(np.stack([w, w], 1).astype(np.float32), t, db)
E = [('imp3', 0.0, -15, 'peak'), ('wh1', 3.2, -17, 'peak'),
     ('ding', V['sport'][0] + .25, -17),
     ('swipe', V['ertaga'][0] - .05, -15), ('swipe', V['charchadim'][0] - .05, -15), ('swipe', V['vaqt'][0] - .05, -15),
     ('wh2', 10.7, -16, 'peak'), ('subdrop', V['tog'][0] + .5, -12),
     ('riser', V['zina'][0] - .05, -16, 'peak'), ('shimmer', V['zina'][0], -15), ('sparkle', V['zina'][0] + .75, -16),
     ('wh1', 17.2, -18, 'peak'),
     ('riser', V['turing'][0] - .05, -12, 'peak'), ('imp4', DROP, -8, 'peak'), ('riserhit', DROP, -14, 'peak'), ('wh3', DROP + .05, -14),
     ('wh2', 25.13, -17, 'peak'), ('ding', V['faqat'][0] + .1, -18),
     ('wh1', 30.45, -18, 'peak'), ('sent', V['yubor'][0] + .4, -14), ('slide', V['savol'][0] - .05, -17),
     ('ping', V['savol'][0] + .5, -19), ('ping', V['savol'][0] + .65, -19), ('ping', V['savol'][0] + .8, -19),
     ('imp3', V['besh'][0], -13, 'peak'), ('ding', V['besh'][0] + .05, -14), ('wh2', TOT - .2, -16, 'peak')]
for e in E: sfx(*e)
boom(10.35, -6); sfx('glitchhit', 10.35, -16)
# the 5-second ring ticks while "agar besh soniyada qimirlamasangiz"
for i in range(5): tick(V['agar'][0] + i * .31, -20)
# countdown: heartbeat bed + a tick on every number, rising in pitch
for i, kk in enumerate(['n5', 'n4', 'n3', 'n2', 'n1']): tick(V[kk][0] - .02, -10 + i, 1800 + 250 * i)
for i in range(7): sfx('heart', CUT + .3 + i * .62, -10 + i * .6, 'peak')
mix = np.clip(mix, -1, 1)
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', 'build/pre.wav'], input=mix.tobytes())
r = subprocess.run(['ffmpeg', '-nostdin', '-i', 'build/pre.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
mj = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={mj['input_i']}:measured_TP={mj['input_tp']}:measured_LRA={mj['input_lra']}:measured_thresh={mj['input_thresh']}:offset={mj['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'build/pre.wav', '-af', af, '-ar', str(SR), 'build/mix.wav'])
print('ok', TOT)
