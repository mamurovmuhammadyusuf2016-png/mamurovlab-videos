# 47 — Промпты для Gemini (ролик «10 LIRA», рваный постер)

> **Порядок**
> 1. **Новый чат** → «Создать изображение» → **Nano Banana Pro**.
>    - Референс и другие файлы не прикрепляйте: в нём логотип, а логотип — причина отказа.
>    - Первое сообщение — **блок 0**.
> 2. Генерируйте по порядку, **одна картинка за сообщение**: 01 → 02 → 03 → K1…K8 → мэпы → ассеты → обложка.
> 3. С шага 03 прикрепляйте `01_car_sheet` и `02_world_sheet`. Так машина и стиль не «поплывут».
> 4. Если машина начала меняться (обычно после 10–15 картинок), откройте новый чат: блок 0 + оба листа, и продолжайте.
> 5. **Если отказ:** уберите из промпта слово `Italian` и фразу `Y-shaped headlights`, повторите.
> 6. Скачивайте в полном размере, называйте как в заголовках (`K1.png` и т. д.).
> 7. Значок ✦ в углу — не страшно, я перекрою.

---

## 0. Первое сообщение
```
You are my art director and image generator for a vertical short video (9:16).
PROJECT: "The Beast Under the Paper" — a 33-second documentary-style story about a tractor maker who was
insulted by a famous car maker and answered by building his own supercar. Everything is shown as one giant
torn street poster: every scene is a new layer of ripped paper, and a black supercar bursts out of it.
RULES
- Visual language: STYLE LOCK. The hero car: CAR LOCK. Never redesign the car.
- No logos, no badges, no brand names, no readable words anywhere in the images (I add all text myself).
  Empty torn labels, blank stickers and blank red tags are welcome as design elements.
- People are only silhouettes, seen from behind or backlit — no faces.
- Aspect ratio 9:16 vertical for every frame unless I say otherwise; reference sheets are 16:9.
- Keep important elements away from the top 12% and bottom 18% and out of the bottom-right corner.
- One image per message, in the order I send.
Reply with one line: "Ready".
```

## STYLE LOCK (в конец каждого промпта)
```
STYLE LOCK: gritty street-poster collage. Layers of torn and ripped paper posters and old newsprint in
off-white, cream and aged beige, deep curled torn edges with thick paper fibers and cast shadows, staples,
strips of brown masking tape, creases, grime, water stains, halftone dots, xerox grain. Huge distressed black
block-print shapes (no letters). Palette: black, charcoal, cream paper and ONE spot color — deep crimson red
#C8161D, used for wide dry-brush paint strokes, red paper blocks and accents. Dark wet asphalt with glossy
reflections. Moody cinematic low-key light, high contrast, deep blacks, light film grain, shallow depth of
field, photoreal materials, editorial poster art direction.
```

## CAR LOCK (во все кадры с машиной)
```
CAR LOCK — the hero car: a low, extremely wide mid-engine V12 hypercar with a sharp angular wedge silhouette,
faceted hexagonal surfaces, a pointed nose, aggressive hexagonal air intakes, Y-shaped white LED headlights,
a tall fixed rear wing, scissor doors. Body in black forged carbon with a subtle marbled pattern, thin crimson
red pinstripes along the lower edges and red brake calipers, black wheels. No logos, no badges, no plates.
```

## OLD CAR LOCK (красный GT 60-х, только в K1, K2, K8)
```
OLD CAR — a 1960s red front-engine V12 grand tourer coupe: long rounded bonnet, round headlights under glass
covers, oval chrome grille, wire wheels, slim chrome bumpers, glossy crimson paint. No logos, no badges.
```

---

## 01. Лист машины → `01_car_sheet.png`
```
16:9 landscape vehicle reference sheet of the hero car on a cream paper background with faint halftone.
Top row: front, front 3/4, side profile, rear 3/4, rear — same scale and same height line.
Bottom row: close-ups — the Y-shaped headlight lit at night, the hexagonal intake, the forged-carbon texture,
the red brake caliper, the scissor door open. Color swatches: black, charcoal, cream, crimson red.
No text, no labels.
[CAR LOCK] [STYLE LOCK]
```

## 02. Лист мира → `02_world_sheet.png` (если отказ на машине — сделать первым как пробу)
```
16:9 landscape style board, 3×3 grid of tiles with thin black gutters, no text:
1) a wall of layered torn posters with a deep ripped hole in the middle; 2) macro of a torn paper edge with
fibers and a staple; 3) three wide crimson dry-brush strokes on cream paper; 4) blank torn stickers and a blank
barcode-style label without numbers; 5) wet black asphalt at night with reflections of headlights;
6) a worn tractor clutch disc and a clean sports-car clutch disc side by side; 7) a black bull drawn in ink on
newsprint; 8) a 1970s red farm tractor in a dusty yard; 9) a dark hangar lit by overhead spotlights.
[STYLE LOCK]
```

## 03. Раскадровка → `03_storyboard.png` (прикрепить 01 и 02)
```
16:9 landscape storyboard sheet: 8 vertical panels in a 4×2 grid, separated by torn paper gutters,
each panel with a small camera-move arrow, numbers 1–8 only, no other text.
1 two identical clutch discs on torn paper, left one old and greasy next to a tractor wheel, right one clean
  next to a red 1960s coupe wheel, a crimson brush slash between them;
2 frosted glass office door, the backlit silhouette of a man at a desk, another man in a work jacket seen from
  behind, a red 1960s coupe outside the window;
3 night, a wall of torn posters, the hero car bursting through toward the camera, paper shreds exploding;
4 a black ink bull charging out of torn paper, star-constellation lines in chalk behind it;
5 an old engraving of a 19th-century bullring, a matador lowering his sword in front of a bull;
6 rows of 1970s farm tractors in a dusty yard with mountains behind, a crimson paint slash across;
7 top-down view of a grid of identical black hypercars in a dark hangar under spotlights;
8 a poster ripped vertically in two halves: left the red 1960s coupe, right the black hypercar, face to face.
[CAR LOCK] [OLD CAR] [STYLE LOCK]
```

---

## Ключевые кадры (9:16; прикреплять 01 и 02; каждый начинается с `Vertical 9:16 image.`)

**K1** — первый кадр ролика, хук
```
Vertical 9:16 image. Extreme close-up still life on a wall of torn cream posters: two identical clutch discs
side by side at the same size. The left disc is old, greasy and worn, half covered by a torn strip, next to
the edge of a big rubber tractor tyre. The right disc is clean and shiny, next to a chrome wire wheel of a red
1960s coupe. A wide crimson dry-brush stroke slashes diagonally between them. Two blank cream paper tags hang
on strings above the discs. Blurred paper scraps in the foreground, low raking light.
[OLD CAR] [STYLE LOCK]
```
**K2** — «Sen traktorchisan»
```
Vertical 9:16 image. A 1960s car-factory office seen through a half-open frosted-glass door: the backlit
silhouette of a stern man in a suit and dark glasses sitting behind a big desk. In the foreground, out of
focus, the shoulders and back of a strong man in a work jacket, seen from behind. Through the office window a
red 1960s coupe is parked in the sun. The whole image is printed on torn newsprint layers, ripped at the edges,
with a crimson paint slash across the glass. No faces.
[OLD CAR] [STYLE LOCK]
```
**K2b** — вставка, мастерская
```
Vertical 9:16 image. A 1960s workshop printed on torn posters: an old red farm tractor and the red 1960s coupe
side by side, both bonnets open, a mechanic's greasy hands in the foreground holding up two identical clutch
discs, one in each hand. Shallow depth of field, warm dusty light. No faces.
[OLD CAR] [STYLE LOCK]
```
**K3_START** — первый кадр для Flow
```
Vertical 9:16 image. Night. A huge wall of layered torn posters and newsprint fills the frame, with crimson
dry-brush strokes and blank stickers. Wet black asphalt in the foreground with reflections. Behind the paper,
in the center, two Y-shaped white headlights glow through it, the paper bulges forward and cracks start to
rip around the light. Low camera at ground level, symmetrical composition, thin smoke near the ground.
[CAR LOCK] [STYLE LOCK]
```
**K3_END** — последний кадр для Flow
```
Vertical 9:16 image. Same wall, same camera: the hero car has burst through a big ragged hole in the poster
wall and stands in the opening, front view slightly from the left, headlights on and flaring. Curled torn
paper edges frame it like a portal, scraps of newsprint flying in the air and lying on the wet asphalt,
crimson brush strokes on the torn paper around the hole, deep black void behind the car. Low angle.
[CAR LOCK] [STYLE LOCK]
```
**K4** — бык и созвездие
```
Vertical 9:16 image. A powerful black bull drawn in thick ink and charcoal on newsprint charges out of a ripped
hole in the poster wall toward the camera, head low, horns forward, dust and paper shreds flying. Behind it,
on dark paper, a constellation of white stars connected by thin chalk lines forms the shape of a bull's head.
One wide crimson brush stroke behind the bull. Strong perspective, dynamic diagonal.
[STYLE LOCK]
```
**K5** — арена 1879
```
Vertical 9:16 image. A 19th-century bullring as an old copper engraving printed in sepia on torn newspaper: a
matador in a traditional costume lowering his sword and stepping back before a proud standing bull, a full
crowd on curved stands behind, afternoon sun and long shadows. The engraving is torn at the edges and taped
onto the poster wall, one crimson brush stroke across the sand. No faces visible in detail.
[STYLE LOCK]
```
**K6** — трактора и отмена заказа
```
Vertical 9:16 image. A dusty yard at sunset with long rows of identical 1970s red farm tractors waiting,
covered with dust and tarps, high mountains in the background. Shown as a faded photo printed on torn
newspaper, edges ripped, a huge crimson paint X slashed across the whole image, crumpled paper on the ground.
Melancholic mood, strong perspective along the rows.
[STYLE LOCK]
```
**K7** — сегодня
```
Vertical 9:16 image. Top-down drone view of a dark hangar: dozens of identical black hypercars parked in a
perfect grid, each lit by its own overhead spotlight cone, glossy reflections on the black floor. The image
is printed on a torn poster, the top edge ripped with curled paper, crimson brush strokes at the sides.
[CAR LOCK] [STYLE LOCK]
```
**K8** — вопрос
```
Vertical 9:16 image. A poster ripped vertically down the middle into two halves with deep curled edges. Left
half: the red 1960s coupe, front 3/4, on a warm-lit cream paper background. Right half: the black hero car,
front 3/4, headlights on, on a black wet-asphalt background. The two cars face each other across the ragged
tear. Two blank torn paper tags taped on the left and right sides. Empty space in the top third.
[CAR LOCK] [OLD CAR] [STYLE LOCK]
```

---

## Кадровые мэпы (слои) — для K1, K3_END, K4, K6, K7, K8
Прикрепить готовый кадр и написать по одному:
- **BG** → `K3_END_BG.png`
  `Vertical 9:16 image. The same scene as the attached image but without the car/bull/objects in the center and without foreground scraps — only the background and torn paper, slightly zoomed out. [STYLE LOCK]`
- **OBJ** → `K3_END_OBJ.png`
  `Vertical 9:16 image. Only the main subject of the attached image (the car / the bull / the discs), same angle and lighting, on a flat pure green background #00FF00, no shadow, sharp edges. [CAR LOCK]`
- **FG** → `K3_END_FG.png`
  `Vertical 9:16 image. Only the foreground torn paper scraps and curled paper edges of the attached image on a flat pure green background #00FF00, sharp. [STYLE LOCK]`

## Ассеты → `A_assets.png`
```
16:9 landscape asset sheet on flat pure green #00FF00, items well separated, no shadows, no text:
the worn clutch disc, the clean clutch disc, six torn cream paper strips of different shapes, four crimson
dry-brush strokes, three curled torn paper corners, two staples, three strips of brown masking tape, a black
ink bull in side view, the hero car in pure side profile.
[CAR LOCK] [STYLE LOCK]
```

## Обложка → `cover.png`
```
Vertical 9:16 image. The hero car bursting through a ragged hole in a wall of torn posters, front view, low
angle, headlights flaring, paper shreds flying, crimson brush strokes around the hole. Empty dark torn-paper
area in the upper third for a title, a blank cream paper tag on the left at mid-height. Keep the car between
40% and 85% of the height.
[CAR LOCK] [STYLE LOCK]
```

---

## Что принести мне
- **Минимум:** `01_car_sheet`, `02_world_sheet`, K1, K2, K3_START, K3_END, K4, K5, K6, K7, K8, `cover`.
- **Желательно:** мэпы K3_END и K8, `A_assets`, K2b, `03_storyboard`.
- **Видео:** клип Flow.
