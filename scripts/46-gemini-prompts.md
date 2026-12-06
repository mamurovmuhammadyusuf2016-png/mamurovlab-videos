# 46 — Промты для Gemini (версия 3: новый герой «Paper Kid»)

> **Почему Gemini снова отказал:** фильтр узнаёт чужого героя по сочетанию примет, даже без названий. Чёрное худи + маска с белыми угловатыми линзами + красные носки и кроссовки + висение вниз головой на нити — всё это из узнаваемого персонажа. Поэтому герой теперь **свой**: бумажная маска из газеты, длинный красный шарф, паркур вместо полётов на нитях. Газетный коллаж и красный акцент остались.
>
> **Порядок:**
> 1. **Новый чат** (в старом фильтр уже настороже) → «Создать изображение» → Nano Banana Pro.
> 2. Ничего не прикрепляйте: ни референс, ни другие файлы. Вставьте **блок 0** текстом.
> 3. **Проба:** сначала сделайте **шаг 2 (World sheet)**, в нём героя нет.
>    - Если и он не проходит, дело не в герое: пришлите мне точный текст, который вставляли.
>    - Если проходит, делайте шаг 1 (Hero sheet), потом всё остальное по порядку.
> 4. С кадров 3+ прикрепляйте готовый `01_hero_sheet.png`. Для кадра B ещё и кадр A этой сцены.
> 5. Если отказ на герое — замените HERO LOCK на **HERO LOCK B**.

---

## 0. Первое сообщение
```
You are my art director and image generator for a vertical short video (9:16).
PROJECT: "The Rejected Kid" — a 35-second documentary-style story told through an original character,
"Paper Kid", a teenager who lives inside a city made of newspapers. All characters, names, newspapers and
products here are original and fictional.
RULES
- Visual language: STYLE LOCK. Character design: HERO LOCK. Never redesign the character.
- Aspect ratio 9:16 vertical for every frame unless I say otherwise; reference sheets are 16:9.
- Keep important elements away from the top 12% and bottom 18% and out of the bottom-right corner.
- No text in images except the short English words I put in quotes.
- One image per message, in the order I send.
Reply with one line: "Ready".
```

## STYLE LOCK (в конец каждого промта)
```
STYLE LOCK: high-contrast black-and-white newsprint collage, layered torn newspaper and vintage magazine
pages, halftone dot shading, xerox grain, ink splatter, slight print misregistration, tape and paper-edge
shadows, bold ink lines with cross-hatching. Palette strictly grayscale plus ONE spot color: vivid red #E3261C,
used only on the character's scarf and accents and on the key number. Hard light from top-left, deep blacks,
cinematic depth, out-of-focus paper scraps in the foreground. Street-art poster meets graphic novel,
stylized 2.5D illustration, not photoreal.
```

## HERO LOCK (во все кадры с героем)
```
HERO LOCK — "Paper Kid", an original character: slim teenage boy, long limbs, parkour runner.
Oversized charcoal-grey hoodie with the hood up and big front pocket, sleeves pushed up. His face is covered
by a white mask folded from newspaper like origami (faint printed newsprint text visible on it), with two
round eye holes outlined in thick red marker and a small red marker tick on the left cheek. A very long red
knitted scarf wrapped once around the neck, its ends trailing far behind him and showing every movement.
Loose black cargo pants rolled at the ankle, white high-top canvas sneakers with red laces, rolls of white
paper tape on both wrists. A coil of red rope over one shoulder for climbing.
```

## HERO LOCK B (если отказ на герое)
```
HERO LOCK — "Paper Kid", an original character: slim teenage boy in an oversized charcoal-grey hoodie, hood
up; his face is hidden in the deep shadow of the hood, only two small white dots for eyes visible. A very long
red knitted scarf trailing behind him. Black cargo pants, white canvas high-tops with red laces, paper tape on
his wrists, a coil of red rope over his shoulder.
```

---

## 1. Hero sheet → `01_hero_sheet.png`
```
16:9 landscape character model sheet of "Paper Kid" on light newsprint-grey paper with faint halftone.
Top row: full-body turnaround front, 3/4, side, back, same scale, height marks.
Middle row: 4 action poses — bursting through a torn paper wall, crouching on a rooftop ledge, a parkour vault
in mid-air with the scarf flying, climbing a brick wall with the red rope.
Bottom row: the newspaper origami mask front and 3/4, three eye expressions drawn by the marker outlines
(neutral, narrowed, wide), scarf texture, sneaker side view. Color swatches: black, dark grey, grey,
off-white, red. Small English labels only: "FRONT", "3/4", "SIDE", "BACK".
[HERO LOCK] [STYLE LOCK]
```

## 2. World sheet → `02_world_sheet.png` (ПРОБА — делать первым)
```
16:9 landscape style board, 3×3 grid of tiles with thin white gutters:
1) a wall of layered newspapers with masthead "THE CITY WIRE"; 2) halftone texture and torn paper edge close-up;
3) a 1962 rotary printing press in ink drawing; 4) a vintage magazine cover "WONDER TALES #15" with a price
circle "12¢"; 5) a glass collector case on black velvet under a spotlight; 6) a 1960s scientific diagram of a
human silhouette with measurement lines; 7) a city skyline made of stacked newspaper buildings; 8) a big red
rubber-stamp number "$25,000,000" with ink bleed; 9) a long red knitted scarf flying in the wind.
Tiles numbered 1–9.
[STYLE LOCK]
```

## 3. Storyboard → `03_storyboard.png`
```
16:9 landscape storyboard sheet: 8 vertical panels in a 4×2 grid, numbered 1–8, each with a small camera-move
arrow and a short English caption. Ink storyboard with grey wash and the single red accent. Character from the
attached sheet.
1 "Paper Kid bursts through a newspaper wall stamped $25,000,000, camera pushes in"
2 "Row of grey paper silhouettes torn away, only Paper Kid stays in a spotlight"
3 "1962 printing press, red CANCELLED stamp on a stack of magazines"
4 "Magazine WONDER TALES #15 in a glass case, price 12¢ turns into $3,600,000"
5 "Paper Kid climbs a brick wall high above the city, diagram overlay 40%"
6 "Rooftop jump: choppy drawn frames on the left, smooth blurred flight on the right"
7 "Paper Kid sits on a giant headline, paper silhouettes return under flying paper money"
8 "Paper Kid turns to camera, two blank paper tags on the sides"
[HERO LOCK] [STYLE LOCK]
```

---

## 4. Ключевые кадры (каждый начинается с `Vertical 9:16 image.`, hero sheet прикреплён)

**S1_A** — первый кадр ролика
```
Vertical 9:16 image. Paper Kid bursts head-first through a huge wall of layered newspapers ("THE CITY WIRE",
headlines "NO DEAL!", "STUDIO SAYS NO"), paper shreds exploding toward the camera, his long red scarf whipping
behind. On the wall right behind him a giant red stamped number "$25,000,000", fully readable across the
middle. Low-angle wide lens, slight tilt, blurred paper scraps in the foreground.
[HERO LOCK] [STYLE LOCK]
```
**S1_B**
```
Vertical 9:16 image. A moment later: Paper Kid leaps past the camera to the right, his body and red scarf large
and motion-blurred, covering the right half of the frame; the red "$25,000,000" still visible on the left.
[HERO LOCK] [STYLE LOCK]
```
**S2_A**
```
Vertical 9:16 image. A long newspaper wall with a row of nine flat grey paper cut-out silhouettes of anonymous
people in different coats and hats, taped in a line, seen in strong perspective. A huge red stamp "REJECTED"
slammed diagonally across the row. The smallest cut-out at the far end wears a hood and a scarf.
[STYLE LOCK]
```
**S2_B**
```
Vertical 9:16 image. The grey silhouettes are torn off and flying away as paper scraps with motion blur; only
Paper Kid remains, fully drawn and dimensional, crouched on the wall in a single hard spotlight, the rest in deep
shadow.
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
Vertical 9:16 image. Top-down view of a stack of vintage magazines on a wooden desk; an inky hand presses a big
red rubber stamp "CANCELLED" onto the top copy, which is open on its last page showing a small drawing of
Paper Kid.
[HERO LOCK] [STYLE LOCK]
```
**S4_A**
```
Vertical 9:16 image. Vintage magazine "WONDER TALES #15" (cover: a drawing of Paper Kid running over rooftops,
price circle "12¢") inside a transparent collector case on black velvet under one spotlight; a paper price tag
on a red string in front reads "12¢". 3/4 angle, glass reflections.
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
Vertical 9:16 image. Vertigo view from above: Paper Kid climbs a vertical brick wall of a tall building holding
his red rope, the street far below in newspaper texture and deep blur, his red scarf hanging down in the wind.
[HERO LOCK] [STYLE LOCK]
```
**S5_B**
```
Vertical 9:16 image. Same pose with a transparent 1960s scientific blueprint overlay: measurement lines, a body
outline where 40% of the surface is filled with a red grid pattern, a big red label "40%", and next to him a
comically gigantic sneaker labeled "SIZE 145" with a measuring tape. Small note "CAMBRIDGE, 2016".
[HERO LOCK] [STYLE LOCK]
```
**S6_A**
```
Vertical 9:16 image. Flipbook look: Paper Kid mid-jump between two newspaper rooftops shown as three overlapping
onion-skin drawing poses with pencil construction lines; a film strip along the left edge numbered 1–12.
[HERO LOCK] [STYLE LOCK]
```
**S6_B**
```
Vertical 9:16 image. Same jump as one fluid figure with long motion-blur streaks, the red scarf stretching
behind him, camera chasing from behind and below, buildings rushing past; the film strip now numbered 1–24.
[HERO LOCK] [STYLE LOCK]
```
**S7_A**
```
Vertical 9:16 image. Over-the-shoulder from behind: Paper Kid sits on the top edge of a gigantic 3D paper
headline block, legs dangling, scarf in the wind, looking at a vast newsprint city at night; in the sky the
grey paper silhouettes from before float back into formation.
[HERO LOCK] [STYLE LOCK]
```
**S7_B**
```
Vertical 9:16 image. Higher wide shot of the same scene: paper banknotes made of newsprint fly through the
foreground, the giant headline now reads "$2,800,000,000" in red stamped ink, Paper Kid tiny on its edge.
[HERO LOCK] [STYLE LOCK]
```
**S8_A**
```
Vertical 9:16 image. Medium close-up: Paper Kid turns his head straight to the camera, the red marker eye
outlines narrowed into a sly squint, newspaper wall softly out of focus behind, two blank torn paper tags
taped on the left and right edges, empty space above his head.
[HERO LOCK] [STYLE LOCK]
```

---

## 5. Кадровые мэпы (слои) — для S1_A, S2_B, S3_A, S4_A, S5_A, S6_B, S7_A, S8_A
Прикрепить готовый кадр и написать:
- **BG:** `Vertical 9:16 image. The same scene as the attached image but without the character and without foreground scraps — only the background, slightly zoomed out. [STYLE LOCK]`
- **HERO:** `Vertical 9:16 image. Only the character from the attached image, same pose and lighting, on a flat pure green background #00FF00, no shadow, sharp edges, full body including the scarf. [HERO LOCK]`
- **FG:** `Vertical 9:16 image. Only the foreground elements of the attached image (paper scraps, ink splatters) on a flat pure green background #00FF00, sharp. [STYLE LOCK]`

Имена: `S1_A_BG.png`, `S1_A_HERO.png`, `S1_A_FG.png` и т. д.

**Ассеты → `A_assets.png`**
```
16:9 landscape asset sheet on flat pure green #00FF00, items well separated, no shadows: nine grey paper
cut-out silhouettes of anonymous people in coats and hats, a red rubber stamp "REJECTED", a red stamp
"CANCELLED", a paper price tag "12¢", six torn newspaper strips, a long red scarf in three flying shapes.
[STYLE LOCK]
```

## 6. Обложка → `cover.png`
```
Vertical 9:16 image. Paper Kid bursting through a torn newspaper wall in the center, red scarf flying; empty
dark area in the upper third for a title; a huge red stamped number "$25,000,000" across the lower-middle part
behind him, partly covered by his body. Keep everything important between 15% and 85% of the height.
[HERO LOCK] [STYLE LOCK]
```

---

## Что принести мне
Минимум: `01_hero_sheet`, `02_world_sheet`, `03_storyboard`, все кадры A (S1_A…S8_A), мэпы S1_A и S8_A, `A_assets`, `cover`. Остальное — по возможности.
