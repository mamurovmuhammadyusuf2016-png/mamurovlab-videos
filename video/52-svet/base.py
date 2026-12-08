# Edit Flow clips into build/base.mp4: trim + retime to the narration, 60 fps (motion-interpolated), 1080x1920.
import json, subprocess, os
# (clip, src_in, src_out, out_start, out_end)
SEG = [
    (1, 0.00, 8.04, 0.0, 9.3),    # everyone on phones, tea box
    (2, 0.30, 7.80, 9.3, 15.0),   # grandma pulls the switch, flashlight
    (3, 2.50, 8.00, 15.0, 19.2),  # dark room, candle
    (4, 0.20, 5.60, 19.2, 24.0),  # candlelit dinner, juice
    (5, 0.90, 2.90, 24.0, 26.0),  # lights on, TV ad
    (5, 3.00, 8.00, 26.0, 29.0),  # whip to grandma, wink
    (6, 0.50, 8.04, 29.0, 36.0),  # next evening, basket packshot
]
LOOP = 0.35   # crossfade back into the first frame of clip 1
os.makedirs('build', exist_ok=True)
json.dump({'seg': SEG, 'total': SEG[-1][4]}, open('build/seg.json', 'w'))
inp, fc, labels = [], [], []
for i, (c, a, b, s, e) in enumerate(SEG):
    inp += ['-i', f'clips/c{c}.mp4']
    k = (b - a) / (e - s)
    fc.append(f"[{i}:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{k:.5f},minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,tpad=stop_mode=clone:stop_duration=0.3,"
              f"trim=0:{e - s:.4f},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,setsar=1,format=yuv420p[s{i}]")
    labels.append(f'[s{i}]')
n = len(SEG)
inp += ['-i', 'clips/c1.mp4']
fc.append(f"{''.join(labels)}concat=n={n}:v=1:a=0,fps=60,settb=1/60[cat]")
fc.append(f"[{n}:v]trim=end_frame=1,loop=loop=60:size=1:start=0,setpts=N/60/TB,settb=1/60,fps=60,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,setsar=1,format=yuv420p,trim=0:{LOOP + .05}[still]")
T = SEG[-1][4]
fc.append(f"[cat][still]xfade=transition=fade:duration={LOOP}:offset={T - LOOP:.3f},trim=0:{T}[v]")
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', '[v]',
                '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-pix_fmt', 'yuv420p', '-r', '60', 'build/base.mp4'], check=True)
print('ok', T)
