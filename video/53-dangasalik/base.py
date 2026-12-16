# Edit Flow clips into build/base.mp4: trim + retime to the narration, 60 fps (motion-interpolated), 1080x1920.
# Also writes build/clipaud.wav: the clips' own sound retimed the same way (diegetic layer for audio.py).
import json, subprocess, os
# (clip, src_in, src_out, out_start, out_end)
SEG = [
    (1, 0.00, 8.04, 0.00, 6.90),    # sofa, looks at sneakers, flops back, hood down
    (2, 2.00, 8.04, 6.90, 10.70),   # sofa hands pull him in, yawn, remote
    (3, 0.00, 8.04, 10.70, 17.20),  # mountain behind the door -> staircase
    (4, 0.00, 1.50, 17.20, 18.70),  # hand up: "teskari sanang"
    (4, 1.50, 4.20, 18.70, 21.88),  # fingers fold 5-4-3-2-1 (slowed to the voice)
    (4, 4.20, 5.60, 21.88, 22.88),  # fist, eyes open, "va turing"
    (4, 5.60, 7.40, 22.88, 25.13),  # jump, slow motion
    (5, 0.00, 8.04, 25.13, 30.45),  # running up the stairs
    (6, 0.60, 8.04, 30.45, 35.40),  # shows Bobur the phone, turns, five fingers into the lens
]
LOOP = 0.35
os.makedirs('build', exist_ok=True)
T = SEG[-1][4]
json.dump({'seg': SEG, 'total': T}, open('build/seg.json', 'w'))
inp, fc, fa, labels, alabels = [], [], [], [], []
for i, (c, a, b, s, e) in enumerate(SEG):
    inp += ['-i', f'clips/c{c}.mp4']
    k = (b - a) / (e - s)
    fc.append(f"[{i}:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{k:.5f},minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,tpad=stop_mode=clone:stop_duration=0.3,"
              f"trim=0:{e - s:.4f},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,setsar=1,format=yuv420p[s{i}]")
    fa.append(f"[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={k:.5f},aresample=48000,apad,atrim=0:{e - s:.4f},afade=t=in:d=0.03,afade=t=out:st={e - s - 0.04:.4f}:d=0.04[a{i}]")
    labels.append(f'[s{i}]'); alabels.append(f'[a{i}]')
n = len(SEG)
inp += ['-i', 'clips/c1.mp4']
fc.append(f"{''.join(labels)}concat=n={n}:v=1:a=0,fps=60,settb=1/60[cat]")
fc.append(f"[{n}:v]trim=end_frame=1,loop=loop=60:size=1:start=0,setpts=N/60/TB,settb=1/60,fps=60,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,setsar=1,format=yuv420p,trim=0:{LOOP + .05}[still]")
fc.append(f"[cat][still]xfade=transition=fade:duration={LOOP}:offset={T - LOOP:.3f},trim=0:{T}[v]")
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', '[v]',
                '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-pix_fmt', 'yuv420p', '-r', '60', 'build/base.mp4'], check=True)
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *inp[:-2], '-filter_complex', ';'.join(fa) + f";{''.join(alabels)}concat=n={n}:v=0:a=1[a]",
                '-map', '[a]', '-ac', '2', '-ar', '48000', 'build/clipaud.wav'], check=True)
print('ok', T)
