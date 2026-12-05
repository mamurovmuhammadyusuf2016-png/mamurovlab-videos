# Music + SFX + voice for 41-sindarov-hayoti.  python3 audio.py  ->  build/mix.wav
# Event times come from timeline.json (written by timeline.py) so sound and picture share one clock.
import json, os, re, wave, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(here, 'build'); os.makedirs(B, exist_ok=True)
base = os.path.join(here, '../29-tanlov/audio.py'); src = open(base).read(); head = src[:src.index("vo = C['vo']")]
G = {'__file__': base}; exec(head, G)
TL = json.load(open(os.path.join(here, 'timeline.json'))); SS = TL['starts']; EV = TL['ev']; VO0 = TL['VO']; TOT = TL['total']
SR = G['SR']; T = TOT + .2; N = int(T * SR); G['N'] = N; G['T'] = T
g = G.__getitem__; add = g('add')
kick, clap, hat, pluck, bass, pad, sweep, boom, ching, popf, tick, thud, click = [g(k) for k in 'kick clap hat pluck bass pad noise_sweep boom ching pop tick thud click'.split()]
BPM = TL['bpm']; E8 = 60 / BPM / 2; BAR = E8 * 8
M = np.zeros((N, 2)); X = np.zeros((N, 2)); R = np.random.default_rng(41)
CH = [(45, [57, 60, 64]), (41, [53, 57, 60]), (48, [55, 60, 64]), (43, [55, 59, 62])]  # Am F C G
PENT = [57, 60, 62, 64, 67, 69, 72, 74, 76, 79, 81, 84, 86, 88]  # A minor pentatonic, climbs for steps / discs
def sec(t):
    return 0 if t < SS[1] else 1 if t < SS[5] else 2 if t < SS[6] else 3 if t < SS[7] else 4 if t < SS[10] else 5 if t < SS[12] else 6
# ---------- music ----------
for b in range(int(T / E8) + 1):
    t = b * E8; pos = b % 8; root, tri = CH[int(t // BAR) % 4]; s = sec(t)
    if t > TOT - .25: break
    if s in (1, 4, 5) and pos in (0, 4) or (s == 4 and pos == 6) or (s == 5 and pos in (3, 6)): add(M, t, kick(.55))
    if s == 3 and pos in (0, 3): add(M, t, kick(.4))
    if s in (1, 4, 5) and pos in (2, 6): add(M, t, clap(), .22)
    if s != 2 and s != 6: add(M, t, hat(pos % 2 == 1), .26 if s != 3 else .15, .3)
    if s != 6 and s != 2: add(M, t, bass(root - 12, E8 * 1.3), .5 if s != 3 else .38)
    if s in (0, 1, 4, 5) or (s == 3 and pos % 2 == 0):
        add(M, t, pluck(tri[pos % 3] + (12 if pos in (3, 7) else 0) + (12 if s >= 4 else 0), .25), .36, -.3 if pos % 2 else .3)
    if s in (4, 5) and pos % 2 == 1: add(M, t, pluck(tri[(pos // 2) % 3] + 24, .14), .2, .5)
    if pos == 0 and s != 2: add(M, t, pad(tri, BAR), .5 if s != 6 else .7)
# tension riser into the drop (clock scene) and soft outro bed
add(M, SS[6], sweep(SS[7] - SS[6], 300, 5500, 1.0), .5)
add(M, TOT - 1.6, pad([57, 60, 64, 69], 1.8), .8)
# ---------- SFX ----------
add(X, .05, sweep(.9, 300, 4000, .9), .4); add(X, .1, ching(), .5); add(X, .12, boom(.4, .8), .5)
for i in (2, 4, 5, 7, 8, 9, 10, 12):  # whip-pan transition + hit on every shot change
    add(X, max(0, SS[i] - .2), sweep(.34, 500, 7000, .34), .55); add(X, SS[i] + .02, thud(), .5)
add(X, TOT - .22, sweep(.22, 500, 7000, .22), .5)
for k in (1, 3, 6, 11): add(X, SS[k] + .02, popf(), .5)
# chess moves: lift tick + wooden tap on landing
for k, dur in (('move1', .55), ('move2', .55), ('move3', .55), ('move4', .55), ('move5', .55)):
    add(X, EV[k] + .02, popf(), .3); add(X, EV[k] + dur, click(), .9); add(X, EV[k] + dur, thud(), .22)
# room: window pass swoosh, moves of the pawn
add(X, SS[2] + .4 * (SS[4] - SS[2]) - .45, sweep(.9, 200, 3500, .9), .5)
# podium: medal + confetti
add(X, SS[4] + .05, ching(), .6)
for j in range(10): add(X, SS[4] + .1 + R.random() * 1.2, popf(), .25)
for j in range(4): add(X, SS[4] + .3 + j * .35, thud(), .35)
# stairs: a rising note per step, clock ticking on the question
for n in range(EV['nSteps']):
    t = EV['stepStart'] + n * EV['stepDt']; add(X, t + .08, pluck(PENT[n] + 12, .22), .55, -.2 + .04 * n); add(X, t + .08, click(), .25)
for k in np.arange(SS[6], SS[7] - .05, .125): add(X, k, tick(), .3 if int(k / .125) % 2 else .2)
add(X, SS[6] + .05, boom(.3, .6), .35)
# gold: Olympiad medal, World Cup trophy
add(X, SS[7] + .03, ching(), .7); add(X, SS[7] + .08, ching(), .4)
for j in range(7): add(X, SS[7] + .15 + j * .1, popf(), .3)
add(X, SS[8] + .02, boom(.5, 1.0), .7); add(X, SS[8] + .05, ching(), .7)
for j in range(10): add(X, SS[8] + .2 + R.random() * 1.4, popf(), .28)
# candidates: 14 results light up (stars for wins, pops for draws), then the red zero shield
for n in range(EV['nDisc']):
    t = EV['discStart'] + n * EV['discDt']
    if n < 6: add(X, t, ching(), .45); add(X, t, pluck(PENT[n] + 12, .3), .45, -.3 + .12 * n)
    else: add(X, t, popf(), .45); add(X, t, pluck(PENT[n] + 12, .22), .3, -.3 + .05 * n)
tz = EV['discStart'] + EV['nDisc'] * EV['discDt']
add(X, tz + .1, boom(.5, 1.0), .8); add(X, tz + .12, thud(), .8); add(X, tz + .15, ching(), .45)
# final: CTA pops + the answer reveal
for j in range(3): add(X, SS[11] + .1 + j * .3, popf(), .4)
add(X, EV['reveal'] - .35, sweep(.35, 400, 6000, .35), .55)
add(X, EV['reveal'], boom(.7, 1.2), .9); add(X, EV['reveal'] + .02, ching(), .8); add(X, EV['reveal'] + .1, ching(), .5)
for j in range(14): add(X, EV['reveal'] + .1 + R.random() * 1.2, popf(), .32)
# ---------- voice ----------
V = np.zeros(N); w = wave.open(os.path.join(here, 'voice', 'v0.wav')); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
assert w.getframerate() == SR, (w.getframerate(), SR)
o = int(VO0 * SR); V[o:o + len(a)] += a[:N - o]
G.update(M=M, X=X, V=V, wave=wave, B=B)
tail = src[src.index("def wr(name, x):"):].replace("print('mix ok', round(T, 2), 's')", "print('mix ok', round(T, 2))")
exec(tail, G)
