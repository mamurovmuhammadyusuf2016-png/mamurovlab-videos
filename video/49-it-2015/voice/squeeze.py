import numpy as np, wave, sys
src, dst, sil = sys.argv[1], sys.argv[2], sys.argv[3]
w=wave.open(src); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16); w.close()
out=[]; pos=0
for ln in open(sil):
    s,e,d=map(float,ln.split())
    keep = 0.36 if d>0.6 else min(d,0.2)
    cut_a=int((s+keep/2)*sr); cut_b=int((e-keep/2)*sr)
    if cut_b<=cut_a: continue
    out.append(x[pos:cut_a]); pos=cut_b
out.append(x[pos:])
y=np.concatenate(out)
o=wave.open(dst,'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(y.tobytes()); o.close()
print(len(y)/sr)
