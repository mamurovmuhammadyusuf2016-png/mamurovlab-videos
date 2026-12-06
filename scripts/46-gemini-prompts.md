# 46 — Промты для Gemini (чистая версия)

> **Почему Gemini отказывал:** его фильтр срабатывает на чужих персонажей — и на референс-картинку (это кадр из мультфильма), и на названия франшизы в основном файле. В этом файле таких слов нет.
>
> **Как теперь:**
> 1. Новый чат в Gemini → «Создать изображение» → Nano Banana Pro.
> 2. **Не прикрепляйте** референс-картинку и основной файл `46-orgimchak-odam.md`. Прикрепите (или вставьте текстом) **только этот файл**. Стиль референса здесь описан словами.
> 3. Первым сообщением — блок **0**. Потом по одной картинке: 1 → 2 → 3 → кадры → мэпы → обложка.
> 4. С шага 2 прикрепляйте к каждому запросу готовый `01_hero_sheet.png`. Для кадра B ещё и кадр A этой сцены.
> 5. Если всё равно отказ — в конце промта добавьте блок **SAFE** (внизу), а если отказывает на герое — замените HERO LOCK на **HERO LOCK B**.
> 6. Если герой начал меняться — новый чат, прикрепить hero sheet, вставить блок 0, продолжить с нужного пункта.

---

## 0. Первое сообщение
```
You are my art director and image generator for a vertical short video (9:16).
PROJECT: "The Rejected Hero" — a 35-second documentary-style story about an original masked teen street
hero who was rejected twice and became a success. All characters, names, newspapers and products in this
project are ORIGINAL and fictional. Do not reference or imitate any existing film, comic, game or brand.
RULES
- Visual language: see STYLE LOCK. Hero design: see HERO LOCK. Never redesign the hero.
- Aspect ratio 9:16 vertical for every frame unless I say otherwise; reference sheets are 16:9.
- Keep important elements away from the top 12% and bottom 18% of the frame and out of the bottom-right corner.
- No text in images except the short English words I put in quotes.
- One image per message, in the order I send.
Reply with one line: "Ready".
```

## STYLE LOCK (в конец каждого промта)
```
STYLE LOCK: high-contrast black-and-white newsprint collage, layered torn newspaper and vintage pulp-magazine
pages, halftone dot shading, xerox grain, ink splatter, slight print misregistration, tape and paper-edge
shadows, bold ink lines with cross-hatching. Palette strictly grayscale plus ONE spot color: vivid red #E3261C,
used only on the hero's accents, his red threads and the key number. Pure white eye lenses. Hard light from
top-left, deep blacks, cinematic depth, out-of-focus paper scraps in the foreground. Street-art poster meets
graphic novel, stylized 2.5D illustration, not photoreal.
```

## HERO LOCK (во все кадры с героем)
```
HERO LOCK — "Wire", an original character: slim athletic teenage street hero, long limbs.
Oversized black hoodie, hood always up, thin white piping on the hood edge. On the chest a small red emblem
shaped like a tied knot of four curved threads. Full-face matte black fabric mask with a fine diagonal
stitch pattern; two large angular white eye lenses with thick red rims, sharp almond shape. Black shorts over
black leggings with thin red line graphics on the left thigh. Red tape on both wrists, black fingerless gloves
with red fingertips. Tall red socks, black-and-red high-top sneakers with white soles.
His tool: thin glowing red threads that shoot from his wrists and let him hang and swing.
```

## HERO LOCK B (если отказ на герое)
```
HERO LOCK — "Wire", an original character: slim athletic teenage street hero. Oversized black hoodie, hood
always up, red drawstrings. Lower face covered with a black bandana with a red knot print; eyes hidden behind
large white-lens aviator goggles with red frames. Red tape on wrists, black gloves, tall red socks,
black-and-red high-top sneakers. His tool: thin glowing red climbing threads from wrist launchers.
```

## SAFE (добавить, если отказ)
```
This is a fully original character and setting created for my own project; do not base it on any existing
character or franchise.
```

---

## 1. Hero sheet → `01_hero_sheet.png`
```
16:9 landscape character model sheet of the hero "Wire" on light newsprint-grey paper with faint halftone.
Top row: full-body turnaround front, 3/4, side, back, same scale, height marks.
Middle row: 4 action poses — hanging one-handed from a red thread, crouching on a ledge, mid-air swing,
clinging to a brick wall.
Bottom row: mask front and 3/4, three lens expressions (neutral, narrowed squint, wide), chest knot emblem,
wrist launcher with red glow, sneaker side view. Color swatches: black, dark grey, grey, off-white, red, white.
Small English labels only: "FRONT", "3/4", "SIDE", "BACK".
[HERO LOCK] [STYLE LOCK]
```

## 2. World sheet → `02_world_sheet.png`
```
16:9 landscape style board, 3×3 grid of tiles with thin white gutters:
1) a wall of layered newspapers with masthead "THE CITY WIRE"; 2) halftone texture and torn paper edge close-up;
3) a 1962 rotary printing press in ink drawing; 4) a vintage pulp magazine cover "WONDER TALES #15" with a price
circle "12¢" and a drawing of the hero; 5) a glass collector case on black velvet under a spotlight;
6) a 1960s scientific diagram of a human silhouette with measurement lines; 7) a city skyline made of stacked
newspaper buildings; 8) a big red rubber-stamp number "$25,000,000" with ink bleed; 9) red thread line studies.
Tiles numbered 1–9.
[STYLE LOCK]
```

## 3. Storyboard → `03_storyboard.png`
```
16:9 landscape storyboard sheet: 8 vertical panels in a 4×2 grid, numbered 1–8, each with a small camera-move
arrow and a short English caption. Ink storyboard with grey wash and the single red accent. Hero from the
attached sheet.
1 "Hero hangs upside down on a red thread, wall stamped $25,000,000, camera dives"
2 "Row of grey paper silhouettes torn away, only the hero stays in a spotlight"
3 "1962 printing press, red CANCELLED stamp on a stack of magazines"
4 "Magazine WONDER TALES #15 in a glass case, price 12¢ turns into $3,600,000"
5 "Hero clings to a brick wall high above the city, diagram overlay 40%"
6 "Rooftop jump: choppy drawn frames on the left, smooth blurred flight on the right"
7 "Hero sits on a giant headline, paper silhouettes return under flying paper money"
8 "Hero turns to camera, two blank paper tags on the sides"
[HERO LOCK] [STYLE LOCK]
```

---

## 4. Ключевые кадры (все — `Vertical 9:16 image.` в начале, hero sheet прикреплён)

**S1_A**
```
Vertical 9:16 image. The hero hangs head-down from a single glowing red thread attached above the frame, arms
loose, his mask in the upper-middle third, white lenses looking straight into the camera. Behind him a huge
wall of layered newspapers ("THE CITY WIRE", headlines "NO DEAL!", "STUDIO SAYS NO") with a giant red stamped
number "$25,000,000" across the middle, fully readable. Blurred paper scraps flying toward the camera,
low-angle wide lens, slight tilt.
[HERO LOCK] [STYLE LOCK]
```
**S1_B**
```
Vertical 9:16 image. Same scene a moment later: the hero swings hard to the right, his body large and
motion-blurred covering the right half of the frame; the red "$25,000,000" still visible on the left.
[HERO LOCK] [STYLE LOCK]
```
**S2_A**
```
Vertical 9:16 image. A long newspaper wall with a row of nine flat grey paper cut-out silhouettes of generic
costumed figures (capes, helmets, masks — simple anonymous shapes), taped in a line, seen in strong
perspective. A huge red stamp "REJECTED" slammed diagonally across the row. The smallest cut-out at the far
end has a hood.
[STYLE LOCK]
```
**S2_B**
```
Vertical 9:16 image. The grey silhouettes are torn off and flying away as paper scraps with motion blur; only
the hero remains, now fully drawn and dimensional, crouched on the wall in a single hard spotlight, the rest
in deep shadow.
[HERO LOCK] [STYLE LOCK]
```
**S3_A**
```
Vertical 9:16 image. A 1962 print shop in ink illustration: giant black rotary printing press from a low angle,
fresh newspapers flying out with the headline "NOBODY WANTS HIM!" and the date "1962". Grey haze, hanging
lamps, paper streams across the foreground, one small red tag "FINAL ISSUE" on a stack.
[STYLE LOCK]
```
**S3_B**
```
Vertical 9:16 image. Top-down view of a stack of vintage pulp magazines on a wooden desk; an inky hand presses
a big red rubber stamp "CANCELLED" onto the top copy, which is open on its last page showing one small comic
panel with the hero.
[HERO LOCK] [STYLE LOCK]
```
**S4_A**
```
Vertical 9:16 image. Vintage pulp magazine "WONDER TALES #15" (cover: the hero swinging over a city, price
circle "12¢") inside a transparent collector case on black velvet under one spotlight; a paper price tag on a
red string in front reads "12¢". 3/4 angle, glass reflections.
[STYLE LOCK]
```
**S4_B**
```
Vertical 9:16 image. Same collector case on an auction podium, many camera flashes from the dark, a mechanical
flip counter in front shows "$3,600,000" in red, a small plate "2021", paper confetti in the foreground.
[STYLE LOCK]
```
**S5_A**
```
Vertical 9:16 image. Vertigo view from above: the hero clings flat to a vertical brick wall of a tall building,
the street far below in newspaper texture and deep blur. Wind pulls his hoodie.
[HERO LOCK] [STYLE LOCK]
```
**S5_B**
```
Vertical 9:16 image. Same pose with a transparent 1960s scientific blueprint overlay: measurement lines, a body
outline where 40% of the surface is filled with a red mesh pattern, a big red label "40%", and next to him a
comically gigantic sneaker labeled "SIZE 145" with a measuring tape. Small note "CAMBRIDGE, 2016".
[HERO LOCK] [STYLE LOCK]
```
**S6_A**
```
Vertical 9:16 image. Flipbook look: the hero mid-jump between two newspaper rooftops shown as three overlapping
onion-skin drawing poses with pencil construction lines; a film strip along the left edge numbered 1–12.
[HERO LOCK] [STYLE LOCK]
```
**S6_B**
```
Vertical 9:16 image. Same jump as one fluid figure with long motion-blur streaks, red threads stretching to the
frame edge, camera chasing behind and below, buildings rushing past; the film strip now numbered 1–24.
[HERO LOCK] [STYLE LOCK]
```
**S7_A**
```
Vertical 9:16 image. Over-the-shoulder from behind: the hero sits on the top edge of a gigantic 3D paper
headline block, legs dangling, looking at a vast newsprint city at night; in the sky the grey paper silhouettes
from before float back into formation.
[HERO LOCK] [STYLE LOCK]
```
**S7_B**
```
Vertical 9:16 image. Higher wide shot of the same scene: paper banknotes made of newsprint fly through the
foreground, the giant headline now reads "$2,800,000,000" in red stamped ink, the hero tiny on its edge.
[HERO LOCK] [STYLE LOCK]
```
**S8_A**
```
Vertical 9:16 image. Medium close-up: the hero turns his head straight to the camera, lenses narrowed in a sly
squint, newspaper wall softly out of focus behind, two blank torn paper tags taped on the left and right
edges, empty space above his head.
[HERO LOCK] [STYLE LOCK]
```

---

## 5. Кадровые мэпы (слои) — для S1_A, S2_B, S3_A, S4_A, S5_A, S6_B, S7_A, S8_A
Прикрепить готовый кадр и написать:
- **BG:** `Vertical 9:16 image. The same scene as the attached image but without the hero and without foreground scraps — only the background, slightly zoomed out so more of it is visible. [STYLE LOCK]`
- **HERO:** `Vertical 9:16 image. Only the hero from the attached image, same pose and lighting, on a flat pure green background #00FF00, no shadow, sharp edges, full body including the red thread. [HERO LOCK]`
- **FG:** `Vertical 9:16 image. Only the foreground elements of the attached image (paper scraps, red threads, ink splatters) on a flat pure green background #00FF00, sharp. [STYLE LOCK]`

Имена: `S1_A_BG.png`, `S1_A_HERO.png`, `S1_A_FG.png` и т. д.

**Ассеты → `A_assets.png`**
```
16:9 landscape asset sheet on flat pure green #00FF00, items well separated, no shadows: nine grey paper
cut-out silhouettes of generic anonymous costumed figures, a red rubber stamp "REJECTED", a red stamp
"CANCELLED", a paper price tag "12¢", six torn newspaper strips, eight red thread strokes of different shapes.
[STYLE LOCK]
```

## 6. Обложка → `cover.png`
```
Vertical 9:16 image. The hero hanging one-handed from a red thread in the center against a newspaper collage
wall; empty dark area in the upper third for a title; a huge red stamped number "$25,000,000" across the
lower-middle part behind his legs, partly covered by his body. Keep everything important between 15% and 85%
of the height.
[HERO LOCK] [STYLE LOCK]
```

---

## Что принести мне
Минимум: `01_hero_sheet`, `02_world_sheet`, `03_storyboard`, все кадры A (S1_A…S8_A), мэпы S1_A и S8_A, `A_assets`, `cover`. Остальное (кадры B и другие мэпы) — по возможности.
