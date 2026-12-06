# Reel 46 mix: own synthesized lo-fi boom-bap + event SFX + voice -> build/mix.wav (-14 LUFS)
import json, subprocess, math, numpy as np
from scipy.signal import butter, sosfilt
SR = 48000
rng = np.random.default_rng(46)
cues = json.loads(subprocess.run(['node', '-e', "global.window={};require('./cues.js');console.log(JSON.stringify(window.CUES))"], capture_output=True, text=True).stdout)
TOT, SS, S, LEAD = cues['total'], cues['ss'], cues['sub'], cues['lead']
n = int(TOT * SR); tt = np.arange(n) / SR
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def env(L, a, d): t = np.arange(L) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)
def noise(L): return rng.standard_normal(L)
def put(buf, x, t, g=1.0):
    s = int(t * SR)
    if s < 0: x = x[-s:]; s = 0
    e = min(len(buf), s + len(x))
    if e > s: buf[s:e] += x[:e - s] * g
def jsR(k): v = math.sin(k * 127.1 + 311.7) * 43758.5453; return v - math.floor(v)

# ---------- instruments ----------
def kick():
    L = int(.45 * SR); t = np.arange(L) / SR; f = 46 + 70 * np.exp(-t / .045)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(L, .002, .23) + .25 * lp(noise(L), 3000) * env(L, .0005, .006)
def snare():
    L = int(.32 * SR); return .55 * bp(noise(L), 900, 6000) * env(L, .001, .11) + .45 * np.sin(2 * np.pi * 185 * np.arange(L) / SR) * env(L, .001, .06)
def hat(open_=False):
    L = int((.22 if open_ else .06) * SR); return hp(noise(L), 7000) * env(L, .0005, .08 if open_ else .018)
def keys(freqs, dur):
    L = int(dur * SR); t = np.arange(L) / SR; y = np.zeros(L)
    for f in freqs:
        for h, a in ((1, 1), (2, .45), (3, .22), (4, .12), (5, .05)): y += a * np.sin(2 * np.pi * f * h * t * (1 + .0015 * h)) * np.exp(-t * (1.6 + h * .9))
    y *= np.minimum(1, t / .006); y *= (1 + .08 * np.sin(2 * np.pi * 4.5 * t))  # wow
    return lp(y, 2600) / len(freqs)
def bass(f, dur):
    L = int(dur * SR); t = np.arange(L) / SR
    y = np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * 2 * f * t)
    return lp(y, 400) * np.minimum(1, t / .01) * np.minimum(1, (dur - t) / .05).clip(0)
nf = lambda m: 440 * 2 ** ((m - 69) / 12)
BPM = 90; B = 60 / BPM; BAR = 4 * B
CH = [(50, [62, 65, 69, 72]), (46, [58, 62, 65, 69]), (41, [57, 60, 65, 69]), (48, [55, 60, 64, 67])]  # Dm Bb F C
drums = np.zeros(n); mus = np.zeros(n); K, SN, HC, HO = kick(), snare(), hat(), hat(True)
end_drums = S['ans']
nbars = int(TOT / BAR) + 1
for b in range(nbars):
    t0 = b * BAR; root, ch = CH[b % 4]
    half = SS[3] <= t0 < SS[4] - .01  # 1962 section: half-time, older feel
    for i, kt in enumerate([0, 1.5, 2.5] if not half else [0, 2.75]):
        tk = t0 + kt * B
        if tk < end_drums: put(drums, K, tk, .95)
    for st in ([1, 3] if not half else [2]):
        tk = t0 + st * B
        if tk < end_drums: put(drums, SN, tk, .6)
    for h in range(8 if b * BAR < S['smooth'] or b * BAR > SS[8] else 16):
        step = (8 if b * BAR < S['smooth'] or b * BAR > SS[8] else 16)
        th = t0 + h * BAR / step + (.03 if h % 2 else 0)
        if th < end_drums: put(drums, HO if (h == step - 2 and b % 2) else HC, th, .22 if h % 2 else .3)
    # keys: stab on 1 and the "and" of 2
    for kt, g in ((0, .5), (1.5, .32), (3, .26)): put(mus, keys([nf(m) for m in ch], 1.6), t0 + kt * B, g)
    # bass enters at the first stamp
    if t0 + BAR > S['rad']:
        for kt, d, f in ((0, 1.4, root), (1.5, .9, root), (2.5, 1.3, root + (7 if b % 2 else 3))):
            tb = t0 + kt * B
            if tb >= S['rad'] - .05 and tb < end_drums + .5: put(mus, bass(nf(f - 12), d * B), tb, .55)
# vinyl crackle
crk = np.zeros(n); idx = rng.integers(0, n, int(TOT * 22)); crk[idx] = rng.uniform(-1, 1, len(idx)) ** 3
crk = hp(crk, 1500) * 1.2 + .012 * lp(noise(n), 900)
# 1962: tape-old filter on music
m62 = (tt >= SS[3]) & (tt < SS[4]); mus[m62] = (bp(mus, 300, 2600))[m62] * 1.3; drums[m62] = bp(drums, 120, 3000)[m62]
# outro: drums cut at the answer, keys ring out
music = drums * .9 + mus + crk
# ---------- SFX ----------
fx = np.zeros(n)
def thump(t, g=1):
    L = int(.5 * SR); tt_ = np.arange(L) / SR
    x = np.sin(2 * np.pi * (60 + 90 * np.exp(-tt_ / .03)) * tt_) * env(L, .001, .14) + .9 * lp(noise(L), 1800) * env(L, .0005, .03)
    put(fx, x, t, g)
def whoosh(t, d=.45, g=.6, lo=400, hi=5000):
    L = int(d * SR); x = bp(noise(L), lo, hi); e = np.sin(np.pi * np.arange(L) / L) ** 2.5; put(fx, x * e, t - d * .6, g)
def tear(t, d=.5, g=.6):
    L = int(d * SR); x = np.zeros(L); k = rng.integers(0, L, int(d * 900)); x[k] = rng.uniform(-1, 1, len(k))
    x = bp(lp(x, 7000) + .25 * noise(L), 700, 9000) * (np.linspace(1, .3, L) ** 1.5); put(fx, x, t, g)
def clank(t, g=.4):
    L = int(.6 * SR); tt_ = np.arange(L) / SR
    x = sum(np.sin(2 * np.pi * f * tt_) * np.exp(-tt_ * dk) for f, dk in ((310, 9), (742, 12), (1210, 16), (1890, 22))) + .6 * bp(noise(L), 1500, 6000) * env(L, .0005, .01)
    put(fx, x / 3, t, g)
def click(t, g=.35):
    L = int(.03 * SR); put(fx, hp(noise(L), 2500) * env(L, .0002, .004), t, g)
def typer(t, k=8, g=.3):
    for i in range(k): click(t + i * .055 + rng.uniform(0, .02), g * rng.uniform(.6, 1))
def ching(t, g=.5):
    L = int(1.4 * SR); tt_ = np.arange(L) / SR
    x = sum(a * np.sin(2 * np.pi * f * tt_) * np.exp(-tt_ * dk) for f, a, dk in ((2093, 1, 3), (3136, .7, 4), (4186, .5, 5), (5274, .3, 7)))
    put(fx, x * .5, t, g); put(fx, bp(noise(int(.25 * SR)), 300, 2500) * env(int(.25 * SR), .002, .07), t - .12, g * .7)
def shutter(t, g=.4):
    click(t, g); L = int(.35 * SR); tt_ = np.arange(L) / SR; put(fx, np.sin(2 * np.pi * (2500 + 3000 * tt_) * tt_) * env(L, .02, .12) * .15, t, g)
def scratch(t, g=.45, d=.32):
    L = int(d * SR); tt_ = np.arange(L) / SR; f = 300 + 900 * np.abs(np.sin(2 * np.pi * 3 / d * tt_))
    x = bp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) + .5 * noise(L), 300, 4000) * np.sin(np.pi * tt_ / d)
    put(fx, x, t, g)
def riser(t_end, d=1.1, g=.35):
    L = int(d * SR); tt_ = np.arange(L) / SR; x = bp(noise(L), 1200, 9000) * (tt_ / d) ** 2.2
    x += .4 * np.sin(2 * np.pi * np.cumsum(200 + 900 * (tt_ / d) ** 2) / SR) * (tt_ / d) ** 2
    put(fx, x, t_end - d, g)
def ticks(t0, t1, g=.25):
    t = t0; k = 0
    while t < t1: click(t, g * (.6 + .4 * ((t - t0) / (t1 - t0)))); t += .11 * (1 - .75 * (t - t0) / (t1 - t0)); k += 1
def projector(t0, t1, rate, g=.22):
    t = t0
    while t < t1: click(t, g); put(fx, lp(noise(int(.02 * SR)), 900) * .3, t, g); t += 1 / rate

# hook: paper burst + stamp from frame 1
tear(0.0, .9, .7); thump(0.02, 1.0); typer(.35, 7)
whoosh(3.05, .5, .55)  # leap
tear(3.4, .6, .45)
thump(S['rad'], 1.0); scratch(S['rad'] - .02, .3)
whoosh(S['bittasi'] - .05, .35, .35); scratch(S['spider'], .5, .3)
tear(SS[2], .55, .7); whoosh(SS[2] + .1, .4, .4)
thump(S['radet2'], .8)
whoosh(SS[3] + .15, .35, .8, 300, 7000)
for i in range(6): clank(SS[3] + .1 + i * B * 2, .5)
typer(S['quote'] - .9, 9); [thump(S['quote'] + i * .16, .35) for i in range(4)]
whoosh(S['oxirgi'], .6, .4); thump(S['oxirgi'] + .45, .9)
shutter(SS[4], .7); thump(SS[4] + .02, .5)
thump(S['c12'] - .2, .6); typer(S['c12'], 8); typer(S['y2021'], 9)
ticks(S['mln'] - 1.1, S['mln'] + .4, .3); thump(S['mln'] + .4, .9); ching(S['mln'] + .42, .7); thump(S['mln'] + .8, .6)
for i in range(9):
    ft = S['y2021'] + .35 + i * .42 + jsR(i) * .25
    if ft < SS[5]: shutter(ft, .45)
tear(SS[5], .5, .6); whoosh(SS[5] + .1, .7, .5, 200, 3000)
typer(S['kem'], 12); riser(S['q40'] - .35, .9, .3); thump(S['q40'] - .3, .8)
tear(SS[6], .45, .6)
projector(SS[6], S['smooth'], 12, .28); riser(S['smooth'], .8, .3); scratch(S['smooth'] - .05, .4, .35); projector(S['smooth'], SS[7], 24, .14)
whoosh(SS[7] + .05, .55, .7, 200, 6000)
ticks(SS[7] + .35, S['mlrd'] + .3, .25); thump(S['mlrd'] + .3, 1.0); ching(S['mlrd'] + .32, .8)
thump(S['mlrd'] + .9, .5)
tear(SS[8], .5, .6)
thump(S['ha'], .6); thump(S['ha'] + .35, .6)
riser(S['ans'], 1.2, .4); thump(S['ans'], 1.1); scratch(S['ans'] + .02, .4, .3)
dive = SS[8] + (5.5 - 1.4) / ((8 - 1.4 - .05) / (TOT - SS[8]))
tear(dive, 1.0, .8); whoosh(TOT - .05, .5, .6)
# ---------- mix ----------
def load(p):
    a = ['ffmpeg', '-nostdin', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(a, capture_output=True).stdout, np.float32).astype(np.float64)
voice = np.zeros(n); v = load('voice/v1.wav'); put(voice, v, LEAD)
e = np.abs(voice); k = int(.08 * SR); e = np.convolve(e, np.ones(k) / k, 'same'); e = np.convolve(e, np.ones(k) / k, 'same')
duck = 1 - .55 * np.clip(e / (e.max() + 1e-9) * 3.2, 0, 1)
music = music / (np.abs(music).max() + 1e-9); fx = fx / (np.abs(fx).max() + 1e-9)
fade = np.ones(n); fo = int(.3 * SR); fade[-fo:] = np.linspace(1, .7, fo)
mix = voice / (np.abs(voice).max() + 1e-9) * 1.0 + music * .33 * duck * fade + fx * .42 * (.75 + .25 * duck)
mix = np.tanh(mix * 1.1) / 1.1
st = np.stack([mix, mix], 1).astype(np.float32)
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', 'build/pre.wav'], input=st.tobytes())
r = subprocess.run(['ffmpeg', '-nostdin', '-i', 'build/pre.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'build/pre.wav', '-af', af, '-ar', str(SR), 'build/mix.wav'])
print('ok', TOT)
