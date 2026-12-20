# Reel 56: natural-tempo narration; subtitle phrases timed by spoken-character share, snapped to pauses -> voice/vo.wav, build/cues.json
import subprocess, json, re, numpy as np
SR = 48000; START = 0.12
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
raw = load('voice/raw0.wav')
r = subprocess.run(['ffmpeg','-nostdin','-i','voice/raw0.wav','-af','silencedetect=n=-40dB:d=0.2','-f','null','-'],capture_output=True,text=True).stderr
ev = [float(x) for x in re.findall(r'silence_(?:start|end): ([0-9.]+)', r)]
if len(ev) % 2: ev.append(len(raw)/SR)
sil = list(zip(ev[0::2], ev[1::2]))
lead = sil[0][1] if sil and sil[0][0] < .05 else 0
tail = sil[-1][0] if sil and sil[-1][1] > len(raw)/SR - .05 else len(raw)/SR
sil = [s for s in sil if s[0] > lead + .01 and s[1] < tail - .01]
# speech intervals
sp = []; p = lead
for a, b in sil: sp.append((p, a)); p = b
sp.append((p, tail)); S = sum(b - a for a, b in sp)
def sp2t(x):  # speech-time -> raw time
    for a, b in sp:
        if x <= b - a: return a + x
        x -= b - a
    return tail
# (display, spoken) — spoken only where it differs (numbers)
PH = [
 ("Javohir — <b>jahon chempioni</b>.",), ("Lekin uning eng xavfli raqibi",), ("Hindistonda <b>emas</b>.",), ("U ham <b>o'zbek</b>.",),
 ("Ikki <b>zanjir</b>.",), ("Ikki <b>hayot</b>.",), ("Bitta shahar — <b>Toshkent</b>.",),
 ("Birinchi zanjir — <b>Javohir</b>.",), ("<b>4,5 yoshida</b>", "to'rt yarim yoshida"), ("bobosi unga shaxmat o'rgatdi.",),
 ("<b>12 yoshida</b> — grossmeyster.", "o'n ikki yoshida grossmeyster"), ("<b>19 yoshida</b> — Jahon kubogi.", "o'n to'qqiz yoshida jahon kubogi"),
 ("Tarixdagi <b>eng yosh</b> g'olib.",), ("Kandidatlar turnirida — <b>rekord</b>.",), ("Keyin <b>Gukeshni</b> yengib —",),
 ("<b>19-jahon chempioni</b>.", "o'n to'qqizinchi jahon chempioni"),
 ("Endi <b>ikkinchi</b> zanjir.",), ("<b>Nodirbek</b>.",), ("Intervyuda aytishicha,",), ("bog'chada <b>uxlagisi kelmagani</b> uchun",), ("shaxmat o'ynay boshlagan.",),
 ("<b>8 yoshida</b> — jahon chempioni.", "sakkiz yoshida jahon chempioni"), ("<b>17 yoshida</b> —", "o'n yetti yoshida"), ("tezkor shaxmat bo'yicha jahon chempioni.",),
 ("Yo'lda <b>Karlsenni</b> yengdi.",), ("Lekin kandidatlar turniriga",), ("<b>kira olmadi</b>.",),
 ("Shundan keyin — Tata Steel, <b>1-o'rin</b>.", "shundan keyin tata stil birinchi o'rin"), ("Praga, <b>1-o'rin</b>.", "praga birinchi o'rin"),
 ("Samarqand olimpiadasi — <b>oltin</b>,",), ("bitta ham <b>mag'lubiyatsiz</b>.",),
 ("Ular bir jamoada",), ("ikki marta olimpiada <b>oltinini</b> olgan.",), ("Lekin o'zaro o'yinda",), ("<b>Javohir yutgan</b>.",),
 ("Keyingi toj o'yini —",), ("<b>2028</b>-yil.", "ikki ming yigirma sakkizinchi yil"), ("Agar Nodirbek chiqsa —",), ("final <b>ikki toshkentlik</b> o'rtasida bo'ladi.",),
 ("Siz kimga ovoz berasiz:",), ("<b>Javohir</b> yoki <b>Nodirbek</b>?",), ("Bir so'z bilan yozing.",), ("Do'stingizga yuboring —",), ("u kimni tanlaydi?",),
]
spoken = lambda x: len(re.sub(r"<[^>]+>|[«»—,.:?'\s]", '', x[-1])) + 3
L = [spoken(x) for x in PH]; tot = sum(L); acc = 0; st = []
mids = [(a + b) / 2 for a, b in sil]
for l in L:
    t = sp2t(S * acc / tot); acc += l
    if mids:
        m = min(mids, key=lambda z: abs(z - t))
        if abs(m - t) < .7: t = [b for a, b in sil if (a + b) / 2 == m][0] - .02
    st.append(t)
st[0] = lead
dur = tail - lead + .05
seg = raw[int(max(0, lead - .03) * SR):int((tail + .08) * SR)]
total = START + len(seg) / SR + .9
out = np.zeros(int(total * SR), np.float32); out[int(START * SR):int(START * SR) + len(seg)] = seg
off = START - lead
# phrase starts from faster-whisper word timestamps on vo.wav (build/words.json), anchored by hand to the first word of each phrase
ANCH = [0.12, 1.82, 3.52, 4.68, 5.88, 6.76, 7.74, 9.5, 11.44, 12.14, 14.06, 16.1, 18.08, 20.16, 22.12, 23.24, 25.48, 26.54, 27.86, 28.7, 30.34,
        31.54, 33.98, 34.76, 37.26, 38.94, 40.46, 41.44, 44.12, 45.82, 48.06, 49.56, 50.44, 52.2, 53.16, 54.04, 55.36, 57.08, 58.38, 60.42, 61.8, 63.3, 64.46, 65.56]
assert len(ANCH) == len(PH)
st = [a - .05 - off for a in ANCH]; st[0] = lead
ph = []
for k, x in enumerate(PH):
    a = st[k] + off; b = (st[k + 1] + off) if k + 1 < len(PH) else total - .4
    ph.append([round(a, 3), round(b, 3), x[0]])
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=80','voice/vo.wav'],input=np.clip(out,-1,1).tobytes())
json.dump({'ph': ph, 'total': round(total, 3)}, open('build/cues.json', 'w'), ensure_ascii=False)
for k, x in enumerate(ph): print(k, x[0], x[1], re.sub('<[^>]+>', '', x[2]))
print('total', round(total, 2))
