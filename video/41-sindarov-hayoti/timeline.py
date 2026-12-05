# voice/marks.json (sentence starts inside v0.wav, from pauses + ASR check) -> timeline.json + cues.js
# Scene starts snap to the 1/16 grid of the music (120 BPM -> 0.125 s). python3 timeline.py
import json, os
here = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(here, 'voice', 'marks.json')))
BPM = 120; G = 60 / BPM / 4; VO0 = 0.125; LEAD = 0.06; TAIL = 1.0
snap = lambda x: round(x / G) * G
ss = [snap(VO0 + m - LEAD) for m in M['sentence_starts_in_voice']]; ss[0] = VO0
total = snap(VO0 + M['voice_len'] + TAIL)
caps = [
 "*Besh* *yarim* — *uch* *yarim!*",
 "Javohir Sindarov *jahon* *chempionligidan* *ikki* *ochko* narida.",
 "Hammasi *Toshkentda* boshlangan.",
 "*To'rt* *yarim* yoshida *bobosi* unga *shaxmat* o'rgatdi.",
 "Bolalar orasida — *Osiyo* *chempioni.*",
 "*O'n* *bir* yoshida *xalqaro* *usta,* keyin — *grossmeyster!*",
 "Necha *yoshda?*",
 "*O'n* *olti* yoshida — *Olimpiada* *oltini.*",
 "*O'n* *to'qqizida* — *Jahon* *kubogi,* tarixdagi *eng* *yosh* *g'olib.*",
 "*Yigirma* yoshida — *Kandidatlar* turniri, bitta ham *mag'lubiyatsiz!*",
 "Endi — *Gukesh* bilan *final.*",
 "*Raqam* yozing va *do'stingizga* yuboring!",
 "Javob — *o'n* *ikki* *yosh,* *o'n* *oy.*"]
assert len(ss) == len(caps)
# shared event times (seconds) -> used by scene.html and audio.py
ev = {
 'move1': 2.25, 'move2': 3.375, 'move3': round(ss[10] + .5, 3), 'move4': round(ss[10] + 1.625, 3), 'move5': round(ss[11] + .25, 3),
 'stepStart': round(ss[5] + .25, 3), 'stepDt': 0.25, 'nSteps': 10,
 'discStart': round(ss[9] + .75, 3), 'discDt': 0.1875, 'nDisc': 14,
 'cheer9': round(ss[8] + .25, 3), 'reveal': round(ss[12] + .125, 3)}
json.dump({'starts': [round(x, 3) for x in ss], 'total': round(total, 3), 'VO': VO0, 'ev': ev, 'bpm': BPM}, open(os.path.join(here, 'timeline.json'), 'w'))
open(os.path.join(here, 'cues.js'), 'w').write('window.CUES = {\n  total: %s,\n  vo: %s,\n  bpm: %d,\n  ev: %s,\n  ss: [%s],\n  caps: [\n%s\n  ]\n};\n' % (
  round(total, 3), VO0, BPM, json.dumps(ev), ', '.join('%.3f' % x for x in ss), ',\n'.join('    ' + json.dumps(c, ensure_ascii=False) for c in caps)))
print('total', total, 'starts', [round(x, 3) for x in ss])
