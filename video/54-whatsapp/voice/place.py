# Reel 54: cut narration at pauses (21 chunks), re-space at natural tempo -> voice/vo.wav, build/cues.json, build/subs.json
import subprocess, json, re, os, numpy as np
SR = 48000; TEMPO = float(os.environ.get('TEMPO', '1.0')); START = 0.15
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
assert len(ch)==21, len(ch)
# subtitle phrases per chunk (timed inside the chunk by character share)
PH = [
 ["Facebook bu yigitni <b>ishga olmadi</b>."],
 ["Besh yildan keyin esa unga", "<b>19 milliard dollar</b> to'ladi.", "<b>2009</b>-yil.", "Brayan Twitterga ishga boradi —", "<b>olishmaydi</b>."],
 ["Facebookka boradi —", "u yerda ham <b>olishmaydi</b>."],
 ["U yig'lamaydi.", "Internetga yozadi:", "«Facebook meni olmadi.", "Hayotning keyingi <b>sarguzashtini</b> kutaman»."],
 ["Shu paytda uning do'sti <b>Yan</b>", "bitta ilova o'ylab topadi.", "Yan — <b>muhojir</b> bola.", "16 yoshida onasi bilan", "oziq-ovqat <b>taloni</b> uchun navbatda turgan,", "do'konda <b>pol yuvgan</b>."],
 ["Ilova doim <b>buzilardi</b>."],
 ["Yan <b>tashlab ketmoqchi</b> bo'ladi.", "Brayan aytadi:"],
 ["«Hozir tashlasang — <b>ahmoq</b> bo'lasan.", "Yana bir necha oy chida»."],
 ["Ilova nomi — <b>WhatsApp</b>.", "Ya'ni «<b>Nima gap?</b>»", "Ularning bitta <b>qoidasi</b> bor edi:"],
 ["<b>reklama</b> yo'q,", "<b>o'yin</b> yo'q,", "<b>hiyla</b> yo'q."],
 ["Odamlar do'stlarini chaqira boshlaydi.", "Besh yilda — <b>450 million</b> odam."],
 ["Ishchilari esa atigi <b>55 kishi</b>.", "<b>2014</b>-yil."],
 ["Facebook keladi va", "<b>19 milliard dollar</b> beradi."],
 ["Ha, <b>o'sha</b> Facebook."],
 ["Brayanni <b>ishga olmagan</b>.", "Yan shartnomani <b>qayerda</b> imzolaydi, bilasizmi?"],
 ["Bolaligida talon uchun navbat turgan", "<b>o'sha idora</b> eshigi oldida."],
 ["Eng kulgilisi:", "Brayan keyin Facebookdan <b>ketadi</b> va yozadi:"],
 ["«Facebookni <b>o'chiring</b>»."],
 ["Bugun WhatsApp'da <b>3 milliard</b> odam bor."],
 ["Sizda qaysi:"],
 ["<b>WhatsApp</b> yoki <b>Telegram</b>?", "Izohda <b>bitta so'z</b> yozing", "va sizni ishga olmagan odamga <b>yuboring</b>.", "Chunki Facebook ham bu yigitni", "<b>ishga olmagan</b> edi."],
]
assert len(PH)==21
GAP = {0:.25, 1:.3, 2:.35, 3:.4, 4:.35, 6:.25, 7:.4, 8:.25, 9:.4, 10:.3, 11:.25, 13:.25, 14:.3, 15:.45, 16:.2, 17:.4, 18:.25, 19:.2}
out = np.zeros(int(120*SR), np.float32); t = START; cues = []; ph = []
spoken = lambda s: len(re.sub(r'<[^>]+>|[«»—,.:?]', '', s).strip()) + 2
for i,(a,b) in enumerate(ch):
    seg = raw[int(max(0,a-.03)*SR):int((b+.05)*SR)]
    if TEMPO != 1.0:
        seg = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={TEMPO}','-f','f32le','-'],input=seg.tobytes(),capture_output=True).stdout,np.float32)
    s=int(t*SR); out[s:s+len(seg)] += seg; d = len(seg)/SR
    cues.append([round(t,3), round(t+d,3), a])
    L = [spoken(x) for x in PH[i]]; tot = sum(L); acc = 0
    for x,l in zip(PH[i], L):
        ph.append([round(t + .03 + (d-.08)*acc/tot, 3), None, x, i]); acc += l
    t += d + GAP.get(i,.25)
total = t + .6
for k in range(len(ph)):
    nxt = ph[k+1][0] if k+1 < len(ph) else total - .2
    ce = cues[ph[k][3]][1]
    ph[k][1] = round(min(nxt, ce + .35), 3)
o=np.clip(out[:int(total*SR)],-1,1)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=80','voice/vo.wav'],input=o.tobytes())
json.dump({'cues':cues,'ph':ph,'total':round(total,3),'tempo':TEMPO},open('build/cues.json','w'),ensure_ascii=False)
json.dump([p[:3] for p in ph],open('build/subs.json','w'),ensure_ascii=False)
for k,p in enumerate(ph): print(k, p[0], p[1], re.sub('<[^>]+>','',p[2]))
print('total', round(total,2))
