# Reel 41 (kelin vs qaynona): voice placement, lip-sync envelopes (60 Hz), and the time warp between
# "story time" (choreography authored in scene.html/audio.py, 34 s) and real time (slower voice + longer pauses).
import json, os, wave
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
SPK = ['K', 'Q', 'K', 'Q', 'K', 'O', 'Q', 'K', 'O']
VO_OLD = [0.20, 3.40, 6.45, 10.60, 13.15, 16.90, 23.20, 27.35, 29.45]           # story-time line starts
LEN_OLD = [2.9873, 2.0446, 3.9661, 2.3502, 1.9171, 5.7057, 4.0034, 1.8394, 3.5331]
STORY_TOTAL = 34.0
GAP = lambda g: g * 1.35 + .15                                                    # pauses become longer
env, lens = [], []
for i in range(len(SPK)):
    w = wave.open(os.path.join(here, 'voice', f'v{i}.wav')); sr = w.getframerate()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    lens.append(len(a) / sr); hop = sr // 60
    r = np.array([np.sqrt(np.mean(a[j:j + hop] ** 2)) for j in range(0, len(a) - hop, hop)])
    r = np.clip((20 * np.log10(r + 1e-9) + 42) / 28, 0, 1)
    s = np.zeros_like(r); acc = 0
    for k, v in enumerate(r): acc += (v - acc) * (.6 if v > acc else .35); s[k] = acc
    env.append([round(float(x), 2) for x in s])
VN = [0.25]
for i in range(1, len(SPK)): VN.append(VN[-1] + lens[i - 1] + GAP(VO_OLD[i] - VO_OLD[i - 1] - LEN_OLD[i - 1]))
TOTAL = round(VN[-1] + lens[-1] + GAP(STORY_TOTAL - VO_OLD[-1] - LEN_OLD[-1]) + .2, 2)
KO, KN = [0.0], [0.0]
for i in range(len(SPK)): KO += [VO_OLD[i], VO_OLD[i] + LEN_OLD[i]]; KN += [VN[i], VN[i] + lens[i]]
KO.append(STORY_TOTAL); KN.append(TOTAL)
R = lambda x: float(np.interp(x, KO, KN))
EV = {"sneeze": 6.0, "cup": 14.15, "bell": 15.5, "door": 15.9, "lift": 17.3, "write": 19.8, "show": 21.2, "cash": 22.8, "point": 25.0, "hug": 27.3, "card": 29.2}
cues = {"vo": VO_OLD, "lens": LEN_OLD, "spk": SPK, "vn": [round(v, 3) for v in VN], "ln": lens, "env": env, "ev": EV,
        "story_total": STORY_TOTAL, "total": TOTAL, "ko": KO, "kn": [round(v, 4) for v in KN],
        "starts": [round(R(x), 3) for x in (0, 5.5, 10.4, 15.5, 22.65, 29.2)]}
json.dump({k: v for k, v in cues.items() if k != 'env'}, open(os.path.join(here, 'timeline.json'), 'w'), indent=1)
open(os.path.join(here, 'cues.js'), 'w').write('window.CUES = ' + json.dumps(cues) + ';\n')
print('total', TOTAL, 'starts', [round(v, 2) for v in VN], 'card', round(R(29.2), 2))
