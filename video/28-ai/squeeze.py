# Shortens long pauses inside each voice line (keeps 0.3 s) so the reel stays tight.
import sys, subprocess, re, wave, numpy as np
for f in sys.argv[1:]:
    out = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'silencedetect=n=-38dB:d=0.12', '-f', 'null', '-'], capture_output=True, text=True).stderr
    s = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]; e = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    w = wave.open(f); sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16); w.close()
    keep = np.ones(len(a), bool)
    for s0, e0 in zip(s, e):
        if e0 - s0 > 0.38:
            m = (s0 + e0) / 2; cut = (e0 - s0) - 0.3
            keep[int((m - cut / 2) * sr):int((m + cut / 2) * sr)] = False
    b = a[keep]; w = wave.open(f, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(b.tobytes()); w.close()
    print(f, round(len(a) / sr, 2), '->', round(len(b) / sr, 2))
