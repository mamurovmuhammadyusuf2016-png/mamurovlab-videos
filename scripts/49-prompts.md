> Обновление: Flow — только 2 клипа (v0 миллионер, v1 диван), оба через Frames to video. Остальное — картинки Gemini, анимирую сам (параллакс, свет, камера). Полный актуальный список с описанием сцен — в чате 08.12; ниже — исходная версия.

# 49 — промты: Gemini (картинки) и Flow (клипы)

## Как работать
1. **Gemini (Nano Banana Pro):** сначала листы героя (1–3). Потом всё остальное, каждый раз прикладывая нужный лист героя.
2. Для каждого клипа Flow сначала делаем **стартовый кадр** в Gemini.
3. Во **Flow → Frames to video:** загрузить этот кадр, вставить короткий промт движения, 8 с, 9:16.
4. Во Flow только простые действия: сидит, смотрит, чуть поворачивает голову, моргает, медленно печатает, камера медленно наезжает. Перенос во времени, уведомления, счётчики, деньги и конфетти делаю я на движке.
5. Если Flow испортил клип (лишние пальцы, лицо поплыло) — перегенерировать или взять клип короче. Мне хватает 3–5 хороших секунд из каждого.

Стиль и правила кадра (уже вставлены в каждый промт ниже):
- стиль: stylized 3D animated film, soft global illumination, rich warm colors;
- кадр: vertical 9:16, верх кадра спокойный под заголовок;
- без текста, букв, логотипов и водяных знаков.

---

## A. Листы героев (Gemini)

**1. Jasur 2026 (30 лет) → `49_jasur2026.png`**
```
Character reference sheet, stylized 3D animated film style, soft global illumination, rich warm colors. Jasur, a 30-year-old Uzbek man, short black hair, light stubble, dark brown eyes, oval face, medium build, slightly tired look, wearing a plain black hoodie and grey sweatpants. Show him three times on a clean light grey background: front view, three-quarter view, side view, full body, neutral standing pose. Consistent face and proportions. No text, no letters, no logos, no watermarks.
```

**2. Jasur 2015 (19 лет) → `49_jasur2015.png`** (приложить `49_jasur2026.png`)
```
Character reference sheet, same character as in the attached reference but 11 years younger: Jasur at 19, an Uzbek student, same face shape, same eyes and hairstyle, clean-shaven, slimmer, wearing a simple grey hoodie, dark jeans and old white sneakers. Stylized 3D animated film style, soft global illumination. Front view, three-quarter view, side view, full body, clean light grey background. No text, no letters, no logos, no watermarks.
```

**3. Jasur 2027, успешный → `49_jasur2027.png`** (приложить `49_jasur2026.png`)
```
Character reference sheet, same character as in the attached reference, now confident and successful: well-groomed short black hair, neat stubble, navy blazer over a white t-shirt, dark trousers, clean white sneakers, calm proud smile. Stylized 3D animated film style, soft global illumination. Front view, three-quarter view, side view, full body, clean light grey background. No text, no letters, no logos, no watermarks.
```

**4. Миллионер из ленты (другой человек) → `49_millioner.png`**
```
Character reference sheet, stylized 3D animated film style, soft global illumination. A confident Central Asian businessman around 40, short neat dark hair with a little grey at the temples, trimmed beard, dark tailored suit without a tie, white shirt, expensive watch, friendly confident expression. Front view, three-quarter view, side view, full body, clean light grey background. No text, no letters, no logos, no watermarks.
```

**5. Второй парень на диване (финал) → `49_paren.png`**
```
Character reference sheet, stylized 3D animated film style, soft global illumination. A 22-year-old Uzbek young man, curly black hair, round face, wearing an oversized dark green t-shirt and black shorts, relaxed lazy expression. Front view, three-quarter view, side view, full body, clean light grey background. No text, no letters, no logos, no watermarks.
```

---

## B. Стартовые кадры (Gemini) + движение (Flow)

### Сцена 0. Телефон с роликом миллионера
**Кадр (Gemini) → `49_s0_phone.png`**
```
Close-up of a hand holding a modern smartphone in a dark room at night, the phone screen is a flat solid bright green (#00FF00) chroma key color filling the whole screen, soft blue light on the fingers, cozy blurred living room background with a warm lamp far behind. Stylized 3D animated film style, soft global illumination. Vertical 9:16. No text, no letters, no logos, no watermarks.
```
Flow не нужен: ролик миллионера вставлю в зелёный экран сам.

**Ролик миллионера (Flow → Ingredients с `49_millioner.png`) → `49_v0_millioner.mp4`**
```
The man sits at a desk in a modern glass office at golden hour, city towers behind him through the window. He looks into the camera and talks calmly, small natural hand gestures. Static camera. Stylized 3D animated film style, warm cinematic light. No text, no subtitles.
```

### Сцена 1. Диван, 2026, ночь
**Кадр (Gemini, приложить `49_jasur2026.png`) → `49_s1.png`**
```
Same character as in the attached reference lying on a grey couch at night in a modern small apartment living room, holding a smartphone above his face, his face lit by cold blue phone light, the rest of the room dark with a warm floor lamp in the corner, city lights through the window. Medium shot from the side, slightly above. Stylized 3D animated film style, soft global illumination, cinematic. Vertical 9:16, keep the top 25% calm and dark. No text, no letters, no logos, no watermarks.
```
**Flow → `49_v1.mp4`**
```
He keeps lying still and looks at the phone, his thumb moves slightly on the screen, he slowly sighs and lowers the phone a little. Camera slowly pushes in. Keep everything else still.
```

### Сцена 3. Проснулся в 2015
**Кадр (Gemini, приложить `49_jasur2015.png`) → `49_s3.png`**
```
Same character as in the attached reference sitting on a simple bed in the morning in a typical Uzbek family room from 2015: a red patterned carpet hanging on the wall, an old bulky laptop on a small desk, a push-button mobile phone on the pillow, a wall calendar, lace curtains with soft morning sunlight. He looks around confused. Stylized 3D animated film style, soft global illumination, warm morning light. Vertical 9:16, keep the top 25% calm. No text, no letters, no logos, no watermarks.
```
**Flow → `49_v3.mp4`**
```
He sits on the bed and slowly turns his head from left to right looking around the room, then looks down at his hands in surprise. Camera static with a very slow push-in.
```

### Сцена 4. Учит код ночью
**Кадр (Gemini, приложить `49_jasur2015.png`) → `49_s4.png`**
```
Same character as in the attached reference sitting at a small desk at night in the same 2015 room, an old laptop in front of him, the screen glows soft blue (no readable text), an open notebook and a cup of tea beside it, a small desk lamp, dark room. Shot from the side, medium shot. Stylized 3D animated film style, soft global illumination, cozy night light. Vertical 9:16, keep the top 25% calm. No text, no letters, no logos, no watermarks.
```
**Flow → `49_v4.mp4`**
```
He sits at the desk and slowly types on the laptop, sometimes looking at the notebook. Calm and focused. Camera slowly moves sideways. Keep the room still.
```

**Мама в дверях (Gemini, только картинка, я анимирую сам) → `49_s4b_mama.png`**
```
A warm caring Uzbek mother in her 50s wearing a colorful headscarf and a home dress, standing in a half-open doorway with light from the corridor behind her, looking into a dark room with a slightly suspicious smile, one hand on the door. Stylized 3D animated film style, soft global illumination. Vertical 9:16. No text, no letters, no logos, no watermarks.
```

### Сцена 5. Первые +50 $ (только картинка, уведомление и монеты добавлю сам)
**→ `49_s5.png`** (приложить `49_jasur2015.png`)
```
Same character as in the attached reference at night at the same desk, leaning back with both arms raised in joy, big happy smile, laptop screen glowing. Stylized 3D animated film style, soft global illumination. Vertical 9:16, keep the top 25% calm. No text, no letters, no logos, no watermarks.
```

### Сцена 6. Первая работа, 2017
**Кадр (Gemini, приложить `49_jasur2015.png`) → `49_s6.png`**
```
Same character as in the attached reference, now a bit older (21), wearing a simple light blue shirt with an ID badge on a lanyard, sitting at a desk in a small modest office with three other young colleagues at their computers, plants and a whiteboard behind them, daylight. He smiles shyly at the camera. Stylized 3D animated film style, soft global illumination. Vertical 9:16, keep the top 25% calm. No text, no letters, no logos, no watermarks.
```
**Flow → `49_v6.mp4`**
```
He sits at his desk and looks at the monitor, then turns his head to the camera with a small proud smile. Colleagues in the background type calmly. Static camera.
```

### Сцена 7. Удалёнка, 2020
**Кадр (Gemini, приложить `49_jasur2026.png`) → `49_s7.png`**
```
Same character as in the attached reference, age 24, at a home desk wearing headphones with a microphone, a modern laptop shows a video call grid of blurred faces (no readable text), a second monitor, evening light from the window, a plant on the desk. Stylized 3D animated film style, soft global illumination. Vertical 9:16, keep the top 25% calm. No text, no letters, no logos, no watermarks.
```
**Flow → `49_v7.mp4`**
```
He sits in front of the laptop during a video call, nods slowly and smiles, small hand gesture while talking. Static camera with a slow push-in.
```

### Сцена 8. Своя компания: 3 человека, одна комната
**Кадр (Gemini, приложить `49_jasur2026.png`) → `49_s8.png`**
```
Same character as in the attached reference, age 26, sitting at a long wooden table in a small rented room with two young teammates (a young woman with glasses and a young man with curly hair), three laptops, whiteboard with drawn boxes and arrows (no readable text), sticky notes on the wall, pizza box, warm lamp light at night. Stylized 3D animated film style, soft global illumination. Vertical 9:16, keep the top 25% calm. No text, no letters, no logos, no watermarks.
```
**Flow → `49_v8.mp4`**
```
The three people sit at the table and work on laptops, the main character looks up and smiles at his teammates, they nod. Camera slowly pushes in. Simple calm movement.
```

### Сцена 9. Большой офис, команда 40 (только картинка, параллакс и счётчики мои)
**→ `49_s9.png`** (приложить `49_jasur2027.png`)
```
Same character as in the attached reference standing in the middle of a big bright modern open-space office with about forty young employees at desks, large windows, plants, glass meeting rooms, daylight. Wide shot, he is in the center facing the camera. Stylized 3D animated film style, soft global illumination. Vertical 9:16, keep the top 25% calm. No text, no letters, no logos, no watermarks.
```

### Сцена 10. 2027, ночь, 1 000 000 $
**Кадр (Gemini, приложить `49_jasur2027.png`) → `49_s10.png`**
```
Same character as in the attached reference standing at a floor-to-ceiling window of a high-rise office at night, seen from behind and slightly to the side, looking at a glowing modern city skyline with tall glass towers and lights. Calm proud moment. Stylized 3D animated film style, soft global illumination, deep blue night with warm interior light. Vertical 9:16, keep the top 25% calm. No text, no letters, no logos, no watermarks.
```
**Flow → `49_v10.mp4`**
```
He stands still at the window and looks at the city, then slowly turns his head toward the camera with a calm smile. Camera slowly pulls back. City lights twinkle.
```

### Сцена 11. Другой парень на диване (финал → петля)
**Кадр (Gemini, приложить `49_paren.png` и `49_s1.png` как образец композиции) → `49_s11.png`**
```
Same character as in the first attached reference lying on a grey couch at night, holding a smartphone above his face, face lit by cold blue phone light, same composition and room mood as the second attached image. Stylized 3D animated film style, soft global illumination, cinematic. Vertical 9:16, keep the top 25% calm and dark. No text, no letters, no logos, no watermarks.
```
**Flow → `49_v11.mp4`**
```
He lies still and stares at the phone, blinks slowly, his thumb stops moving. Camera slowly pushes in toward his face.
```

---

## C. Обложка (Gemini) → `49_cover.png`
```
Split vertical composition: top half a young Uzbek man (attached reference, Jasur 2015) at an old laptop in a 2015 room at night, bottom half the same man (attached reference, Jasur 2027) in a navy blazer in front of a glowing modern city skyline at night, a soft glowing diagonal line separating the two halves. Stylized 3D animated film style, soft global illumination, rich colors. Vertical 9:16, keep the top 20% calm for a headline. No text, no letters, no logos, no watermarks.
```
Заголовок на обложке («2015 → 1 000 000 $») сделаю сам.

---

## Итого
- **Картинки (Gemini), 18 шт.:** 5 листов героев, s0, s1, s3, s4, s4b, s5, s6, s7, s8, s9, s10, s11, обложка.
- **Клипы (Flow), 9 шт.:** v0, v1, v3, v4, v6, v7, v8, v10, v11.
- **Делаю сам на движке:** сцену 2 (глюк телефона и календарь 2026 → 2015), монтаж, счётчики, уведомления, текст, музыку, SFX.
