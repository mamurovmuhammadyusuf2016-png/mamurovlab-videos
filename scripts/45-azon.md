# 45 — Azon Yer yuzida bir daqiqa ham to'xtamaydimi?

Референс: https://www.instagram.com/reel/DeKb1-zxC0Y/ (@agha_umudkhan, 49 с, ~208 тыс. лайков) — «Говорят, азан звучит на Земле непрерывно. Правда? Давайте проверим». Пользователь: «делай с рекламой и mamurovlab» + «премиум звуки, не те, что всегда».
Делаем свою узбекскую версию: тёмный космос, светящийся глобус (береговые линии, границы, огни 34 006 городов), 5 цветных линий-волн намаза из реального положения солнца на 6.12.2026, кольца азана в городах, сетка 1440 минут. Шапка MAMUROVLAB #45 + «REKLAMA UCHUN JOY», карточка рекламы внизу. Часы — время Ташкента.

## Проверка факта (свой расчёт, `geo/pray.py` в scratchpad)
- 34 006 городов (geonames cities15000, 244 страны), метод MWL (фаджр 18°, иша 17°, аср — тень 1×), азан ≈ 3 мин, каждый день 2026 года.
- Все города мира: пустых минут за год — **0**.
- Только страны ОИС (56 стран, 5 120 городов): 10 314 пустых минут в год ≈ **28 мин/сутки** (самый длинный провал 91 мин).
- Только Азия + Африка: 223 пустые минуты → их закрывают Европа и Америка.
- Волна Индонезия (~141° в.д.) → Атлантика (~17° з.д.): 158° × 4 мин ≈ 10,5 ч.

## Озвучка (voice.txt)
Aytishlaricha, Yer yuzida azon bir daqiqa ham to'xtamaydi. Rostmi? Tekshiramiz. Namoz vaqti quyoshga bog'liq, quyosh esa har to'rt daqiqada bir gradusga suriladi. Shuning uchun azon sayyora bo'ylab to'lqin bo'lib yuradi — sharqdan g'arbga. Bunday to'lqin beshta: bomdod, peshin, asr, shom va xufton. Bitta to'lqin Indoneziyadan Atlantikagacha o'n yarim soat yuradi. Raqamlarda tekshirdik: o'ttiz to'rt ming shahar, yilning har bir kuni — besh yuz yigirma besh ming olti yuz daqiqa. Jim daqiqalar — nol. Faqat musulmon davlatlarini olsak, kuniga yigirma sakkiz daqiqa jimlik chiqadi — uni Yevropa va Amerikadagi masjidlar yopadi. Nega shunday? Jimlik bo'lishi uchun beshala to'lqin bir vaqtda okeanga tushishi kerak. Lekin bittasi doim quruqlikda bo'ladi. Siz qaysi shahardan ko'ryapsiz? Izohga yozing va do'stingizga yuboring. Xulosa — ha: har daqiqada Yer yuzining qayerdadir azon yangraydi.

Fenrir, обычный темп (паузы > 0,3 с ужаты до 0,3 с), 62,5 с.

## Раскадровка (✅ — выбранный вариант)
1. Хук 0–4,4 с:
   - ✅ Глобус над Средней Азией ночью, волна бомдода с кольцами, сверху «0 DAQIQA / AZONSIZ — ROSTMI?», часы Ташкента.
   - Минарет на фоне глобуса.
   - Счётчик 1440 минут сразу.
2. «Rostmi? Tekshiramiz» 4,4–5,9 с:
   - ✅ Красное «ROSTMI?» + glitch, камера толкается к глобусу.
   - Лупа над картой.
3. Солнце 5,9–12 с:
   - ✅ Солнечная точка + белая линия полудня, плашка «NAMOZ VAQTI = QUYOSH», затем «1° = 4 DAQIQA».
   - Солнечные часы.
4. Волна 12–17,2 с:
   - ✅ Линия пешина бежит с Азии в Африку, камера ведёт её, «TO'LQIN / SHARQ → G'ARB».
   - Стрелка по карте.
5. Пять волн 17,2–22,9 с:
   - ✅ Линии появляются по слову: бомдод (синяя), пешин (белая), аср (золото), шом (оранжевая), хуфтон (фиолетовая) + легенда.
   - Пять колец вокруг Земли.
6. 10,5 часа 22,9–27,7 с:
   - ✅ Золотая дуга Индонезия → Атлантика рисуется, «10,5 SOAT».
   - Таймлапс часов.
7. Числа 27,7–37 с:
   - ✅ Все огни городов вспыхивают, счётчик «34 006 SHAHAR», сетка 1440 минут заполняется зелёным, «525 600», «0 JIM DAQIQA».
   - Таблица по странам (отклонено: провальный формат «таблицы»).
8. Только мусульманские страны 37–42,1 с:
   - ✅ Кольца только в странах ОИС, в сетке красные дыры, «28 DAQIQA — KUNIGA JIMLIK».
9. Европа + Америка 42,1–44,9 с:
   - ✅ Дыры закрываются, «YEVROPA + AMERIKA BO'SHLIQNI YOPADI».
10. «Nega?» 44,9–50,3 с:
   - ✅ Красное «NEGA?», затем камера над Тихим океаном, пять волн разом, «JIMLIK = 5 TO'LQIN OKEANDA».
11. Суша 50,3–52,9 с:
   - ✅ Линии ярче на суше, «BITTASI DOIM QURUQLIKDA».
12. Вопрос 52,9–57,4 с:
   - ✅ Камера к Ташкенту (зелёная точка), «SIZ QAYSI SHAHARDAN KO'RYAPSIZ?», «DO'STINGIZGA YUBORING».
13. Ответ + петля 57,4–63,1 с:
   - ✅ «JAVOB: HA», сноска с методикой, последние 0,7 с — возврат к кадру хука.

## Звук (премиум, без синтезированных SFX)
Музыка: «Wonders [cinematic background music][107 bpm]» (Freesound, CC0), фрагмент с 119,6 с, приглушается под голос.
SFX (Freesound, CC0): Deep Cinematic Impact (ZAZZ), Cinematic Sci-Fi Whoosh pass-by, Whoosh Fast Pass-By, Cyberpunk Glitch Hologram Transition, Data Reveal, Hacking Data Stream, Riser short, Shimmer, Shine Chime, Sparkle Burst, UI Soft Confirm Click, Gravity Force drone. Двухпроходный loudnorm −14 LUFS.

## Подпись
Aytishlaricha, Yer yuzida azon bir daqiqa ham to'xtamaydi 🌍 Tekshirdik: 34 006 shahar, 2026-yilning har bir daqiqasi — natija videoda 🤯 Siz qaysi shahardan ko'ryapsiz? Izohga yozing 👇 Do'stingizga yuboring!

#azon #namoz #islom #ozbekiston #mamurovlab

## Первый комментарий
Qaysi shahardan ko'ryapsiz? Faqat shahar nomini yozing 👇

## Обложка
Кадр глобуса с пятью волнами (t=20,9), «AZON / TO'XTAMAYDIMI? / 34 006 SHAHAR TEKSHIRILDI», красная плашка «0 DAQIQA JIMLIK?», шапка MAMUROVLAB #45 и карточка рекламы.
