# Builds timeline.json + cues.js from voice/v*.wav; cue offsets (pauses.json) are measured from each line's start.
import json, math, subprocess, glob, os
here = os.path.dirname(os.path.abspath(__file__))
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
voices = sorted(glob.glob(os.path.join(here, 'voice', 'v*.wav')), key=lambda p: int(os.path.basename(p)[1:-4]))
GRID, GAP, VO, TAIL = 0.125, 0.3, 0.05, 2.6
lens = [dur(v) for v in voices]; starts = [0.0]
for i in range(1, len(lens)):
    starts.append(math.ceil((starts[-1] + VO + lens[i - 1] + GAP) / GRID) * GRID)
total = round(starts[-1] + VO + lens[-1] + TAIL, 3)
cues = {"VO": VO, "starts": starts, "total": total, "lens": lens}
cues.update(json.load(open(os.path.join(here, 'pauses.json'))))
json.dump(cues, open(os.path.join(here, 'timeline.json'), 'w'), indent=1)
open(os.path.join(here, 'cues.js'), 'w').write('window.CUES = ' + json.dumps(cues) + ';\n')
print('starts', starts, 'total', total)
