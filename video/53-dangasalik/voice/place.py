# Place narration phrases (cut from voice/raw.wav) on the edit timeline -> voice/vo.wav + build/vo.json
import subprocess, json, numpy as np
SR = 48000; K = 1.22  # default atempo
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
raw = load('voice/raw.wav')
# (id, raw_in, raw_out, out_start, tempo)
P = [('g1', 0.00, 3.99, 0.05, K),        # Besh soniya. Shuncha vaqtda miya sizni yana divanga yotqizadi.
     ('sport', 4.48, 6.38, 3.55, K),     # Fikr keladi: sport qilaman.
     ('agar', 6.60, 8.70, 5.25, K),      # Agar besh soniyada qimirlamasangiz,
     ('bahona', 8.98, 10.17, 7.05, K),   # miya bahona topadi:
     ('ertaga', 10.56, 11.27, 8.25, K), ('charchadim', 11.68, 12.34, 9.0, K), ('vaqt', 12.73, 13.40, 9.72, K),
     ('gap', 14.19, 15.51, 10.85, K),    # Gap dangasalikda emas.
     ('tog', 15.69, 19.22, 12.05, K),    # Miya ishni tog'dek katta ko'radi va undan qochadi.
     ('zina', 19.69, 21.70, 15.25, K),   # Tog'ni emas — birinchi zinani ko'ring.
     ('teskari', 22.46, 23.20, 17.55, K),
     ('n5', 23.42, 23.95, 18.72, 1.0), ('n4', 24.26, 24.56, 19.23, 1.0), ('n3', 24.98, 25.38, 19.82, 1.0),
     ('n2', 25.68, 26.20, 20.47, 1.0), ('n1', 26.30, 26.60, 20.94, 1.0),
     ('turing', 26.76, 27.44, 22.30, 1.0),
     ('faqat', 28.09, 29.42, 25.30, K),  # Faqat ikki daqiqa qiling.
     ('boshlangan', 29.79, 34.20, 26.55, K),
     ('yubor', 34.74, 36.14, 30.65, K),  # Dangasa do'stingizga yuboring.
     ('savol', 36.48, 38.32, 32.30, K),  # Miya necha soniyada bahona topadi?
     ('javob', 38.66, 39.00, 34.05, K), ('besh', 39.36, 39.71, 34.50, 1.0)]
TOT = 35.4
out = np.zeros(int(TOT*SR), np.float32); res = {}; prev = 0
for pid, a, b, t0, k in P:
    seg = raw[int(a*SR):int(b*SR)].copy()
    f = int(.012*SR); seg[:f] *= np.linspace(0,1,f); seg[-f:] *= np.linspace(1,0,f)
    if k != 1.0:
        seg = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={k}','-f','f32le','-'],input=seg.tobytes(),capture_output=True).stdout,np.float32)
    t = max(t0, prev + .05); s = int(t*SR); e = min(len(out), s+len(seg)); out[s:e] += seg[:e-s]; prev = t + len(seg)/SR
    res[pid] = [round(t,3), round(prev,3)]
    print(f'{pid:11s} {t:6.2f} -> {prev:6.2f}' + ('  (pushed)' if t > t0 + .01 else ''))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=80','voice/vo.wav'],input=np.clip(out,-1,1).tobytes())
json.dump(res, open('build/vo.json','w'), indent=0)
