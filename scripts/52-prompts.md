# 52 — «Svetni kim o'chirdi?»: промты для Gemini и Flow

## Порядок работы
1. **Gemini (Nano Banana Pro).**
   - Сначала лист персонажей **00** и квартира **00b**.
   - Потом стартовые кадры **01–06**. К каждому прикладывать `52_00_oila.png` и `52_00b_uy.png`.
   - Формат 9:16. Если Gemini выдаёт квадрат, попросить «make it vertical 9:16».
2. **Flow → Frames to video.**
   - Стартовый кадр `52_0N.png` + промт клипа N. Формат 9:16, 8 с.
   - Если персонаж «поплыл», добавить в Ingredients `52_00_oila.png`.
3. **Сохранение.** Клипы — `52_clip1.mp4` … `52_clip6.mp4` в Google Drive, папка «mamurovlab svet». Голос, текст, музыку, SFX и обрезку делаю я.

Во всех клипах персонажи молчат: всю речь дам закадровым голосом.

---

## Gemini — картинки

**00 → `52_00_oila.png`** (лист персонажей)
```
Character reference sheet of one Uzbek family of five, original stylized 3D illustration, smooth clay-like render, soft global illumination, rich warm colors. Full body, front and three-quarter views, standing in a row on a clean light grey background:
1) Grandmother, 72, small and round, kind wrinkled face, warm brown eyes, white cotton headscarf tied at the nape, long dark-green ikat-patterned dress, burgundy velvet vest, soft slippers.
2) Father, 45, stocky, short black hair with grey temples, neat black mustache, light-blue shirt with rolled-up sleeves, dark trousers.
3) Mother, 42, slim, dark hair in a low bun, burgundy home dress with a small floral pattern, small gold earrings.
4) Son, 16, lanky, messy black hair, grey hoodie, large black over-ear headphones around his neck.
5) Daughter, 9, two braids with white bows, yellow sweater, holding a pink tablet.
Consistent faces and proportions. No text, no letters, no logos, no watermarks.
```

**00b → `52_00b_uy.png`** (квартира, без людей)
```
Vertical 9:16 frame, original stylized 3D illustration, smooth clay-like render, soft global illumination. Cozy modern Tashkent apartment living room in the evening, no people: a low wooden table with a white tablecloth, a big plate of plov, round non bread, a white teapot and piyola cups with the blue cotton-boll pattern; a beige sofa, a TV on the wall, a patterned carpet, a large window with evening city lights. On the left, an open doorway to a hallway with a grey metal electrical panel box on the wall. Warm lamp light. No text, no letters, no logos, no watermarks.
```

**01 → `52_01.png`** (хук: все в телефонах)
```
Vertical 9:16 frame, original stylized 3D illustration, smooth clay-like render, shallow depth of field. Use the family from the attached character sheet and the room from the attached room image. Evening. In the foreground on the right, the grandmother sits alone at the set table with plov and tea, holding the teapot, looking at her family with quiet sadness. In the background, each family member is lost in a glowing screen, cold blue light on their faces: the father slumped on the sofa scrolling his phone, the mother leaning on the kitchen counter scrolling, the son in headphones gaming on his phone, the daughter on the carpet with her pink tablet. Contrast: warm lamp light on the grandmother, cold blue light on everyone else. Keep the top fifth calm for a title. No text, no letters, no logos, no watermarks.
```

**02 → `52_02.png`** (бабушка у щитка)
```
Vertical 9:16 frame, original stylized 3D illustration, smooth clay-like render, cinematic lighting. The grandmother from the attached character sheet stands on tiptoe in a dim hallway in front of an open grey electrical panel box, her hand on the main switch, glancing back over her shoulder with a mischievous little smile. Behind her, through the doorway, the blue glow of phones in the living room. Low camera angle from behind her shoulder. No text, no letters, no logos, no watermarks.
```

**03 → `52_03.png`** (темнота, телефоны без сети)
```
Vertical 9:16 frame, original stylized 3D illustration, smooth clay-like render, very dark scene. The living room from the attached room image in a power cut, only faint city light from the window. The father, mother, son and daughter from the attached character sheet, their faces lit from below by their phone screens: the son shakes his phone in frustration, the father holds his phone up high searching for a signal, the daughter stares at her dark tablet, the mother frowns. In the foreground, the grandmother's hands strike a match, a tiny warm flame. No text, no letters, no logos, no watermarks.
```

**04 → `52_04.png`** (ужин при свече)
```
Vertical 9:16 frame, original stylized 3D illustration, smooth clay-like render, warm golden candlelight, shallow depth of field. The whole family from the attached character sheet sits together around the low table with plov and tea, lit only by two candles. The father tells a funny story with big hand gestures, the mother laughs and pours tea, the son laughs with his headphones around his neck, the daughter sits on the grandmother's lap, the grandmother smiles. Phones lie face down at the edge of the table. Cozy, warm, intimate. No text, no letters, no logos, no watermarks.
```

**05 → `52_05.png`** (раскрытие: бабушка подмигивает)
```
Vertical 9:16 frame, original stylized 3D illustration, smooth clay-like render, bright lights just switched back on. Medium close-up of the grandmother from the attached character sheet standing next to the open grey electrical panel in the hallway, one hand still on the main switch, looking straight at the camera and winking with a warm, sly smile. Soft background blur of the living room with the family at the table. No text, no letters, no logos, no watermarks.
```

**06 → `52_06.png`** (финал: корзина с телефонами)
```
Vertical 9:16 frame, original stylized 3D illustration, smooth clay-like render, warm evening light. The next evening in the same living room: the whole family from the attached character sheet eats plov together at the low table, talking and laughing. In the sharp foreground on a wooden shelf, a woven wicker basket holding four dark smartphones, screens off. Shallow depth of field: basket sharp, family softly blurred. No text, no letters, no logos, no watermarks.
```

**07 → `52_cover.png`** (обложка)
```
Vertical 9:16 frame, original stylized 3D illustration, smooth clay-like render, dramatic candlelight. Close-up of the grandmother from the attached character sheet in a dark hallway, lit by a single candle she holds, her other hand on the main switch of an open electrical panel, a finger near her lips in a playful "shh" gesture, sly smile. Behind her, soft blurred silhouettes of the family at a candlelit table. Leave the lower third darker and calm for a title. No text, no letters, no logos, no watermarks.
```

---

## Flow — клипы (Frames to video, 9:16, 8 с)

**Клип 1** (старт `52_01.png`)
```
Slow dolly-in toward the grandmother at the table. She pours tea into a piyola cup and holds it out toward her family, but nobody looks up: the father keeps scrolling on the sofa, the son taps his phone game, the daughter swipes her tablet, the mother scrolls at the counter. The grandmother slowly lowers the cup and sighs, her shoulders drop. Cold blue screen glow flickers on their faces, warm lamp light on her. No dialogue, no speech, no lip movement. Ambient room tone, faint notification pings. Stylized 3D, smooth clay-like render.
```

**Клип 2** (старт `52_02.png`)
```
The grandmother quietly opens the electrical panel, glances back toward the living room, gives a tiny determined nod, and pulls the main switch down with both hands. Click. The hallway light and the blue glow in the living room behind her go out at once; the frame falls into darkness, only her silhouette against the faint window light. Camera: low angle over her shoulder, slight push-in. No dialogue, no speech. Sound: switch click, electrical hum dying, silence. Stylized 3D, smooth clay-like render.
```

**Клип 3** (старт `52_03.png`)
```
Dark living room. The son shakes his phone, the father waves his phone up high looking for a signal, the daughter taps her black tablet, the mother frowns. One by one they give up, lower their phones and look at each other awkwardly in the dark. In the foreground the grandmother strikes a match and lights a candle on the table; the warm flame slowly reveals the faces turning toward the light. Slow pull-back. No dialogue, no speech. Sound: groans, match strike, candle flame. Stylized 3D, smooth clay-like render.
```

**Клип 4** (старт `52_04.png`)
```
Warm candlelit family dinner. The father tells an animated story with big gestures, everyone bursts out laughing, the son wipes a tear of laughter, the mother pours tea for the grandmother, the daughter hugs the grandmother. Candle flames flicker, steam rises from the tea. Slow circular camera orbit around the table. No dialogue, no lip-synced speech, only laughter. Sound: laughter, crackling candles. Stylized 3D, smooth clay-like render.
```

**Клип 5** (старт `52_04.png` или конец клипа 4 → Extend)
```
Suddenly the lights snap back on, everyone blinks and squints, hands reach toward their phones and then stop. The father turns his head toward the hallway; quick whip-pan following his look to the hallway, where the grandmother stands next to the open electrical panel with her hand on the switch. She looks straight into the camera and winks with a sly, warm smile. No dialogue, no speech. Sound: electrical hum of lights turning on, a soft chime on the wink. Stylized 3D, smooth clay-like render.
```
Если поворот камеры не получается, сделать клип 5 из старта `52_05.png` с промтом: «The lights flicker on. The grandmother, hand on the switch, turns to the camera, smiles and winks slowly. Slight push-in.»

**Клип 6** (старт `52_06.png`)
```
The next evening, the whole family eats plov together and laughs at the table. The camera starts on the family, then slowly pulls back and racks focus to the wicker basket on the shelf in the foreground holding four dark smartphones. The grandmother glances at the basket and smiles. Final frame: the basket sharp, the happy family softly blurred behind it. No dialogue, no speech. Sound: warm chatter and laughter. Stylized 3D, smooth clay-like render.
```
