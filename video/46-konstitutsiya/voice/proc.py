# raw0.wav -> v0.wav: паузы ужаты до PMAX, atempo TEMPO, 48 kHz mono. Печатает паузы в итоговом времени.
import subprocess, re, wave, numpy as np, os, sys
here = os.path.dirname(os.path.abspath(__file__)); PMAX, TEMPO = 0.24, float(os.environ.get('TEMPO', 1.25))
raw = os.path.join(here, 'raw0.wav'); START = float(os.environ.get('START', 0))  # отрезать начало raw (TTS прочитал служебный STYLE)
log = subprocess.run(['ffmpeg', '-i', raw, '-af', 'silencedetect=noise=-38dB:d=0.18', '-f', 'null', '-'], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
w = wave.open(raw); sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16)
out = []; pos = START; marks = []; cur = 0.0
for s, e in zip(st, en):
    if e <= START: continue
    seg = a[int(pos * sr):int(s * sr)]; out.append(seg); cur += len(seg) / sr
    keep = min(e - s, PMAX) if pos > 0 or s > 0.05 else 0.03
    if e >= len(a) / sr - 0.01: keep = 0.05
    marks.append((round(cur / TEMPO, 3), round((cur + keep) / TEMPO, 3), round(e - s, 2)))
    out.append(np.zeros(int(keep * sr), np.int16)); cur += keep; pos = e
out.append(a[int(pos * sr):])
tmp = os.path.join(here, 't0.wav')
with wave.open(tmp, 'wb') as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(np.concatenate(out).tobytes())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', f'atempo={TEMPO},aresample=48000', '-ac', '1', os.path.join(here, 'v0.wav')], check=True)
d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', os.path.join(here, 'v0.wav')]))
print('v0', round(d, 2)); [print(f'{m[0]:6.2f}-{m[1]:6.2f}  (raw pause {m[2]})') for m in marks]
