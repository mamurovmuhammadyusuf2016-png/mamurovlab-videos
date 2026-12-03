# Reel 27: five Flow clips of 8 s each; narration lines are placed inside clips at fixed offsets.
import json, subprocess, os
here = os.path.dirname(os.path.abspath(__file__))
dur = lambda f: float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
CLIP = 8.0; N = 5
starts = [i * CLIP for i in range(N)]
VO_AT = [1.2, 9.2, 17.6, 24.8, 36.2]      # absolute start of each narration line
lens = [dur(os.path.join(here, 'voice', f'v{i}.wav')) for i in range(len(VO_AT))]
cues = {"starts": starts, "total": N * CLIP, "vo": VO_AT, "lens": lens, "turn": 24.0, "hug": 32.0, "q": 36.0}
json.dump(cues, open(os.path.join(here, 'timeline.json'), 'w'), indent=1)
open(os.path.join(here, 'cues.js'), 'w').write('window.CUES = ' + json.dumps(cues) + ';\n')
print(cues)
