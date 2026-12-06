# Reel 47 mix: own synthesized dark phonk/trap (140 BPM, half-time) + event SFX + voice -> build/mix.wav (-14 LUFS)
import json, subprocess, math, numpy as np
from scipy.signal import butter, sosfilt
SR = 48000
rng = np.random.default_rng(47)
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
nf = lambda m: 440 * 2 ** ((m - 69) / 12)

# ---------- instruments ----------
def kick():
    L = int(.4 * SR); t = np.arange(L) / SR; f = 50 + 120 * np.exp(-t / .03)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(L, .001, .16) + .3 * lp(noise(L), 4000) * env(L, .0005, .005)
def clap():
    L = int(.3 * SR); x = np.zeros(L)
    for d in (0, .011, .023): put(x, bp(noise(int(.2 * SR)), 900, 5000) * env(int(.2 * SR), .0005, .05), d)
    return x * .6
def hat(open_=False):
    L = int((.2 if open_ else .05) * SR); return hp(noise(L), 8000) * env(L, .0005, .07 if open_ else .012)
def e808(f, dur, glide=0):
    L = int(dur * SR); t = np.arange(L) / SR; ff = f * (1 + glide * np.clip(t / .12, 0, 1))
    y = np.sin(2 * np.pi * np.cumsum(ff) / SR); y = np.tanh(2.2 * y) / np.tanh(2.2)
    return lp(y, 900) * np.minimum(1, t / .004) * np.exp(-t / (dur * .9))
def cowbell(f, d=.28):
    L = int(d * SR); t = np.arange(L) / SR
    y = np.sign(np.sin(2 * np.pi * f * t)) + np.sign(np.sin(2 * np.pi * f * 1.48 * t))
    return bp(y, 600, 4200) * env(L, .001, .07) * .5
def pad(freqs, dur):
    L = int(dur * SR); t = np.arange(L) / SR; y = np.zeros(L)
    for f in freqs:
        for dt in (-.004, .004): y += np.sin(2 * np.pi * f * (1 + dt) * t) + .3 * np.sin(2 * np.pi * 2 * f * (1 + dt) * t)
    return lp(y, 1400) * np.minimum(1, t / .4) * np.minimum(1, (dur - t) / .4).clip(0) / len(freqs)

BPM = 140; B = 60 / BPM; BAR = 4 * B
PROG = [(40, [52, 55, 59]), (36, [48, 52, 55]), (45, [57, 60, 64]), (35, [47, 51, 54])]  # Em C Am B
BELL = [76, 79, 83, 81, 79, 76, 74, 76]  # phonk cowbell riff (E minor)
drums = np.zeros(n); bass = np.zeros(n); mel = np.zeros(n); pads = np.zeros(n)
KK, CL, HC, HO = kick(), clap(), hat(), hat(True)
def sec(t):  # arrangement state
    if t < SS[1]: return 'intro'
    if S['trak'] - .05 <= t < S['qilma']: return 'stop'
    if SS[3] <= t < S['burst']: return 'rise'
    if SS[6] <= t < SS[8]: return 'low'
    if t >= S['lira']: return 'out'
    return 'full'
for b in range(int(TOT / BAR) + 2):
    t0 = b * BAR; root, ch = PROG[b % 4]
    put(pads, pad([nf(m) for m in ch], BAR + .4), t0 - .2, .5)
    for st in range(16):
        ts = t0 + st * B / 4; s = sec(ts)
        if ts >= TOT: break
        # kick: half-time trap pattern
        if st in (0, 6, 10) and s in ('full', 'intro', 'low') and not (s == 'intro' and st == 10): put(drums, KK, ts, .9)
        if st == 8 and s in ('full', 'low'): put(drums, CL, ts, .55)
        if s == 'full':
            roll = (b % 2 == 1 and st >= 12)
            if roll:
                for r in range(3): put(drums, HC, ts + r * B / 12, .16)
            else: put(drums, HO if st == 14 and b % 4 == 3 else HC, ts, .2 if st % 2 else .26)
        if s in ('full', 'intro', 'low') and st in (0, 3, 6, 10, 14):
            put(bass, e808(nf(root - 12), B * (1.6 if st in (0, 10) else .9), glide=(-.25 if st == 14 else 0)), ts, .8)
        if s in ('full', 'intro') and st % 2 == 0:
            put(mel, cowbell(nf(BELL[(b * 8 + st // 2) % 8])), ts, .28 if s == 'full' else .2)
# "low" twist section: dark filtered music
lowm = (tt >= SS[6]) & (tt < SS[8])
mel[lowm] = 0; pads_l = lp(pads, 500); pads[lowm] = pads_l[lowm] * 1.4; drums[lowm] = lp(drums, 900)[lowm] * .9
music = drums * .85 + bass * .7 + mel + pads * .35
music[(tt >= S['trak'] - .05) & (tt < S['qilma'])] *= .25
# ---------- SFX ----------
fx = np.zeros(n)
def thump(t, g=1):
    L = int(.6 * SR); a = np.arange(L) / SR
    put(fx, np.sin(2 * np.pi * (48 + 110 * np.exp(-a / .03)) * a) * env(L, .001, .18) + .9 * lp(noise(L), 2000) * env(L, .0005, .03), t, g)
def whoosh(t, d=.45, g=.6, lo=400, hi=5000):
    L = int(d * SR); x = bp(noise(L), lo, hi); e = np.sin(np.pi * np.arange(L) / L) ** 2.5; put(fx, x * e, t - d * .6, g)
def tear(t, d=.5, g=.6):
    L = int(d * SR); x = np.zeros(L); k = rng.integers(0, L, int(d * 900)); x[k] = rng.uniform(-1, 1, len(k))
    put(fx, bp(lp(x, 7000) + .25 * noise(L), 700, 9000) * (np.linspace(1, .3, L) ** 1.5), t, g)
def click(t, g=.35):
    L = int(.03 * SR); put(fx, hp(noise(L), 2500) * env(L, .0002, .004), t, g)
def typer(t, k=8, g=.3):
    for i in range(k): click(t + i * .055 + rng.uniform(0, .02), g * rng.uniform(.6, 1))
def ching(t, g=.5):
    L = int(1.2 * SR); a = np.arange(L) / SR
    put(fx, .5 * sum(c * np.sin(2 * np.pi * f * a) * np.exp(-a * dk) for f, c, dk in ((2093, 1, 3), (3136, .7, 4), (4186, .5, 5))), t, g)
def scratch(t, g=.45, d=.3):
    L = int(d * SR); a = np.arange(L) / SR; f = 300 + 900 * np.abs(np.sin(2 * np.pi * 3 / d * a))
    put(fx, bp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) + .5 * noise(L), 300, 4000) * np.sin(np.pi * a / d), t, g)
def riser(t_end, d=1.0, g=.35):
    L = int(d * SR); a = np.arange(L) / SR; x = bp(noise(L), 1200, 9000) * (a / d) ** 2.2
    x += .4 * np.sin(2 * np.pi * np.cumsum(200 + 900 * (a / d) ** 2) / SR) * (a / d) ** 2; put(fx, x, t_end - d, g)
def ticks(t0, t1, g=.25):
    t = t0
    while t < t1: click(t, g * (.6 + .4 * ((t - t0) / (t1 - t0)))); t += .1 * (1 - .75 * (t - t0) / (t1 - t0))
def engine(t0, t1, f0, f1, g=.6, shape=1.0):  # V12-ish: stacked saws with firing-order wobble
    L = int((t1 - t0) * SR); a = np.arange(L) / SR; u = a / (t1 - t0)
    f = f0 + (f1 - f0) * u ** shape; ph = 2 * np.pi * np.cumsum(f) / SR
    y = sum(c * (2 * ((ph * h / (2 * np.pi)) % 1) - 1) for h, c in ((1, 1), (1.5, .5), (2, .45), (3, .25), (6, .12)))
    y *= 1 + .35 * np.sin(ph * 6); y = lp(y, 1600) + .2 * bp(noise(L), 200, 1500)
    y *= np.minimum(1, a / .08) * np.minimum(1, (t1 - t0 - a) / .25).clip(0); put(fx, np.tanh(y * 1.5), t0, g)
def crowd(t, d=1.4, g=.35):
    L = int(d * SR); a = np.arange(L) / SR; x = bp(noise(L), 300, 2500) + .4 * bp(noise(L), 700, 1200)
    put(fx, x * np.sin(np.pi * a / d) ** 1.5, t, g)
def snort(t, g=.5):
    L = int(.5 * SR); put(fx, bp(noise(L), 120, 900) * env(L, .03, .12) * 1.5, t, g)

# S0 hook
thump(0.0, 1.0); tear(0.0, .7, .5); typer(.05, 6)
typer(S['c10'], 5, .25); typer(S['ferr'], 5, .25)
thump(S['c1000'], 1.0); ching(S['c1000'] + .03, .7); scratch(S['c1000'] + .45, .45)
# S1 / S2
tear(SS[1], .55, .65); typer(SS[1] + .5, 10, .25); thump(S['shik'] + .3, .85)
whoosh(SS[2] + .15, .35, .7, 300, 7000); typer(S['javob'], 8, .25)
for i in range(3): thump(S['trak'] + i * .13, .45)
whoosh(S['qilma'] + .05, .35, .4); thump(S['qilma'] + .6, .8); thump(S['qilma'] + .9, .7)  # door slam
# S3 the beast
whoosh(SS[3] + .1, .4, .6); engine(SS[3], S['burst'] + .05, 38, 95, .55, 2.0); riser(S['burst'], 1.0, .45)
thump(S['burst'], 1.3); tear(S['burst'], 1.4, .95); tear(S['burst'] + .1, .9, .6); whoosh(S['burst'] + .15, .7, .6, 150, 3000)
engine(S['burst'], SS[4] + .2, 120, 46, .55, .5); thump(S['zavod'], .8)
# S4 bull
whoosh(SS[4] + .12, .4, .5); snort(SS[4] + .25, .6); typer(S['burj'] - .5, 8, .25); ching(S['burj'], .35); thump(S['burj'] + .3, .8)
# S5 bullring
tear(SS[5], .5, .6); ticks(SS[5] + .5, S['murs'], .22); thump(S['murs'], .9); crowd(S['murs'] - .2, 1.8, .5); typer(S['murs'] + .3, 10, .22)
# S6 / S7 twist
tear(SS[6], .5, .6); scratch(SS[6] + .9, .4); thump(S['yiq'] - .35, .6); thump(S['yiq'], .9)
whoosh(SS[7] + .15, .35, .7, 300, 7000); typer(S['boliv'], 10, .25); ticks(S['b5000'] - .3, S['b5000'] + .6, .25)
riser(S['bekor'], .7, .3); thump(S['bekor'], 1.2); tear(S['sotib'], .6, .6)
# S8 today
tear(SS[8], .5, .6); riser(SS[8], .8, .3); ticks(S['num'] - .2, S['num'] + .8, .28); thump(S['num'] + .8, 1.0); ching(S['num'] + .82, .6)
# S9 question
tear(SS[9], .5, .6); whoosh(SS[9] + .15, .3, .4); whoosh(S['lambo'] + .1, .3, .4); engine(S['lambo'], S['lambo'] + .9, 60, 150, .35, .6)
whoosh(S['izoh'] + .1, .3, .35)
# S10 answer + loop seam
whoosh(SS[10] + .15, .5, .6, 200, 6000); whoosh(S['hamma'] + .1, .3, .4); thump(S['lira'], 1.0); ching(S['lira'] + .02, .5)
thump(TOT - .2, .6); tear(TOT - .3, .35, .35)
# ---------- mix ----------
def load(p):
    a = ['ffmpeg', '-nostdin', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(a, capture_output=True).stdout, np.float32).astype(np.float64)
voice = np.zeros(n); v = load('voice/v1.wav'); put(voice, v, LEAD)
e = np.abs(voice); k = int(.08 * SR); e = np.convolve(e, np.ones(k) / k, 'same'); e = np.convolve(e, np.ones(k) / k, 'same')
duck = 1 - .55 * np.clip(e / (e.max() + 1e-9) * 3.2, 0, 1)
music = music / (np.abs(music).max() + 1e-9); fx = fx / (np.abs(fx).max() + 1e-9)
fade = np.ones(n); fo = int(.25 * SR); fade[-fo:] = np.linspace(1, .75, fo)
mix = voice / (np.abs(voice).max() + 1e-9) * 1.0 + music * .32 * duck * fade + fx * .42 * (.75 + .25 * duck)
mix = np.tanh(mix * 1.1) / 1.1
st = np.stack([mix, mix], 1).astype(np.float32)
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', 'build/pre.wav'], input=st.tobytes())
r = subprocess.run(['ffmpeg', '-nostdin', '-i', 'build/pre.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'build/pre.wav', '-af', af, '-ar', str(SR), 'build/mix.wav'])
print('ok', TOT)
