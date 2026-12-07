# timeline.json + cues.js: времена слов из Whisper (voice/v0.wav, START=9.55 TEMPO=1.18), + VO сдвиг
import json, os
here = os.path.dirname(os.path.abspath(__file__)); VO = 0.12
w = dict(  # время начала слова в v0.wav
  tort=0.00, bu=0.92, himoya=1.58, lekin=2.40, u=3.24, sakk=4.62, ming=5.54, ozb=6.64, qabul=8.08,
  ikki23=8.94, ref=10.30, bir155=11.84, va=13.12, togri=14.00, yani=15.56, ozingiz=16.30,
  bir=17.90, tel=18.22, sizning=18.98, uni=19.96, ikki=21.56, ushl=22.40, huquq=23.04, sudsiz=24.64, qirq=25.26, ushlab=26.42,
  uch=27.54, uyingiz=28.70, mumkin=29.54, komp=30.36, tort4=31.74, homila=32.20, ishdan=32.86, konst=33.54,
  buz=34.58, prok=35.24, saqla=36.16, sizda=36.88, raqam=37.86, vend=38.45)
c = {k: round(v + VO, 3) for k, v in w.items()}
starts = [0.0, c['sakk'] - .1, c['ikki23'] - .1, c['bir155'] - .1, c['yani'] - .1, c['bir'] - .1, c['ikki'] - .06, c['uch'] - .1, c['mumkin'] + .02, c['tort4'] - .1, c['buz'] - .1]
total = round(c['vend'] + .95, 3)
subs = [(0.00,"To'rt holatda"),(0.92,"bu kitob sizni himoya qiladi"),(2.40,"Lekin avval —"),(3.24,"u qanday paydo bo'lgan"),
 (4.62,"Sakkizinchi dekabr,"),(5.54,"ming to'qqiz yuz to'qson ikki"),(6.64,"O'zbekiston o'z Konstitutsiyasini"),(8.08,"qabul qildi"),
 (8.94,"Ikki ming yigirma uchinchi yilda"),(10.08,"xalq referendumda uni yangiladi"),(11.84,"bir yuz ellik besh modda"),
 (13.12,"Va eng muhimi —"),(14.00,"u to'g'ridan-to'g'ri amal qiladi"),(15.56,"Ya'ni siz uni"),(16.30,"o'zingiz uchun ishlata olasiz"),
 (17.90,"Bir: telefoningiz —"),(18.98,"sizning siringiz"),(19.96,"Uni faqat sud qarori bilan"),(21.08,"tekshirish mumkin"),
 (21.56,"Ikki: ushlashsa —"),(23.04,"huquqlaringizni tushuntirishlari shart"),(24.64,"Sudsiz"),(25.26,"qirq sakkiz soatdan ortiq"),(26.42,"ushlab turish taqiqlangan"),
 (27.54,"Uch: sud qarorisiz"),(28.70,"uyingizni olib qo'yish mumkin emas"),(30.36,"Kompensatsiya — oldindan"),
 (31.74,"To'rt: homiladorlik uchun"),(32.86,"ishdan bo'shatish"),(33.54,"Konstitutsiyaga zid"),
 (34.58,"Buzilsa — prokuraturaga yozing"),(36.16,"Saqlab qo'ying"),(36.88,"Sizda qaysi biri bo'lgan?"),(37.86,"Raqamini yozing")]
subs = [[round(t + VO, 3), s] for t, s in subs]
d = {"VO": VO, "starts": [round(s, 3) for s in starts], "total": total, "c": c, "subs": subs}
json.dump(d, open(os.path.join(here, 'timeline.json'), 'w'), indent=1, ensure_ascii=False)
open(os.path.join(here, 'cues.js'), 'w').write('window.CUES = ' + json.dumps(d, ensure_ascii=False) + ';\n')
print('starts', d['starts'], 'total', total)
