# Reel 41 (kelin vs qaynona): voice line placement, speaker ids, lip-sync envelopes (60 Hz), story events.
import json, os, wave
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
SPK = ['K', 'Q', 'K', 'Q', 'K', 'O', 'Q', 'K', 'O']
VO = [0.20, 3.40, 6.45, 10.60, 13.15, 16.90, 23.20, 27.35, 29.45]   # absolute start of each line
env, lens = [], []
for i in range(len(VO)):
    w = wave.open(os.path.join(here, 'voice', f'v{i}.wav')); sr = w.getframerate()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    lens.append(len(a) / sr); hop = sr // 60
    r = np.array([np.sqrt(np.mean(a[j:j + hop] ** 2)) for j in range(0, len(a) - hop, hop)])
    r = np.clip((20 * np.log10(r + 1e-9) + 42) / 28, 0, 1)           # -42 dB -> 0, -14 dB -> 1
    s = np.zeros_like(r); acc = 0
    for k, v in enumerate(r): acc += (v - acc) * (.6 if v > acc else .35); s[k] = acc
    env.append([round(float(x), 2) for x in s])
for i in range(1, len(VO)): assert VO[i] >= VO[i - 1] + lens[i - 1] + .1, (i, VO[i], VO[i - 1] + lens[i - 1])
EV = {"sneeze": 6.0, "whipQ": 10.45, "cup": 14.15, "freeze": 15.1, "bell": 15.5, "door": 15.9, "enter": 16.0,
      "lift": 17.3, "write": 19.8, "show": 21.2, "wow": 22.65, "cash": 22.8, "point": 25.0, "hug": 27.3, "card": 29.2, "total": 34.0}
cues = {"vo": VO, "spk": SPK, "lens": lens, "env": env, "ev": EV, "total": EV["total"], "starts": [0, 5.6, 10.45, 15.5, 22.65, 29.2]}
json.dump({k: v for k, v in cues.items() if k != 'env'}, open(os.path.join(here, 'timeline.json'), 'w'), indent=1)
open(os.path.join(here, 'cues.js'), 'w').write('window.CUES = ' + json.dumps(cues) + ';\n')
print([round(v + l, 2) for v, l in zip(VO, lens)])
