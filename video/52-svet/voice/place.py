# Cut the narration into phrases (by pauses) and place each phrase on the edit's timeline -> voice/vo.wav + build/subs.json
import subprocess, json, numpy as np
SR = 48000; TEMPO = 1.25
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
raw = load('voice/raw.wav')
r = subprocess.run(['ffmpeg','-nostdin','-i','voice/raw.wav','-af','silencedetect=n=-40dB:d=0.15','-f','null','-'],capture_output=True,text=True).stderr
import re
ev = [float(x) for x in re.findall(r'silence_(?:start|end): ([0-9.]+)', r)]
sil = list(zip(ev[0::2], ev[1::2])); chunks=[]; p=0
for s,e in sil: chunks.append((p,s)); p=e
if p < len(raw)/SR - .05: chunks.append((p,len(raw)/SR))
assert len(chunks)==27, len(chunks)
# (chunk indices, target start, subtitle)
G = [([0],0.05,"Uyimizda <b>besh kishi</b> yashaydi."),
     ([1,2],2.69,"Lekin kechqurun — <b>hech kim</b> gaplashmaydi."),
     ([3,4],5.88,"Faqat buvim dasturxonda <b>yolg'iz</b> o'tirardi."),
     ([5],9.44,"Bir kuni kechqurun…"),
     ([6],10.80,None),
     ([7],11.64,None), ([8],13.84,None),
     ([9,10],15.01,"Biz… bir-birimizga <b>qaradik</b>."),
     ([11],17.55,"Buvim <b>sham</b> yoqdi."),
     ([12,13],19.24,"Biz <b>uch soat</b> gaplashdik."),
     ([14,15],21.80,"Dadamning yoshligini <b>birinchi marta</b> eshitdim."),
     ([16],24.30,"Svet yondi."),
     ([17],25.05,"Va men ko'rdim:"),
     ([18,19],25.95,"rubilnik yonida — <b>buvim</b>."),
     ([20],27.45,"Ko'z qisib turibdi."),
     ([21],28.40,"Endi biz <b>har kuni</b> birga ovqatlanamiz."),
     ([22],30.20,"Telefonlar esa — <b>savatda</b>."),
     ([23,24,25,26],31.65,None)]
out = np.zeros(int(36.0*SR), np.float32); subs=[]; prev=0; plan=[]
for idx,t0,sub in G:
    parts=[]
    for j,i in enumerate(idx):
        a,b=chunks[i]; seg=raw[int(max(0,a-.03)*SR):int((b+.05)*SR)]
        if j: parts.append(np.zeros(int(.12*SR),np.float32))
        parts.append(seg)
    seg=np.concatenate(parts)
    tempo = TEMPO if idx[0] < 23 else 1.36
    seg=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={tempo}','-f','f32le','-'],input=seg.tobytes(),capture_output=True).stdout,np.float32)
    t=max(t0,prev+.08); s=int(t*SR); e=min(len(out),s+len(seg)); out[s:e]+=seg[:e-s]; prev=t+len(seg)/SR
    plan.append((idx,round(t,2),round(prev,2)))
    if sub: subs.append([round(t,2),round(prev+.15,2),sub])
for p in plan: print(p)
o=np.clip(out,-1,1)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=80','voice/vo.wav'],input=o.tobytes())
json.dump(subs,open('build/subs.json','w'),ensure_ascii=False)
