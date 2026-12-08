# Reel 49 mix: voice + CC0 music/SFX (Freesound) -> build/mix.wav (-14 LUFS)
# MUSIC=<file> MOFF=<seconds> python3 audio.py   (default: track 1 "Eyes"); NOMUSIC=1 -> voice + SFX only
import json, subprocess, os, numpy as np
SR = 48000
def load(p, ss=0, t=None):
    a = ['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(ss)] + (['-t', str(t)] if t else []) + ['-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(a, capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
cues = json.loads(subprocess.run(['node', '-e', "global.window={};require('./cues.js');console.log(JSON.stringify(window.CUES))"], capture_output=True, text=True).stdout)
TOT, S = cues['total'], cues['sub']
n = int(TOT * SR)
mix = np.zeros((n, 2), np.float32)
voice = load('voice/vo.wav'); vl = min(len(voice), n)

# ---- music bed (looped with crossfade if short) ----
MUSIC = os.environ.get('MUSIC', 'music/music.mp3'); MOFF = float(os.environ.get('MOFF', '130'))
m = load(MUSIC, MOFF)
while len(m) < n:
    x = int(1.5 * SR); r = load(MUSIC, 0); w = np.linspace(0, 1, x)[:, None]
    m = np.concatenate([m[:-x], m[-x:] * (1 - w) + r[:x] * w, r[x:]])
m = m[:n]
env = np.abs(voice[:vl, 0]); k = int(.08 * SR)
env = np.convolve(env, np.ones(k) / k, 'same'); env = np.convolve(env, np.ones(k) / k, 'same')
env = np.pad(env / (env.max() + 1e-9), (0, n - vl))
duck = 1 - .6 * np.clip(env * 3.2, 0, 1)
tt = np.arange(n) / SR
g = np.ones(n)
g *= np.interp(tt, [0, 2.6, 3.4], [.55, .55, 1])                                   # under the phone voice
g *= np.interp(tt, [S['ochdi'], S['ochdi'] + .25, S['ochsam'] - .05, S['ochsam']], [1, 0, 0, 1])  # warp: music cut
g *= np.interp(tt, [S['million'] - .1, S['million'], S['million'] + 2.5, S['reklama']], [1, 1.35, 1.35, 1])
g *= np.interp(tt, [TOT - .6, TOT], [1, .55])
if os.environ.get('NOMUSIC') != '1': mix += m * (10 ** (-10 / 20)) * (duck * g)[:, None]
mix[:vl] += voice[:vl]

cache = {}
def sfx(name, t, db=0, align='onset', dur=None, fadeout=.4):
    if name not in cache: cache[name] = load(f'sfx/{name}.wav')
    a = cache[name]
    if dur: a = a[:int(dur * SR)].copy(); f = int(min(fadeout, dur) * SR); a[-f:] *= np.linspace(1, 0, f)[:, None]
    lv = np.abs(a[:, 0]); off = int(np.argmax(lv > lv.max() * (.8 if align == 'peak' else .05)))
    s = int(t * SR) - off
    if s < 0: a = a[-s:]; s = 0
    e = min(n, s + len(a))
    if e > s: mix[s:e] += a[:e - s] * 10 ** (db / 20)
E = [
    # hook: phone with the millionaire
    ('hitbass', 0, -8), ('shimmer', .1, -18), ('ping', 1.2, -15), ('imp3', S['agar'], -12, 'peak'),
    ('swipe', 7.55, -10), ('wh2', S['y2026'], -13, 'peak'),
    # couch, scrolling reels
    ('swipe', 9.6, -17), ('swipe', 10.7, -17), ('wh3', S['lenta'], -14, 'peak'), ('wh2', 14.0, -16, 'peak'), ('shimmer', S['qani'], -14),
    # time warp
    ('glitchhit', S['ochdi'], -8), ('datamosh', S['ochdi'] + .05, -15, 'onset', .7, .2), ('subdrop', S['ochdi'] + .72, -7),
    ('rewind', S['ochdi'] + 1.0, -8), ('riser', S['ochsam'] - .05, -9, 'peak'), ('page', S['ochdi'] + 1.3, -14), ('page', S['ochdi'] + 1.75, -14),
    ('imp4', S['ochsam'], -6, 'peak'), ('sparkle', S['ochsam'] + .05, -15),
    # 2015 morning
    ('birds', S['ochsam'] + .1, -21, 'onset', 6, 2), ('alarm', S['ochsam'] + .4, -24, 'onset', 1.6, .5),
    ('slide', S['qolim'], -12), ('slide', S['qolim'] + .55, -12),
    # nights of coding + mum
    ('wh1', S['tun'], -15, 'peak'), ('typing', S['tun'] + .15, -15, 'onset', 2.0, .4), ('door', S['onam'], -11), ('sent', S['onam'] + .25, -13),
    # 2016 first order
    ('wh1', S['y2016'], -15, 'peak'), ('ding', S['buyurtma'], -8), ('coin', S['buyurtma'] + .12, -12), ('sparkle', S['shirin'], -12),
    # 2017 first job
    ('wh1', S['y2017'], -15, 'peak'), ('cash', S['maosh'] - .05, -13), ('laugh', S['kul'], -11),
    # 2020 remote
    ('wh1', S['y2020'], -15, 'peak'), ('ping', S['uyda'], -11), ('cash', S['oyiga'], -9), ('imp3', S['kulmaydi'], -10, 'peak'),
    # 2022 AI panic
    ('glitch', S['y2022'], -8), ('hitbass', S['ai'], -7), ('datamosh', S['qorqdi'], -13, 'onset', 1.0, .3),
    *[('heart', S['qorqdi'] + .3 + .62 * i, -7) for i in range(4)],
    # own company
    ('imp4', S['ketdim'], -7, 'peak'), ('shimmer', S['ketdim'] + .05, -15), ('sent', S['uch'], -12),
    # growth
    ('ffwd', S['m10'] + .1, -15, 'onset', 3.6, .6), ('ping', S['m10'], -11), ('ping', S['m1000'], -10), ('ping', S['m10000'], -9),
    ('riser', S['jamoa'], -12, 'peak'), ('wh3', S['jamoa'], -12, 'peak'), ('imp5', S['jamoa'], -11, 'peak'),
    # 2027 million
    ('wh2', S['y2027'], -13, 'peak'), ('riserhit', S['million'], -9, 'peak'), ('imp3', S['million'], -5, 'peak'),
    ('confetti', S['million'] + .02, -8), ('cheer', S['million'] + .1, -15, 'onset', 3.0, 1.0),
    # ad in someone's feed
    ('wh2', S['reklama'], -12, 'peak'), ('ping', S['reklama'] + .35, -12), ('wh3', 74.9, -16, 'peak'),
    ('imp5', S['vaqt'], -8, 'peak'), ('subdrop', S['vaqt'], -12), ('shimmer', S['lekin'] + .3, -16),
    # question + loop
    ('imp3', S['siz'], -11, 'peak'), ('sent', S['bitta'] + .6, -12), ('wh2', TOT - .15, -12, 'peak'),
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
