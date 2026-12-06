# Full soundtrack for HOOK + MAIN + OUTRO (rendered as three separate videos, joined afterwards).
# Usage: python3 audio_full.py -> build/full_mix.wav (+ build/mix_hook.wav, build/mix_main.wav, build/mix_outro.wav slices)
import json, os, subprocess, wave, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(here, 'build')
src = open(os.path.join(here, 'audio.py')).read(); head = src[:src.index("vo = C['vo']")]
G = {'__file__': os.path.join(here, 'audio.py')}; exec(head, G)
SR = G['SR']; C = G['C']
HOOK = 267 / 60; MAIN = 1237 / 60; OUTRO = 426 / 60; OFF = HOOK; O2 = HOOK + MAIN; TOT = O2 + OUTRO
T = TOT; N = int(T * SR); G['N'] = N; G['T'] = T
add = G['add']; g = lambda k: G[k]
kick, clap, hat, pluck, bass, pad, noise_sweep, boom, ching, pop, tick, thud, click = [g(k) for k in 'kick clap hat pluck bass pad noise_sweep boom ching pop tick thud click'.split()]
bellshop, hiss, squeal, slide, step, clink, whistle, tock, rumble = [g(k) for k in 'bellshop hiss squeal slide step clink whistle tock rumble'.split()]
E8, BAR, mtof, tl, onepole, env, rng = G['E8'], G['BAR'], G['mtof'], G['tl'], G['onepole'], G['env'], G['rng']
vo = [OFF + v for v in C['vo']]
def gulp():
    n = int(.16 * SR); t = tl(n); f = 260 + 500 * np.exp(-t * 25); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 18) * .6
def scratch():
    n = int(.45 * SR); t = tl(n); x = rng.standard_normal(n); f = 3000 * np.exp(-t * 6) + 200
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * .25 * np.exp(-t * 3) + onepole(x, .3) * np.exp(-t * 5) * .4
def harp(t0, notes, g=.6):
    for i, m in enumerate(notes): add(M, t0 + i * .045, pluck(m, .9), g, -.6 + 1.2 * i / len(notes))

# ---------- music ----------
M = np.zeros((N, 2)); CH = [(48, [48, 52, 55]), (41, [41, 45, 48]), (45, [45, 48, 52]), (43, [43, 47, 50])]; ARP = [0, 2, 1, 2, 0, 2, 1, 2]
for b in range(int(T / E8) + 1):
    t = b * E8; bar = int(t // BAR); root, tri = CH[bar % 4]; pos = b % 8
    if t > TOT - .3: break
    hook = t < OFF; dream = O2 <= t < O2 + 5.75; real = t >= O2 + 5.75
    if real: continue
    tense = hook or (OFF + 8.2 <= t < OFF + 15.6)
    if not dream:
        if pos in (0, 4): add(M, t, kick(.55 if hook else .5))
        if pos in (2, 6): add(M, t, clap(), .25)
        add(M, t, hat(), .35, .3)
        if pos % 2 == 0: add(M, t, bass(root - 12, E8 * 1.6), .7)
    m = tri[ARP[pos] % 3] + (12 if pos in (3, 7) else 0)
    add(M, t, pluck(m + 12 + (1 if tense and pos == 5 else 0) + (12 if dream else 0), .5 if dream else .35), .55 if dream else .8, -.3 if pos % 2 else .3)
    if tense and pos % 2 == 1: add(M, t, pluck(m + 24, .15), .3, .5)
    if pos == 0 and (OFF + 15.6 <= t < O2 or dream): add(M, t, pad([x + 12 for x in tri], BAR), .9)
add(M, OFF + 5.75, noise_sweep(.5, 400, 6000, .25), 1); add(M, OFF + 5.95, pad([60, 64, 67, 72], 2.0), 1.4)
add(M, O2 + 5.95, pad([57, 60, 64], 1.1), 1.0)   # wistful chord back in reality
# ---------- SFX ----------
X = np.zeros((N, 2))
# hook
add(X, 0.0, boom(.9), 1); add(X, 0.0, ching(), .35); add(X, .05, noise_sweep(1.8, 200, 5000, .35), 1)
for k in np.arange(0, 1.8, .5): add(X, k, tock(int(k * 2) % 2 == 0), .5, .4)
add(X, 1.74, noise_sweep(.25, 800, 6000, .25), 1)
for k in np.arange(2.0, 2.55, .035): add(X, k, tick(), .35, .2)
add(X, 2.56, thud(), .8); add(X, 2.56, click(), .5)
add(X, 3.48, noise_sweep(.25, 800, 6000, .3), 1); add(X, 3.66, pop(), .7); add(X, 3.66, boom(.5, .8), 1)
for i in range(3): add(X, 3.75 + i * .1, pop(), .4, -.5 + i * .5)
add(X, OFF - .2, noise_sweep(.3, 600, 6000, .3), 1)
# main (same events as audio.py, shifted)
o = OFF
add(X, o + 0.0, rumble(2.2), .6); add(X, o + .9, squeal(1.2), 1, -.3); add(X, o + 1.6, hiss(1.2), .8, -.4); add(X, o + 2.1, slide(), .7, -.2)
for k in np.arange(2.75, 4.5, .26): add(X, o + k, step(.5), 1, -.2 + .1 * ((k * 4) % 2))
add(X, o + 4.5, bellshop(), .7, .2); add(X, o + 4.5, slide(), .4)
for k in np.arange(4.6, 5.7, .26): add(X, o + k, step(.45), 1)
add(X, o + 5.95, ching(), .35)
for c in range(4): add(X, o + 8.2 + c * 1.1 + .25, clink(), .9, .3); add(X, o + 8.2 + c * 1.1 + .9, clink(), .6, .3)
for i in range(3): add(X, o + 8.5 + i * .35, pop(), .5, -.5 + i * .5)
for k in np.arange(8.2, 11.7, .5): add(X, o + k, tock(int(k * 2) % 2 == 0), .7, .4)
add(X, o + 11.7, whistle(.7), .8, -.4)
add(X, o + 13.75, clink(), .8); add(X, o + 13.7, noise_sweep(.35, 600, 5000, .3), 1)
for k in np.arange(13.8, 15.4, .14): add(X, o + k, step(.55), 1, -.3 + .6 * ((k * 7) % 2 > 1))
add(X, o + 14.3, whistle(1.0), 1, -.5); add(X, o + 14.4, hiss(.8), .5, -.5)
add(X, o + 15.45, slide(), .7); add(X, o + 15.6, rumble(MAIN - 15.6), .55)
add(X, vo[2] + .2, ching(), .6); add(X, vo[2] + .2, pop(), .5); add(X, vo[2] + 1.7, pop(), .4)
for s_ in (2.7, 4.5, 5.7, 8.2, 10.0, 11.7, 13.6, 14.5, 15.6): add(X, o + s_ - .12, noise_sweep(.25, 800, 6000, .25), 1)
# outro: dream in, grab, gulps, record scratch back to reality
harp(O2 - .05, [72, 76, 79, 84, 88, 91, 96], .5); add(X, O2, noise_sweep(.6, 2000, 9000, .2), 1)
add(X, O2 + .1, pop(), .4); add(X, O2 + 1.0, pop(), .7); add(X, O2 + 1.05, ching(), .45)
add(X, O2 + 1.83, noise_sweep(.25, 800, 6000, .25), 1); add(X, O2 + 1.95, rumble(3.8), .35)
for k in (2.75, 3.65, 4.6): add(X, O2 + k, gulp(), .8)
add(X, O2 + 2.0, ching(), .3)
add(X, O2 + 5.72, scratch(), 1); add(X, O2 + 5.75, thud(), .7); add(X, O2 + 5.75, rumble(OUTRO - 5.75), .45)
# ---------- voice ----------
V = np.zeros(N)
def put(f, s):
    w = wave.open(os.path.join(here, 'voice', f)); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
    if w.getnchannels() == 2: a = a.reshape(-1, 2).mean(1)
    if w.getframerate() != SR: a = np.interp(np.arange(0, len(a), w.getframerate() / SR), np.arange(len(a)), a)
    j = int(s * SR); V[j:j + len(a)] += a[:N - j]
put('h0.wav', .05)
for i, s in enumerate(vo): put(f'v{i}.wav', s)
put('o0.wav', O2 + .3)
G['M'] = M; G['X'] = X; G['V'] = V; G['wave'] = wave
tail = src[src.index("def wr(name, x):"):]
tail = tail.replace("OUT = os.environ.get('MIXOUT', 'mix.wav')", "OUT = 'full_mix.wav'").replace("print('mix ok', round(T, 2), 's')", "")
exec(tail, G)
for name, a, d in (('hook', 0, HOOK), ('main', OFF, MAIN), ('outro', O2, OUTRO)):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(B, 'full_mix.wav'), '-ss', f'{a:.4f}', '-t', f'{d + .05:.4f}', os.path.join(B, f'mix_{name}.wav')], check=True)
print('full mix ok', round(TOT, 3), 's', 'offsets', round(OFF, 4), round(O2, 4))
