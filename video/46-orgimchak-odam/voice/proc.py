# compress pauses, atempo, write v1.wav + line starts (voice time) to voice/lines.json
import subprocess, json, re, numpy as np, wave
SR=24000; TEMPO=1.2
raw=subprocess.run(['ffmpeg','-v','error','-i','voice/raw0.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
a=np.frombuffer(raw,np.float32)
log=subprocess.run(['ffmpeg','-i','voice/raw0.wav','-af','silencedetect=n=-40dB:d=0.25','-f','null','-'],capture_output=True,text=True).stderr
s=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',log)]; e=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',log)]
sil=list(zip(s,e))
LINE=[x for x in sil if x[1]-x[0]>0.75]  # pauses between lines
out=[]; t=0; cur=0; starts=[0.0]
for (ss,se) in sil:
    out.append(a[int(cur*SR):int((ss+0.05)*SR)])
    is_line=(ss,se) in LINE
    gap=0.28 if is_line else 0.14
    if se>=len(a)/SR-0.01: break
    out.append(np.zeros(int(gap*SR),np.float32)); cur=se-0.04
    if is_line: starts.append(sum(len(x) for x in out)/SR)
else:
    out.append(a[int(cur*SR):])
v=np.concatenate(out)
wave_out='voice/v0.wav'
with wave.open(wave_out,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(v,-1,1)*32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i',wave_out,'-af',f'atempo={TEMPO}','-ar','48000','voice/v1.wav'])
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','voice/v1.wav'],capture_output=True,text=True).stdout)
json.dump({'lines':[round(x/TEMPO,3) for x in starts],'dur':dur},open('voice/lines.json','w'))
print(len(starts),[round(x/TEMPO,2) for x in starts],dur)
