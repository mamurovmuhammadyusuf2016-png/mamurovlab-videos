# Reel 27: five Flow clips of 8 s each; narration lines are placed inside clips at fixed offsets.
import json, subprocess, os
here = os.path.dirname(os.path.abspath(__file__))
dur = lambda f: float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
CLIP = 8.0; N = 4; TAIL = 6.0   # clip 4 ends at 32 s, then 6 s slow-motion hold + question
starts = [i * CLIP for i in range(N)] + [N * CLIP]
VO_AT = [1.0, 9.0, 17.3, 24.3, 32.6]      # absolute start of each narration line
lens = [dur(os.path.join(here, 'voice', f'v{i}.wav')) for i in range(len(VO_AT))]
cues = {"starts": starts, "total": N * CLIP + TAIL, "vo": VO_AT, "lens": lens, "turn": 28.2, "hug": 32.0, "q": 32.4}
json.dump(cues, open(os.path.join(here, 'timeline.json'), 'w'), indent=1)
open(os.path.join(here, 'cues.js'), 'w').write('window.CUES = ' + json.dumps(cues) + ';\n')
print(cues)
