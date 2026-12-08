# Place re-voiced phrases on the existing cue grid -> voice/vo.wav
import subprocess, re, numpy as np
SR=48000; TEMPO=1.12
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
raw=load('voice/raw.wav')
r=subprocess.run(['ffmpeg','-nostdin','-i','voice/raw.wav','-af','silencedetect=n=-40dB:d=0.15','-f','null','-'],capture_output=True,text=True).stderr
ev=[float(x) for x in re.findall(r'silence_(?:start|end): ([0-9.]+)',r)]
ch=[];p=0
for s,e in zip(ev[0::2],ev[1::2]): ch.append((p,s)); p=e
if p<len(raw)/SR-.05: ch.append((p,len(raw)/SR))
assert len(ch)==9,len(ch)
G=[([0,1,2],.05),([3],3.66),([4],5.22),([5,6],8.59),([7],11.37),([8],13.64)]
out=np.zeros(int(18.4*SR),np.float32)
for idx,t in G:
    parts=[]
    for j,i in enumerate(idx):
        a,b=ch[i]
        if j: parts.append(np.zeros(int(.15*SR),np.float32))
        parts.append(raw[int(max(0,a-.03)*SR):int((b+.05)*SR)])
    seg=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={TEMPO}','-f','f32le','-'],input=np.concatenate(parts).tobytes(),capture_output=True).stdout,np.float32)
    s=int(t*SR); out[s:s+len(seg)]+=seg[:len(out)-s]; print(idx,t,round(t+len(seg)/SR,2))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=80','voice/vo.wav'],input=np.clip(out,-1,1).tobytes())
