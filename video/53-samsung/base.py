# Reel 53 base layer: black 1080x1920@60 with the two Flow clips placed on the narration timeline -> build/base.mp4, build/clips.json
import json, subprocess
C = json.load(open('build/cues.json')); cu = C['cues']; T = C['total']
A1 = round(cu[2][1] + .3, 3)                   # end of hook clip
B0 = cu[16][0]; B1 = round(cu[19][1] + .3, 3)  # bonfire clip
PUFF = cu[1][1] + .12                          # phone -> fish puff lands right after "Baliq hidi kelyaptimi?"
# (clip, src_in, src_out, out_start, out_end)
SEG = [('a', .25, 4.05, 0, PUFF), ('a', 4.05, 9.9, PUFF, A1), ('b', .2, 9.9, B0, B1)]
json.dump({'A1': A1, 'B0': B0, 'B1': B1, 'PUFF': PUFF, 'seg': SEG, 'total': T}, open('build/clips.json', 'w'))
inp, fc, lab = [], [], []
t = 0
for i, (c, a, b, s, e) in enumerate(SEG):
    if s > t + 1e-3:  # black gap
        fc.append(f"color=c=black:s=1080x1920:r=60:d={s - t:.4f},format=yuv420p,setsar=1[g{i}]"); lab.append(f'[g{i}]')
    inp += ['-i', f'clips/{c}.mp4']; k = (b - a) / (e - s)
    fc.append(f"[{i}:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{k:.5f},minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,tpad=stop_mode=clone:stop_duration=0.3,"
              f"trim=0:{e - s:.4f},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,setsar=1,format=yuv420p[s{i}]")
    lab.append(f'[s{i}]'); t = e
fc.append(f"color=c=black:s=1080x1920:r=60:d={T - t:.4f},format=yuv420p,setsar=1[gz]"); lab.append('[gz]')
fc.append(f"{''.join(lab)}concat=n={len(lab)}:v=1:a=0,fps=60,settb=1/60,trim=0:{T}[v]")
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', '[v]',
                '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-pix_fmt', 'yuv420p', '-r', '60', 'build/base.mp4'], check=True)
print('ok', T, SEG)
