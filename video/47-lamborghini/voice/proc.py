# compress pauses, atempo; write v1.wav + raw->final time map to voice/lines.json
import subprocess, json, re, numpy as np, wave
SR=24000; TEMPO=1.25
LINE_ENDS=[4.62,12.95,17.88,21.94,27.78,36.24,40.55]   # raw silence_end of line breaks
SENT_ENDS=[8.86,24.9,31.03,42.48]                      # sentence breaks inside lines
raw=subprocess.run(['ffmpeg','-v','error','-i','voice/raw0.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
a=np.frombuffer(raw,np.float32); D=len(a)/SR
log=subprocess.run(['ffmpeg','-i','voice/raw0.wav','-af','silencedetect=n=-40dB:d=0.2','-f','null','-'],capture_output=True,text=True).stderr
s=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',log)]; e=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',log)]
near=lambda v,L: any(abs(v-x)<0.05 for x in L)
out=[]; segs=[]; cur=0.0; pos=0.0
for ss,se in zip(s,e):
    if se>=D-0.01: break
    seg=a[int(cur*SR):int((ss+0.05)*SR)]; segs.append((cur,ss+0.05,pos)); out.append(seg); pos+=len(seg)/SR
    gap=0.32 if near(se,LINE_ENDS) else 0.2 if near(se,SENT_ENDS) else 0.12
    out.append(np.zeros(int(gap*SR),np.float32)); pos+=gap; cur=se-0.04
seg=a[int(cur*SR):]; segs.append((cur,D,pos)); out.append(seg)
v=np.concatenate(out)
with wave.open('voice/v0.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(v,-1,1)*32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i','voice/v0.wav','-af',f'atempo={TEMPO}','-ar','48000','voice/v1.wav'])
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','voice/v1.wav'],capture_output=True,text=True).stdout)
json.dump({'tempo':TEMPO,'segs':segs,'dur':dur},open('voice/lines.json','w'))
def m(t):
    for r0,r1,p in segs:
        if t<=r1: return (p+max(0,t-r0))/TEMPO
    return dur
print('dur',dur,'lines',[round(m(x),2) for x in [0]+LINE_ENDS])
