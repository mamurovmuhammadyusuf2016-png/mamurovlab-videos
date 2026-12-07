# Музыка (Mixkit «Sleepy Cat») + SFX из video/sfx/mixkit + голос -> build/mix.wav (sidechain, -14 LUFS)
import json, os, subprocess, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(here, 'build'); os.makedirs(B, exist_ok=True)
LIB = os.path.join(here, '..', 'sfx')
TL = json.load(open(os.path.join(here, 'timeline.json'))); c = TL['c']; ST = TL['starts']; TOT = TL['total']
SR = 48000; N = int((TOT + .05) * SR)

def dec(path, ch=2):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, ch).astype(np.float64)
_cache = {}
def sfx(name):
    if name not in _cache:
        hit = [os.path.join(r, f) for r, _, fs in os.walk(os.path.join(LIB, 'mixkit')) for f in fs if f.startswith(name + '-') or f.startswith(name + '.')]
        x = dec(sorted(hit)[0]); x = x / (np.max(np.abs(x)) + 1e-9); _cache[name] = x
    return _cache[name]
X = np.zeros((N, 2))
def add(t, name, g=1.0, pan=0.0, dur=None):
    x = sfx(name)
    if dur: n = int(dur * SR); x = x[:n].copy(); f = min(len(x), int(.08 * SR)); x[-f:] *= np.linspace(1, 0, f)[:, None]
    i = int(round(t * SR)); i0 = max(0, -i); x = x[i0:]; i = max(0, i)
    x = x[:N - i]; l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    X[i:i + len(x), 0] += x[:, 0] * g * l; X[i:i + len(x), 1] += x[:, 1] * g * r

POP = ['2357', '2356', '2358']; _k = [0]
def pop(t, g=.45, pan=0): add(t, POP[_k[0] % 3], g, pan); _k[0] += 1
def stampS(t, g=1.0): add(t, '2182', .9 * g); add(t, '2151', .6 * g); add(t - .01, '2364', .35 * g)
def whoosh(t, kind='1490', g=.55): add(t, kind, g)

# --- хук: удар в первом кадре
stampS(0.0, 1.0); add(0.02, '2359', .25)
pop(c['himoya'] - .05); add(c['bu'] - .05, '1464', .35, .3); pop(c['lekin']); pop(c['u'] + .1, .4, .2)
# --- переходы (время начала перехода)
TRS = {1: ('slap', .12, .34), 2: ('whip', .16, .2), 3: ('slap', .1, .3), 4: ('zoom', .22, .26), 5: ('peel', .06, .4), 6: ('whip', .16, .2), 7: ('slap', .1, .32), 9: ('peel', .06, .4), 10: ('slap', .1, .34)}
for k, (kind, pre, post) in TRS.items():
    t0 = ST[k] - pre
    if kind == 'slap': whoosh(t0 - .05, '1490', .45); add(t0 + (pre + post) * .55, '2151', .55); add(t0 + (pre + post) * .55, '2380', .3)
    elif kind == 'whip': whoosh(t0 - .08, '1492', .55)
    elif kind == 'zoom': whoosh(t0 - .2, '1465', .5); add(ST[k] + .02, '871', .4)
    elif kind == 'peel': add(t0, '2384', .6); add(t0 + .05, '2380', .4)
whoosh(TOT - .45, '1492', .5)
# --- 1992: книга (страница в клипе ~lt 0.8, искры ~lt 1.1)
add(ST[1] + .78, '1104', .55); add(ST[1] + 1.05, '3083', .45); pop(c['sakk'] + .05); stampS(c['ming'] + .1, .8); pop(c['ozb'] + .08, .5); stampS(c['qabul'], .9)
# --- 2023
stampS(c['ikki23'] + .1, .8); add(c['ref'] - .1, '1530', .4); pop(c['ref'] + .1, .45)
# --- 128 -> 155: щелчки счётчика с замедлением, затем «дзинь»
k0 = c['bir155'] + .05; ts = sorted({round(k0 + .85 * (1 - (1 - v / 27) ** (1 / 3)), 3) for v in range(28)})
for t in ts: add(t, '1061', .18, dur=.06)
add(k0 + .88, '2018', .45); pop(c['va']); stampS(c['togri'] + .05, .8); pop(c['togri'] + .7, .45)
# --- siz uchun
add(c['ozingiz'] - .05, '3062', .5); stampS(c['ozingiz'], .6); pop(c['ozingiz'] + .45)
# --- ситуации
def badgeS(t): add(t, '2364', .6); add(t, '2143', .45)
badgeS(c['bir']); pop(c['tel'] + .05); pop(c['sizning'] + .1, .4); add(c['uni'] + .12, '2854', .7); stampS(c['uni'] + .15, .7)
badgeS(c['ikki'] + .02); pop(c['ushl'] + .05); add(c['ushl'] + .1, '2839', .45, -.3); pop(c['huquq'] + .1, .4); stampS(c['huquq'] + .75, .7)
pop(c['sudsiz'] + .05); stampS(c['qirq'], .9); add(c['qirq'] + .1, '1063', .3, dur=1.6); stampS(c['ushlab'] + .55, .8)
badgeS(c['uch'] + .02); pop(c['uch'] + .25); pop(c['uyingiz'] + .05, .4); add(c['uch'] + .2, '802', .3, .4, dur=2.2)
add(c['mumkin'], '1485', .75); add(c['mumkin'] + .01, '2364', .6); stampS(c['mumkin'] + .05, .8); add(ST[8] + 1.2, '2177', .7, .3)
pop(c['komp'] + .02); stampS(c['komp'] + .75, .7)
badgeS(c['tort4'] + .02); pop(c['homila'] + .05); pop(c['ishdan'] + .05, .4); stampS(c['konst'] + .1, .9)
# --- финал
pop(c['buz'] + .05); pop(c['prok'] + .05); add(c['saqla'], '2018', .45); pop(c['saqla'], .35)
for i in range(4): add(c['sizda'] + .1 + i * .14, POP[i % 3], .5, (-.5, .5, -.5, .5)[i])
pop(c['sizda'] + .05, .35); add(c['raqam'], '2354', .45)

# --- голос
V = np.zeros((N, 2)); v = dec(os.path.join(here, 'voice', 'v0.wav'), 1)[:, 0]; i = int(TL['VO'] * SR); v = v[:N - i]; V[i:i + len(v)] += v[:, None]
# --- музыка: с начала трека, плавный вход и уход (петля)
M = dec(os.path.join(LIB, 'music', '135-sleepy-cat.mp3'))[:N]; M = np.pad(M, ((0, N - len(M)), (0, 0)))
fi, fo = int(.08 * SR), int(.35 * SR); M[:fi] *= np.linspace(0, 1, fi)[:, None]; M[-fo:] *= np.linspace(1, 0, fo)[:, None]

import wave
def wr(name, x):
    x = np.clip(x, -1, 1); x = (x * 32767).astype(np.int16)
    w = wave.open(os.path.join(B, name), 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes()); w.close()
pk = lambda x: np.max(np.abs(x)) + 1e-9
wr('music.wav', M / pk(M) * .7); wr('sfx.wav', X / pk(X) * .8); wr('voice.wav', V / pk(V) * .9)
pre = os.path.join(B, 'premix.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(B, 'music.wav'), '-i', os.path.join(B, 'voice.wav'), '-i', os.path.join(B, 'sfx.wav'), '-filter_complex',
  '[1:a]asplit=2[vk][vm];[0:a]volume=0.2[m];[m][vk]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=300[md];'
  '[vm]volume=1.0[v];[2:a]volume=0.42[s];[md][v][s]amix=inputs=3:normalize=0,alimiter=limit=0.8:level=false[a]',
  '-map', '[a]', '-ar', '48000', '-ac', '2', pre], check=True)
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', pre, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
ln = f"loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pre, '-af', ln, '-ar', '48000', os.path.join(B, 'mix.wav')], check=True)
print('mix ok', round(TOT, 2), 's')
