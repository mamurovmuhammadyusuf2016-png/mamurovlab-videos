# 46 — «25 MILLION $ — RAD ETILDI»: rad etilgan qahramon

> **Обновление:** Gemini отказывал на герое в маске с линзами (слишком узнаваем). Герой в кадрах теперь **«Paper Kid»**: бумажная маска-оригами из газеты, длинный красный шарф, паркур. Актуальные промты — в `46-gemini-prompts.md`; блоки HERO LOCK и промты ниже — старая версия, только как описание сцен.

> **Как пользоваться файлом**
> 1. Откройте **Gemini** (gemini.google.com) → инструмент **«Создать изображение» / Create images**, модель **Nano Banana Pro** (режим «Thinking/Pro» — он лучше держит героя и текст в кадре).
> 2. **В Gemini загружайте не этот файл, а `46-gemini-prompts.md`** (чистые промты без названий франшизы) и **без референс-картинки** — иначе Gemini откажет «из-за интересов сторонних поставщиков контента».
> 3. Первым сообщением вставьте блок **«0. Мастер-промт для Gemini»** — он объясняет весь проект.
> 4. Дальше генерируйте **строго по порядку**, по одной картинке за сообщение: Hero sheet → World sheet → Storyboard sheet → ключевые кадры (A/B) → кадровые мэпы (слои) → обложка.
> 5. Начиная с шага 2, к каждому запросу прикрепляйте готовый **Hero reference sheet** (без референса из мультфильма) — так герой не «поплывёт». Для кадров B прикрепляйте ещё и кадр A этой сцены.
> 6. Если герой начал меняться (обычно после 10–15 картинок в одном чате) — откройте **новый чат**, прикрепите hero sheet + world sheet + референс, вставьте мастер-промт и продолжайте с нужного пункта.
> 7. Gemini ставит маленький значок ✦ в правом нижнем углу — это нормально: нижние 18 % кадра всё равно под интерфейсом Instagram, я его срежу/перекрою.
> 8. Скачайте все картинки в полном размере (кнопка «Скачать»), назовите как указано в таблице «Имена файлов» и принесите мне.
>
> Все промты — на английском (так модели рисуют точнее). Текст на экране — на узбекском; его я сделаю сам анимированной типографикой, поэтому в картинках узбекского текста **нет**.

---

## Почему герой «свой», а не Человек-паук из фильма
- Факты о Человеке-пауке — это рассказ/комментарий, это можно.
- Но если просить Gemini нарисовать «Spider-Man / Miles Morales / Marvel / Daily Bugle» — он откажет или выдаст ослабленную картинку, а Instagram может срезать охват за чужие логотипы.
- Поэтому в кадрах — **оригинальный герой в духе референса**: подросток в чёрном худи, маска с белыми угловатыми линзами, красные акценты, **своя эмблема** «узел паутины», газета называется **THE CITY WIRE**. Атмосфера референса сохраняется на 100 %, а в промтах нет запрещённых имён.

---

## Исследование: что проверено (источники в конце)

| # | Факт | Цифра в ролике | Статус |
|---|---|---|---|
| 1 | 1998: Marvel (Ike Perlmutter) предложил Sony права почти на всех героев — Iron Man, Thor, Black Panther, Ant-Man… за **$25 млн**. Sony отказалась: «Nobody gives a sh— about any of the other Marvel characters», купила только Человека-паука ($10 млн + 5 % сборов). Источник — книга Бена Фрица «The Big Picture» / WSJ | 25 000 000 $ | ✅ много источников |
| 2 | 1962: издатель Мартин Гудман — «People hate spiders», героя пустили в **последний выпуск** закрывающегося журнала Amazing Fantasy #15 | «Odamlar o'rgimchakni yomon ko'radi» | ✅ (со слов Стэна Ли) |
| 3 | Цена Amazing Fantasy #15 в 1962 — **12 центов**; экземпляр CGC 9.6 продан на Heritage 9.09.2021 за **$3,6 млн** — тогда мировой рекорд для комикса | 12¢ → 3 600 000 $ | ✅ |
| 4 | Кембридж, 2016 (Labonte et al., PNAS): чтобы лазать по стене «как Спайдермен», человеку нужны липкие подушечки на **~40 % поверхности тела** (≈80 % передней части), обувь — **размер 145 EU / 114 US** | 40 % | ✅ |
| 5 | «Into the Spider-Verse» (Оскар 2019): Майлза сначала анимировали «на двойках» — **12 кадров/с**, а по мере того как он становится героем — **24 кадра/с** | 12 → 24 | ✅ (детали сцен разнятся) |
| 6 | «Avengers: Endgame» (герои, от которых отказалась Sony) — **$2,8 млрд** в мире | 2 800 000 000 $ | ✅ |
| 7 | 2,8 млрд / 25 млн = **112 раз** | 112 BAROBAR | расчёт |

Запасные факты (если нужно заменить блок): Майлза создали Брайан Майкл Бендис и Сара Пикелли в 2011 (Ultimate Fallout #4), образ частично вдохновлён Дональдом Гловером; «Across the Spider-Verse» — ~1000 художников, 240+ персонажей, 6 визуальных стилей; «Brand New Day» (2026) — около $2,4 млрд к сентябрю 2026.

### Анализ канала → решения
- Хиты @mamurovlab: яркая картинка + один вопрос «Nega…?/Agar…?». Провал — чёрный фон с таблицами. **Риск:** референс чёрно-белый. **Решение:** это не «чёрный фон», а фактурный коллаж с глубиной, живой камерой и одним кричащим **красным** (герой + главная цифра). Никаких таблиц — каждое число становится предметом (штамп, ценник, счётчик, мерная лента).
- Первый кадр = главное число без заставки: **25 000 000 $**.
- Тема денег (сильная для канала) + «вау»-факты (репосты) + спор «Sony прав или нет?» (комментарии).
- Вопрос с ответом одним словом: **«Ha yoki yo'q?»**; ответ-развязка в последние 3 с: **«112 BAROBAR»**; петля: последний кадр = первый кадр.
- Повод переслать: «Marvel muxlisiga yuboring».
- Длительность: ~35 с.

---

## Единая нить
**«Rad etilgan qahramon»** — героя отвергали дважды (издатель в 1962, а Sony в 1998 отвергла *всех остальных*), но каждый раз «отказ» превращался в миллионы. Визуальный носитель — **газетный коллаж**: каждая сцена — новая газетная полоса, камера пролетает *сквозь* бумагу; герой на паутине — проводник, который «перелистывает» историю. Красный цвет = деньги и герой, всё остальное — газета.

**Сквозной приём:** в начале движение героя «на двойках» (рывками, 12 к/с, как Майлз в начале фильма), к сцене 6 — плавное 24/60 к/с. Зритель сам *чувствует* факт №5.

---

## Озвучка (voice.txt) — узбекский, числа словами
```
Yigirma besh million dollar — deyarli barcha Marvel qahramonlarining narxi.
Sony rad etdi. Ularga faqat bittasi kerak edi — Spayder-Men.
Qizig'i, uni ham bir marta rad etishgan. Oltmish ikkinchi yili noshir aytgan: «Odamlar o'rgimchakni yomon ko'radi». Va uni yopilayotgan jurnalning oxirgi soniga tiqib qo'yishgan.
O'sha jurnal o'n ikki sent edi. Ikki ming yigirma birinchi yili u uch million olti yuz ming dollarga sotildi.
Olimlar hisoblagan: devorga yopishish uchun tanangizning qirq foizi yopishqoq kaft bo'lishi kerak.
Multfilmda Maylsni avval sekundiga o'n ikki kadrda chizishgan. Qahramonga aylangan sari — yigirma to'rt.
Sony rad etgan qahramonlarning bitta filmi esa ikki milliard sakkiz yuz million yig'di.
Siz rozi bo'larmidingiz? Ha yoki yo'q — izohga bitta so'z.
```
~103 слова → ≈35 с (Fenrir, atempo ~1.2). Тайминги ниже — ориентир, точные возьму из пауз озвучки.

---

## Раскадровка (vizavi_motion: 3–5 вариантов на сцену, ✅ — выбран)

Музыка: собственный lo-fi boom-bap / jersey-бит ~90 BPM, винил-треск, скретчи на переходах, бас-дроп на «Rad etdi». SFX: рвущаяся бумага, печатный пресс, штамп, «тхвип» паутины (свой синтез), кассовый аппарат, затвор камеры, комикс-«поп».

### S1 · 0,0–3,2 с · ХУК «25 000 000 $»
- Голос: «Yigirma besh million dollar — deyarli barcha Marvel qahramonlarining narxi.»
- Экран: **25 000 000 $** (красный штамп, с 1-го кадра), под ним «DEYARLI BARCHA QAHRAMONLAR».
- Варианты: (1) ✅ Герой висит на паутине вниз головой прямо перед камерой, за ним газетная стена, на которой красным штампом уже стоит 25 000 000 $ — камера с 1-го кадра пикирует вниз вдоль паутины, цифры отскакивают от бумаги; (2) Ценник на ниточке паутины крутится перед объективом; (3) Аукционный молоток бьёт по газете; (4) Пачка долларов-газет разлетается.
- Почему ✅: число + герой + референс в одном кадре, движение с первого кадра.
- Камера: вертикальный «drop» сверху вниз + лёгкий крен 6°, параллакс 3 слоёв (газетная стена / вырезки / герой / летящие обрывки на переднем плане), motion blur на падении. DOF: фокус на штампе → на маске.
- Переход: герой резко качается вправо — его тело перекрывает кадр (wipe силуэтом) → S2.
- Звук: удар бочки + штамп «ТУК» синхронно с 1-м кадром, «тхвип».

### S2 · 3,2–6,0 с · «Sony rad etdi. Faqat bittasi»
- Экран: «RAD ETILDI» (красная печать поверх), затем «FAQAT BITTASI».
- Варианты: (1) ✅ Стена из газетных вырезок-силуэтов безликих героев (плащи, молоты, шлемы — обобщённые, без узнаваемых персонажей) — каждая вырезка отрывается и улетает, остаётся одна: наш герой в луче света; (2) Карточки героев на столе, рука отодвигает все, кроме одной; (3) Контракт, где все строки зачёркнуты красным, кроме одной; (4) Лифт с героями, двери закрываются.
- Камера: трак влево вдоль стены, вырезки срываются с motion blur; в конце push-in на героя, фон уходит в боке.
- Переход: камера ныряет в зрачок-линзу маски (белая вспышка) → S3.
- Звук: бас-дроп на «rad etdi», серия «ррыв-ррыв» бумаги, на «bittasi» — тишина 0,2 с + одинокий «динь».

### S3 · 6,0–11,5 с · 1962: «Odamlar o'rgimchakni yomon ko'radi»
- Экран: «1962», цитата «ODAMLAR O'RGIMCHAKNI YOMON KO'RADI» (буквы-вырезки как записка), затем «OXIRGI SON».
- Варианты: (1) ✅ Старая типография: печатный пресс выплёвывает газету с заголовком «PEOPLE HATE SPIDERS!», красный штамп «CANCELLED» бьёт по стопке журналов, наш герой — маленький рисунок на последней странице последнего журнала; (2) Кабинет издателя 60-х, сигарный дым, перечёркнутый эскиз; (3) Мусорная корзина с журналами; (4) Календарь 1962, лист отрывается.
- Камера: облёт печатного пресса по дуге (низкий ракурс), бумага летит через кадр на переднем плане; финал — top-down на стопку журналов, наезд в последнюю страницу.
- Движение героя «на двойках» (рывками) — как черновой рисунок.
- Переход: страница переворачивается прямо на камеру (page-flip) → S4.
- Звук: лязг пресса в ритм бита, штамп, скрип бумаги.

### S4 · 11,5–17,0 с · 12¢ → 3 600 000 $
- Экран: ценник «12¢» → счётчик бешено крутится → «3 600 000 $» + «2021».
- Варианты: (1) ✅ Винтажный журнал (своя обложка: герой на паутине, надпись «AMAZING TALES #15», цена 12¢ в углу) лежит в прозрачном слэбе-футляре под стеклом аукциона; ценник 12¢ раскручивается как барабан игрового автомата до 3 600 000 $, вспышки фотокамер; (2) Монета 12 центов превращается в слиток; (3) Линия графика цены с 1962 по 2021; (4) Аукционный молоток.
- Камера: орбита 30° вокруг футляра, блики на стекле, фокус-пулл с ценника на журнал; вспышки — белые кадры 1–2 фрейма.
- Переход: вспышка камеры → белый → S5 (из белого проявляется схема тела).
- Звук: кассовый аппарат «ка-чинг», щёлканье барабанов, вспышки-затворы.

### S5 · 17,0–22,0 с · Наука: 40 %
- Экран: «KEMBRIJ, 2016», **«40%»** (красный), «TANANGIZNING 40% — YOPISHQOQ KAFT».
- Варианты: (1) ✅ Герой распластан на кирпичной стене (вид сверху вниз, головокружительная высота города), поверх — чертёжная схема в стиле старого научного журнала: силуэт человека, 40 % поверхности заливаются красной сеткой паутины; рядом гигантский кроссовок «размер 145»; (2) Геккон рядом с человеком; (3) Лабораторный стол с микроскопом; (4) Весы «человек vs липучка».
- Камера: вертикальный «головокружительный» dolly-zoom (vertigo) вдоль стены вниз, город внизу уходит в блюр; заливка процентов идёт снизу вверх.
- Переход: герой срывается со стены, падает «на двойках» → кадр распадается на кадры плёнки → S6.
- Звук: тревожный стринг-райзер, «скрип» резины по кирпичу, «пик-пик-пик» заливки.

### S6 · 22,0–27,0 с · 12 кадров → 24 кадра
- Экран: «12 KADR/SEK» → «24 KADR/SEK», мини-кинолента с номерами кадров.
- Варианты: (1) ✅ Флипбук: герой прыгает между крышами, сначала рывками (12 к/с, видны отдельные рисунки, лёгкий дубль-контур), на «qahramonga aylangan sari» — переключается в плавные 60 к/с с motion blur и полётом камеры; на полях — лента кадров 1…12 → 1…24; (2) Аниматорский стол со стопкой листов; (3) Секундомер; (4) Две половины экрана рывки/плавно.
- Почему ✅: факт показан самим монтажом, зритель чувствует разницу.
- Камера: на 12 к/с — статичные «комиксные панели», на 24 к/с — непрерывный пролёт за героем через газетный город, сильный параллакс.
- Переход: герой пролетает сквозь газетную полосу с заголовком «2.8 BILLION» → S7.
- Звук: бит на половинной скорости → на «yigirma to'rt» бит удваивается + скретч.

### S7 · 27,0–32,0 с · Расплата: 2 800 000 000 $
- Экран: **2 800 000 000 $**, «SONY RAD ETGAN QAHRAMONLAR — BITTA FILM».
- Варианты: (1) ✅ Гигантская газетная полоса-разворот: силуэты отвергнутых героев (те же вырезки из S2!) теперь возвращаются, собираются в строй на фоне взлетающих миллиардов-банкнот из газетной бумаги; наш герой сидит на краю заголовка спиной к нам и смотрит на это; (2) Кассовые чеки сборов; (3) Две чаши весов 25 млн / 2,8 млрд; (4) Кинотеатр.
- Камера: крейн вверх из-за спины героя — раскрывается масштаб полосы, банкноты пролетают через передний план с motion blur.
- Переход: красная полоса «25 000 000 $ vs 2 800 000 000 $» сжимается в одну строку → S8.
- Звук: оркестровый хит + «ка-чинг», бит на максимуме.

### S8 · 32,0–35,5 с · Вопрос + ответ + петля
- Экран: «SIZ ROZI BO'LARMIDINGIZ?», кнопки «HA / YO'Q» (как вырезки), в последние 3 с — **«112 BAROBAR»** (2,8 млрд ÷ 25 млн), маленьким — «Marvel muxlisiga yuboring».
- Варианты: (1) ✅ Герой поворачивает голову прямо в камеру (линзы маски сужаются — «прищур»), за ним газетная стена; две вырезки HA/YO'Q приклеиваются по бокам; последний 0,5 с — герой взлетает вверх по паутине и камера падает вниз — это ровно первый кадр S1 (петля); (2) Голосование-«стикер»; (3) Монетка подбрасывается; (4) Телефон с комментарием.
- Звук: бит обрывается, остаётся винил-треск + «тхвип» в момент петли.

---

## 0. Мастер-промт для Gemini (вставить первым сообщением)

```
You are my art director and image generator for a vertical Instagram Reel (9:16, 1080×1920).
Attached: (1) this MD file with the full concept, (2) a style reference image: a black-and-white
newspaper/comic-page collage wall with one hooded masked teen hero rendered in black with bright red accents.

PROJECT: a 35-second fact video titled "The rejected hero" — the story of how a spider-themed comic hero
was rejected twice (1962 publisher: "people hate spiders"; 1998 a studio refused to buy almost all other
heroes for $25M and took only him) and how every rejection turned into millions.

IMPORTANT RULES
- Our hero is an ORIGINAL character (described in HERO LOCK). Do not draw any existing franchise
  character, logo, studio logo or real newspaper masthead. Our newspaper is called "THE CITY WIRE".
- Keep the reference's visual language exactly (see STYLE LOCK).
- No Uzbek/Russian text in images. English newspaper headlines inside the art are welcome when I give them.
- Aspect ratio: 9:16 vertical (1080×1920) for every frame unless I say otherwise; reference sheets are 16:9.
  Keep important elements away from the top 12% and bottom 18% (Instagram UI) and out of the bottom-right corner.
- One image per message. When I say "next", generate the next item in the order of this file.
- From step 2 on, always use the Hero Reference Sheet you generated as the identity reference:
  same mask lenses, hoodie, emblem, proportions, colors. Never redesign the hero.

Confirm you understand by summarising the hero, the style and the 8 scenes in 8 short lines.
Then wait for my "next".
```

### STYLE LOCK (вставлять в конец каждого промта)
```
STYLE LOCK: high-contrast black-and-white newsprint collage aesthetic, layered torn newspaper and old comic
pages, halftone Ben-Day dots, xerox grain, ink splatter, slight print misregistration, tape and paper-edge
shadows, rough comic ink lines with hatching. Palette strictly grayscale (#0E0E0E to #EDEBE6) plus ONE spot
color: vivid comic red #E3261C, used only on the hero's accents, web lines that matter and the key number.
Pure white for mask lenses. Dramatic directional light from top-left, deep blacks, crisp edges, cinematic
depth with foreground paper scraps out of focus. Graphic-novel meets street-art poster, stylized 2.5D,
not photoreal, no 3D plastic look. Vertical 9:16 composition.
```

### HERO LOCK (вставлять во все кадры с героем)
```
HERO LOCK — "Wire": an original slim athletic teenage street-hero, 16–17 y.o., ~1.75 m, long limbs.
Black oversized hoodie with hood always up; hood edges trimmed with thin white piping; on the chest an
ORIGINAL red emblem: a small knotted web-knot symbol (four curved strands tied in a knot), not a spider
silhouette. Full-face matte black mask with a faint embossed web texture; two large angular white eye
lenses with thick red outlines (sharp almond shape, slightly asymmetric for attitude). Black jogger shorts
over black leggings with thin red web-line graphics on the left thigh. Red tape wraps on both wrists,
black fingerless gloves with red fingertips. Tall red socks, black-and-red high-top sneakers with white
soles. Red web lines shoot from the wrists. Silhouette: hood + big lenses are readable at thumbnail size.
```

### NEGATIVE (добавлять, если модель уходит не туда)
```
Avoid: existing superhero characters or costumes, spider logo on chest, studio or publisher logos,
real newspaper names, full-color backgrounds, glossy 3D render, extra fingers, warped lenses,
garbled body anatomy, text in Uzbek or Russian, watermarks.
```

---

## 1. HERO REFERENCE SHEET (`01_hero_sheet.png`)
```
Create a professional character turnaround / model sheet for the hero "Wire" on a light newsprint-grey
background with faint halftone and subtle newspaper texture.
Layout: 16:9 landscape (this sheet only):
- Top row: full-body turnaround — front, 3/4 front, side, back — neutral standing pose, same scale,
  thin ground line, height marks.
- Middle row: 4 action poses — hanging one-handed from a red web line (like the style reference),
  crouching on a ledge, mid-air swing with web, wall-crawling.
- Bottom row: close-ups — mask front with lens shapes, mask 3/4, lens expressions (neutral / narrowed /
  wide surprise), chest web-knot emblem, wrist tape + red web-shooter glow, sneaker side view.
- A small color swatch strip: #0E0E0E, #3A3A3A, #9A9A9A, #EDEBE6, #E3261C, #FFFFFF.
- Small English labels only ("FRONT", "3/4", "SIDE", "BACK", "LENSES", "EMBLEM").
[HERO LOCK] [STYLE LOCK]
```

## 2. WORLD / STYLE REFERENCE SHEET (`02_world_sheet.png`)
```
Create a style bible board for the video world, 16:9 landscape, 9 tiles in a 3×3 grid, thin white gutters:
1) the newspaper-collage wall (fictional masthead "THE CITY WIRE", headlines like "WHO IS THE MASKED
   KID?", "CITYWIDE SEARCH"), 2) close-up halftone texture and torn paper edge, 3) a 1962-style printing
   press in ink-drawing style, 4) a vintage comic book cover "AMAZING TALES #15" with price "12¢"
   (original design), 5) a glass auction slab case with spotlight, 6) a 1960s scientific diagram of a
   human silhouette with measurement lines, 7) a newspaper-city skyline made of stacked newsprint
   buildings, 8) red typography test: big stamped number "$25,000,000" with ink bleed,
   9) red web line studies (thin, thick, splattered).
Each tile labelled with a small number only.
[STYLE LOCK]
```

## 3. STORYBOARD REFERENCE SHEET (`03_storyboard.png`)
```
Create a cinematic storyboard sheet (16:9 landscape) for a vertical 35-second reel: 8 vertical 9:16 panels in a 4×2 grid
on a light grey sheet, each panel with a small number (1–8), a thin arrow showing camera movement
and a one-line English caption under it. Rough-but-polished ink storyboard with grey wash and the same
single red accent. Use the attached hero sheet for the hero.
1 "DROP-IN: hero hangs upside-down on red web in front of newspaper wall stamped $25,000,000 — camera dives down"
2 "Wall of faceless generic hero cut-outs tears away, only our hero remains in a spotlight"
3 "1962 printing press prints headline PEOPLE HATE SPIDERS! — red CANCELLED stamp on a stack of comics"
4 "Vintage comic AMAZING TALES #15 in a glass auction slab, price tag 12¢ spinning to $3,600,000, camera flashes"
5 "Hero flat on a brick wall high above the city, scientific diagram overlay: 40% of body in red web mesh"
6 "Flipbook jump between rooftops: left half choppy drawn frames, right half smooth motion-blurred flight"
7 "Hero sits on the edge of a giant headline, back to camera, watching rejected hero cut-outs return under flying money"
8 "Hero turns to camera, lenses narrowed, two paper cut-out tags on both sides — loop back to panel 1"
[HERO LOCK] [STYLE LOCK]
```

---

## 4. КЛЮЧЕВЫЕ КАДРЫ (A = начало сцены, B = конец сцены)
Каждый кадр: **9:16 вертикаль** (в начале промта пишите `Vertical 9:16 image.`). Все с приставкой: `Use the attached hero sheet for identity.` и окончанием `[HERO LOCK] [STYLE LOCK]` (где есть герой).

### S1 — Хук
**S1_A** (`S1_A.png`) — первый кадр ролика
```
Vertical keyframe. Extreme dynamic upside-down shot: the hero hangs head-down from a single glowing red web
line attached above the frame, arms loose, hood falling, his masked face in the upper-middle third, big white
lenses staring straight into the lens. Behind him a massive wall of layered newspaper pages ("THE CITY WIRE",
headlines "NO DEAL!", "STUDIO SAYS NO") with a huge red rubber-stamp number "$25,000,000" with ink bleed,
placed across the middle of the wall right behind his shoulders, fully readable. Foreground: blurred torn
paper scraps flying toward camera. Low-angle wide lens, strong depth, slight 6° roll.
```
**S1_B** (`S1_B.png`)
```
Same scene a moment later: the hero swings hard to the right, his body large and motion-blurred, covering the
right half of the frame like a wipe; the "$25,000,000" stamp visible on the left, paper scraps in motion.
```

### S2 — Отказ
**S2_A**
```
A long newspaper wall covered with 9 paper cut-out silhouettes of generic, faceless heroes (one with a cape,
one with a hammer shape, one in armor helmet shape, one with a shield shape — all plain grey paper
silhouettes, not recognizable characters) taped in a row. A huge red stamp "REJECTED" slammed diagonally across
the row. Our hero's cut-out is the smallest one at the far right. Side angle, strong perspective down the wall.
```
**S2_B**
```
All the generic silhouettes are torn off and flying away in the wind as paper scraps, motion-blurred; only our
hero remains on the wall, now real and three-dimensional, crouched, lit by a single hard spotlight from above,
the rest of the wall in deep shadow. Push-in framing, hero centered, background soft bokeh paper.
```

### S3 — 1962
**S3_A**
```
1962 print shop in ink-illustration style: a giant black rotary printing press seen from a dramatic low angle,
fresh newspapers flying out with the headline "PEOPLE HATE SPIDERS!" and date "1962". Grey haze, hanging lamps,
paper streams crossing the foreground. No hero yet. Red used only for a small red "FINAL ISSUE" tag on a stack.
```
**S3_B**
```
Top-down view of a stack of vintage comic magazines on a wooden table, a big red rubber stamp "CANCELLED"
being pressed onto the top copy, ink splatter. The top copy is open on its last page, where a small drawing of
our hero is printed in a single comic panel. A hand with an ink-stained sleeve holds the stamp.
```

### S4 — 12 центов → 3,6 млн
**S4_A**
```
Vintage comic book (original design) "AMAZING TALES #15", cover shows our hero swinging over a city, price
circle "12¢" in the corner. It lies inside a transparent graded slab case on black velvet, under a single museum
spotlight. A paper price tag on a red string hangs in front showing "12¢". 3/4 angle, glass reflections.
```
**S4_B**
```
Same slab case, now on an auction podium, many camera flashes bursting from darkness, the paper price tag is
replaced by a mechanical slot-machine style counter showing "$3,600,000" in red, a small plate "2021".
Paper confetti in the foreground, strong flare.
```

### S5 — 40 %
**S5_A**
```
Vertigo shot: the hero is spread flat on a vertical brick wall of a tall building, seen from above looking down
the wall to tiny newspaper-texture streets far below. His hands and sneakers press into the bricks. Wind pulls
his hoodie. Strong depth, foreground bricks sharp, street deeply blurred.
```
**S5_B**
```
Same pose, but a 1960s scientific diagram is overlaid like a transparent blueprint sheet: thin ink measurement
lines, a human silhouette outline around the hero where 40% of the body surface is filled with a red web mesh,
a big red label "40%" and, next to him, a comically gigantic sneaker labeled "SIZE 145" with a measuring tape.
Small English note "CAMBRIDGE, 2016".
```

### S6 — 12 → 24 кадра
**S6_A**
```
Comic-panel flipbook look: the hero mid-jump between two newspaper-textured rooftops shown as 3 overlapping
discrete drawing poses (like onion-skin animation frames), each slightly offset, rough pencil construction lines
visible, a film strip along the left edge with frame numbers 1–12. Choppy, hand-drawn feel.
```
**S6_B**
```
Same jump, now one single fluid hero in full motion: long motion blur streaks, red web lines stretching to the
edge of frame, camera chasing behind and slightly below, buildings rushing past with parallax, film strip on the
left now shows frame numbers 1–24 and blurs.
```

### S7 — 2,8 млрд
**S7_A**
```
Over-the-shoulder from behind: the hero sits on the top edge of a gigantic newspaper headline block (the
letters are huge 3D cut paper), legs dangling, looking out at a vast newsprint city at night. In the sky, the
same grey paper cut-out silhouettes of generic heroes from earlier float back into formation.
```
**S7_B**
```
Crane-up wide shot: the same scene from higher, banknotes made of newspaper flying through the foreground,
the giant headline now reads "$2,800,000,000" in red stamped ink. The tiny hero silhouette on its edge.
```

### S8 — Вопрос и петля
**S8_A**
```
Medium close-up, the hero turns his head straight to the camera, lenses narrowed into a sly squint, hood
framing the mask, newspaper wall behind softly out of focus. Two empty torn paper tags taped on the left and
right sides of the frame (blank, for text later). Leave the area above his head empty.
```
**S8_B** = **S1_A** (тот же кадр — петля, генерировать не нужно).

---

## 5. КАДРОВЫЕ МЭПЫ (слои для параллакса и живой камеры)
Мне нужны слои отдельно, чтобы двигать камеру с глубиной (передний / средний / задний план).
Для каждого кадра из списка ниже сделайте 3 картинки:

- **BG (фон без героя)**: `Same scene as S1_A but WITHOUT the hero and without foreground scraps — only the background, extend it 20% wider and taller than the frame so it can be panned.`
- **HERO (герой на зелёном)**: `The hero exactly as in S1_A, same pose, same lighting, isolated on a flat pure chroma green background #00FF00, no shadow on the background, sharp edges, full body visible including the web line.`
- **FG (передний план на зелёном)**: `Only the foreground elements of S1_A — flying torn paper scraps, red web strands, ink splatters — isolated on flat pure chroma green #00FF00, sharp, no motion blur.`

Список кадров для мэпов: **S1_A, S2_B, S3_A, S4_A, S5_A, S6_B, S7_A, S8_A** (8 × 3 = 24 картинки).

Отдельно, на зелёном фоне #00FF00 (нужны для анимации):
```
Asset sheet on flat chroma green #00FF00, each item separated with space, no shadows:
9 grey paper cut-out silhouettes of generic faceless heroes (cape, hammer, armor helmet, shield, bow,
two-tails, winged, giant, small), a red rubber stamp "REJECTED", a red stamp "CANCELLED",
a paper price tag "12¢", 6 torn newspaper strips with headlines, 8 red web line strokes of different shapes.
[STYLE LOCK]
```
(`A_assets.png`)

---

## 6. ОБЛОЖКА (`cover.png`)
```
Instagram Reels cover, vertical 9:16. The hero hanging one-handed from a red web line in the center,
exactly like the attached style reference composition, newspaper collage wall behind. Large empty dark zone in
the upper third for a title (I will add the text). One huge red stamped number "$25,000,000" across the
middle-lower part behind the hero's legs, partially covered by his body. Keep everything important between
15% and 85% of the height (profile grid crops to 3:4).
[HERO LOCK] [STYLE LOCK]
```
Заголовок на обложку (сделаю сам): **«25 MLN $ — RAD ETILDI»**.

---

## 7. Если пойдём в Flow (живые 8-секундные клипы)
Ingredients: `01_hero_sheet.png` + нужный кадр A. Frames to video: A → B.
```
9:16, 8 seconds. Stylized black-and-white newsprint comic world with one red accent, 2.5D illustrated look,
halftone texture stays stable. [Описание действия сцены из раскадровки]. Camera: [путь камеры из раскадровки].
The hero keeps the exact same mask, lenses, hoodie and emblem. No text changes, no new characters.
```
Для S1 и S6_A добавить: `animated on twos, 12 drawings per second, choppy hand-drawn feel`; для S6_B: `smooth fluid motion with motion blur`.

---

## Имена файлов (что принести мне)
| Файл | Что |
|---|---|
| 01_hero_sheet.png | Hero reference sheet |
| 02_world_sheet.png | Style bible |
| 03_storyboard.png | Сториборд 8 панелей |
| S1_A … S8_A, S1_B … S7_B | Ключевые кадры (15 шт.) |
| S1_A_BG / _HERO / _FG … | Кадровые мэпы (24 шт.) |
| A_assets.png | Вырезки, штампы, паутина |
| cover.png | Обложка |

Минимум, чтобы начать: 01, 02, 03, все A-кадры, мэпы S1_A и S8_A, A_assets, cover.

---

## Подпись к посту
Sony'ga deyarli BARCHA Marvel qahramonlarini 25 million dollarga taklif qilishgan 🤯 Ular rad etdi va faqat bittasini oldi 🕸️ Siz rozi bo'larmidingiz? HA yoki YO'Q — izohga bitta so'z 👇 Marvel muxlisi do'stingizga yuboring!

---

## Источники
- Sony и $25 млн: https://qz.com/1209392/sony-turned-down-the-rights-to-black-panther-and-the-avengers-in-1998 · https://www.slashfilm.com/556316/sony-marvel-deal/
- «People hate spiders» / Amazing Fantasy #15: https://www.cbr.com/amazing-fantasy-trivia-facts-spiderman-first-comic/ · https://en.wikipedia.org/wiki/Amazing_Fantasy
- $3,6 млн (2021): https://www.cgccomics.com/news/article/9418/Amazing-Fantasy-breaks-record/ · https://www.hollywoodreporter.com/movies/movie-news/first-spider-man-comic-book-record-sale-1235010420/
- Кембридж, 40 %: https://www.cam.ac.uk/research/news/why-spider-man-cant-exist-geckos-are-size-limit-for-sticking-to-walls
- 12 → 24 кадра: https://comicbook.com/marvel/news/spider-man-into-the-spider-verse-vfx-animation-break-down · https://www.cgspectrum.com/blog/spider-man-into-the-spider-verse-how-they-got-that-mind-blowing-look
- Майлз Моралес: https://en.wikipedia.org/wiki/Miles_Morales
- Across the Spider-Verse (1000 художников, 240+ персонажей): https://www.axios.com/2023/06/01/spiderman-across-the-universe-animation-latino
- Avengers: Endgame ≈ $2,8 млрд: https://en.wikipedia.org/wiki/Avengers:_Endgame
- Brand New Day ≈ $2,4 млрд: https://fortune.com/2026/09/07/spider-man-2-4-billion-six-straight-weeks-best-summer-since-pandemic-hollywood/

---

## План Flow: лимит 3 клипа (06.12)
- **F1** (S1→S2): Frames to video, первый кадр S1_A → последний S2_B. Вырезки-силуэты, которые улетают, добавляю сам слоем.
- **F2** (S5→S6): первый кадр S5_A → последний S6_B. Первую половину прыжка делаю рывками (12 к/с), дальше плавно.
- **F3** (S7→S8): Ingredients hero + world sheet. Сидит на заголовке, поворачивается к камере, выпрыгивает вверх — это стык петли.
- S3 (станок) и S4 (журнал) — 2.5D-анимация стоп-кадров: слои, камера, частицы, вспышки. Героя в этих сценах нет, живое видео не нужно.

---

## Сборка (06.12)
- Озвучка: Gemini TTS Fenrir, паузы ужаты, atempo 1.2 → 37,6 с; ролик 40,75 с (ответ «112 BAROBAR» в последние 2,7 с, петля в первый кадр).
- Видео: F1 (хук + отказ), F2 (бег, первая половина 12 к/с с onion skin, потом плавно 24), F3 (вопрос, прищур, нырок в стену → петля). S2_A, S3 (станок, мастхеды «New York Times» закрыты наклейками THE CITY WIRE), S4 (журнал в боксе + вспышки), S5 (стена: герой вырезан rembg, фон inpaint + DOF, вертиго-параллакс, заливка 40 %), S7 (ночной газетный город, буря купюр, счётчик 2,8 млрд) — 2.5D из стоп-кадров.
- Звук: свой синтез — lo-fi boom-bap 90 BPM (Dm–Bb–F–C), винил; в 1962 полутемп и «старый» фильтр; SFX штампы, бумага, станок, касса, вспышки, проектор 12→24, скретчи, райзеры. −14 LUFS.
- Обложка: S1_A + «25 MLN $ / RAD ETILDI! / NEGA?».

## Подпись (финал)
1998-yil: Sony'ga deyarli BARCHA Marvel qahramonlarini 25 million dollarga taklif qilishgan 🤯 Ular rad etdi va faqat bittasini oldi — Spider-Man 🕸️ Keyin o'sha rad etilgan qahramonlar bitta filmda 2,8 milliard dollar yig'di. Siz Sony o'rnida rozi bo'larmidingiz? HA yoki YO'Q — izohga bitta so'z 👇 Marvel muxlisi do'stingizga yuboring! #spiderman #marvel #mamurovlab
