# Cut narration into phrases (by pauses), speed up, re-space -> voice/vo.wav + build/cues.json (phrase times) + build/subs.json
import subprocess, json, re, numpy as np
import os
SR = 48000; TEMPO = float(os.environ.get("TEMPO", "1.0")); START = 0.12; GS = float(os.environ.get("GS", "1.2"))
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
raw = load('voice/raw.wav')
r = subprocess.run(['ffmpeg','-nostdin','-i','voice/raw.wav','-af','silencedetect=n=-40dB:d=0.25','-f','null','-'],capture_output=True,text=True).stderr
ev = [float(x) for x in re.findall(r'silence_(?:start|end): ([0-9.]+)', r)]
if len(ev) % 2: ev.append(len(raw)/SR)
ch=[]; p=0
for s,e in zip(ev[0::2], ev[1::2]):
    if s-p > .1: ch.append((p,s))
    p=e
if len(raw)/SR - p > .1: ch.append((p,len(raw)/SR))
assert len(ch)==33, len(ch)
# subtitles: (chunk, raw time inside chunk or None, text)
SUB = [(0,None,"Telefoningizni <b>hidlab</b> ko'ring."),(1,None,"Baliq hidi kelyaptimi?"),
 (2,None,"Kelishi kerak edi."),(2,4.25,"Chunki Samsung <b>quritilgan baliq</b> sotishdan boshlangan."),
 (3,None,"<b>1938</b>-yil, Koreya."),(5,None,"Li Byon Chol degan yigit kichkina do'kon ochadi:"),
 (6,None,"quritilgan baliq, sabzavot va lag'mon."),(6,15.25,"Nomini esa «<b>Samsung</b>» qo'yadi —"),(6,17.15,"«uchta yulduz»."),
 (7,None,"Baliq do'koni uchun juda <b>kamtarona</b> nom."),
 (8,None,"Keyin <b>urush</b> boshlanadi va hammasi yo'qoladi."),(8,24.05,"Li taslim bo'lmaydi:"),(8,25.35,"shakar zavodi, mato fabrikasi, sug'urta."),(8,28.3,"Xullas, pul keltiradigan <b>hamma narsa</b>."),
 (9,None,"<b>1970</b>-yil. Samsung birinchi televizorini chiqaradi."),(9,34.65,"Oq-qora."),(10,None,"Arzon."),(11,None,"Va… hamma uni <b>sifatsiz</b> deydi."),
 (12,None,"<b>1993</b>-yil."),(13,None,"Yangi boshliq Li Gon Xi xodimlarini yig'ib aytadi:"),
 (14,None,"«Xotiningiz va bolalaringizdan boshqa <b>hamma narsani</b> o'zgartiring!»"),
 (15,None,"Ikki yildan keyin u sovg'a qilgan telefonlar <b>buzuq</b> chiqadi."),
 (16,None,"U zavod hovlisiga <b>150 000</b> telefonni to'kib,"),(17,None,"2 000 ishchi oldida <b>yoqib yuboradi</b>."),
 (18,None,"<b>50 million dollar</b> kulga aylandi."),(19,None,"Tarixdagi eng qimmat <b>gulxan</b>."),
 (20,None,"Shundan keyin Samsung hammani <b>quvib o'tadi</b>."),(21,None,"Xotira chiplarida — dunyoda <b>birinchi</b>."),
 (22,None,"2012-yilda <b>Nokia</b>'ni ham ortda qoldiradi."),(23,None,"To'g'ri, keyin telefonlari <b>yona</b> boshladi…"),(23,71.6,"lekin bu boshqa hikoya."),
 (24,None,"Bugun Samsung <b>kemalar</b> quradi,"),(25,None,"dunyodagi eng baland bino <b>Burj Xalifa</b>'ni qurgan,"),
 (26,None,"hatto <b>iPhone</b> ekranlarini ham Samsung yasaydi."),(27,None,"Ya'ni siz iPhone olsangiz ham, <b>Samsung pul ishlaydi</b>."),
 (28,None,"Sizda qaysi: <b>Samsung</b> yoki <b>iPhone</b>?"),(30,None,"Izohda <b>bitta so'z</b> bilan yozing va do'stingizga yuboring."),
 (31,None,"Va telefoningizni yana bir <b>hidlab</b> ko'ring.")]
GAP = {2:.4, 7:.35, 8:.4, 11:.4, 14:.55, 15:.3, 17:.55, 18:.3, 19:.45, 22:.3, 23:.45, 27:.4, 29:.25, 30:.3}
out = np.zeros(int(160*SR), np.float32); t = START; cues = []
for i,(a,b) in enumerate(ch):
    seg = raw[int(max(0,a-.03)*SR):int((b+.05)*SR)]
    seg = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={TEMPO}','-f','f32le','-'],input=seg.tobytes(),capture_output=True).stdout,np.float32)
    s=int(t*SR); out[s:s+len(seg)] += seg
    cues.append([round(t,3), round(t+len(seg)/SR,3), a, b]); t += len(seg)/SR + GAP.get(i,.2)*GS
total = t + .5
subs=[]
for k,(c,rt,txt) in enumerate(SUB):
    s0,e0,a,b = cues[c]; st = s0 if rt is None else s0 + (rt-a)/TEMPO
    nxt = None
    if k+1 < len(SUB):
        c2,rt2,_ = SUB[k+1]; nxt = cues[c2][0] if rt2 is None else cues[c2][0] + (rt2-cues[c2][2])/TEMPO
    en = min(nxt, (cues[c+1][1] if c+1<len(cues) else e0) + .1) if nxt else cues[-1][1] + .3
    subs.append([round(st,3), round(min(en, nxt or 1e9),3), txt])
o=np.clip(out[:int(total*SR)],-1,1)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=80','voice/vo.wav'],input=o.tobytes())
json.dump({'cues':[c[:3] for c in cues],'total':round(total,3),'tempo':TEMPO},open('build/cues.json','w'))
json.dump(subs,open('build/subs.json','w'),ensure_ascii=False)
for i,c in enumerate(cues): print(i, c[0], c[1])
print('total', round(total,2))
