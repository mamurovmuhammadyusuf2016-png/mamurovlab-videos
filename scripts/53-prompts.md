# 53 — «5 soniya»: промты для Gemini и Flow

## Порядок работы
1. **Gemini (Nano Banana Pro).**
   - Сначала лист персонажей **00** и комната **00b**.
   - Потом кадры **01–07** и обложку **08**. К каждому прикладывать `53_00_qahramon.png` и `53_00b_xona.png`.
   - Формат 9:16. Если Gemini выдал квадрат — «make it vertical 9:16».
2. **Flow.**
   - Клипы 1, 2, 4, 5, 6 — **Frames to video**: стартовый кадр `53_0N.png` + промт клипа. 9:16, 8 с.
   - Клип 3 — **Frames to video** с первым кадром `53_03.png` и последним `53_04.png`.
   - Если лицо «поплыло» — добавить в Ingredients `53_00_qahramon.png`.
   - Клипы 4 и 6 (пальцы) — сделать 2–3 дубля, я выберу, где руки чистые.
3. **Сохранение.** `53_clip1.mp4` … `53_clip6.mp4` + картинки в Google Drive, папка «mamurovlab dangasa». Голос, цифры, надписи, музыку, SFX и монтаж делаю я.

Персонажи молчат, текста в кадре нет: всю речь и все надписи добавляю сам.

---

## Gemini — картинки

**00 → `53_00_qahramon.png`** (лист персонажей)
```
Character reference sheet of two young Uzbek men, original stylized 3D illustration, smooth clay-like render, soft global illumination, rich warm colors. Full body, front and three-quarter views, standing on a clean light grey background:
1) Jasur, 24, slim, messy black hair, thick eyebrows, light stubble, expressive brown eyes, oversized mustard-yellow hoodie, grey sweatpants, white socks; second pose in the same hoodie with bright orange running sneakers.
2) Bobur, 25, chubby and round-faced, short black hair, sleepy half-closed eyes, wrapped in a big blue checkered blanket, holding a phone.
Consistent faces and proportions. No text, no letters, no logos, no watermarks.
```

**00b → `53_00b_xona.png`** (комната, без людей)
```
Vertical 9:16 frame, original stylized 3D illustration, smooth clay-like render, soft global illumination. A small cozy Tashkent apartment living room in the morning, no people: a huge overstuffed teal sofa with puffy cushions and a blue checkered blanket, a low table with a piyola cup and chips, a patterned carpet, a big window with soft morning sun. On the right, the open front door to a bright hallway; on the doormat a pair of bright orange running sneakers. Warm and playful colors. No text, no letters, no logos, no watermarks.
```

**01 → `53_01.png`** (хук: на диване)
```
Vertical 9:16 frame, original stylized 3D illustration, smooth clay-like render, shallow depth of field. Use Jasur from the attached character sheet and the room from the attached room image. Jasur lies slumped deep in the teal sofa, hood half on, scrolling his phone, its glow on his bored face. In the sharp foreground at the bottom of the frame, the bright orange running sneakers on the doormat; Jasur glances at them guiltily. Keep the upper third of the frame calm and simple for a big title. No text, no letters, no logos, no watermarks.
```

**02 → `53_02.png`** (диван затягивает)
```
Vertical 9:16 frame, original stylized 3D illustration, smooth clay-like render, playful surreal mood. Jasur from the attached character sheet half-sunk into the teal sofa: the puffy cushions bulge around him like soft hands, the blue checkered blanket drapes over his legs, he yawns with a relaxed, defeated smile. Medium shot, slightly high angle. No text, no letters, no logos, no watermarks.
```

**03 → `53_03.png`** (гора за дверью)
```
Vertical 9:16 frame, original stylized 3D illustration, smooth clay-like render, cinematic lighting. View from behind the teal sofa toward the open front door of the attached room. Through the doorway, instead of a hallway, a gigantic misty mountain towers into the clouds, impossibly steep and dark. Jasur from the attached character sheet peeks over the back of the sofa in the foreground, only his eyes and hood visible, scared. No text, no letters, no logos, no watermarks.
```

**04 → `53_04.png`** (это лестница; последний кадр клипа 3)
```
Vertical 9:16 frame, original stylized 3D illustration, smooth clay-like render, warm sunrise light breaking through clearing fog. The same giant mountain seen through the open front door, but now the fog has cleared and it turns out to be a gigantic staircase of warm stone steps rising into the clouds. The very first step is small and low, right at the doormat, sharp in the foreground with the bright orange sneakers on it; the rest of the staircase is softly blurred. No people. No text, no letters, no logos, no watermarks.
```

**05 → `53_05.png`** (отсчёт на пальцах)
```
Vertical 9:16 frame, original stylized 3D illustration, smooth clay-like render, dramatic warm key light. Jasur from the attached character sheet sits on the very edge of the teal sofa, leaning forward, eyes closed in concentration, one hand raised in front of him with all five fingers spread open. Medium close-up, the open hand sharp in the foreground, his face slightly soft. No text, no letters, no logos, no watermarks.
```

**06 → `53_06.png`** (бежит по ступеням)
```
Vertical 9:16 frame, original stylized 3D illustration, smooth clay-like render, bright sunrise light. Jasur from the attached character sheet, in the mustard hoodie and bright orange running sneakers, runs up the giant warm-stone staircase from the attached image, mid-stride, energetic smile; the step under his foot glows warm. Low angle from below, the staircase rising behind him into golden clouds. No text, no letters, no logos, no watermarks.
```

**07 → `53_07.png`** (друг и пять пальцев)
```
Vertical 9:16 frame, original stylized 3D illustration, smooth clay-like render, warm morning light. In the attached room, Jasur from the attached character sheet, slightly sweaty and happy, in the hoodie and orange sneakers, stands next to the teal sofa where his friend Bobur lies wrapped in the blue checkered blanket scrolling his phone. Jasur looks straight into the camera and raises one open hand with five fingers spread, a confident wink. Medium shot. No text, no letters, no logos, no watermarks.
```

**08 → `53_cover.png`** (обложка)
```
Vertical 9:16 frame, original stylized 3D illustration, smooth clay-like render, bold saturated colors. Jasur from the attached character sheet is being swallowed by the huge teal sofa, only his head and one arm visible, desperately stretching his hand toward the bright orange running sneakers just out of reach in the sharp foreground. Funny, dramatic. Leave the upper third calm and simple for a big title. No text, no letters, no logos, no watermarks.
```

---

## Flow — клипы (9:16, 8 с)

**Клип 1** (кадр `53_01`)
```
Slow push-in from the sneakers on the doormat toward Jasur on the sofa. He scrolls his phone, the phone buzzes in his hand, he glances at the orange sneakers, slowly lifts himself up on one elbow and freezes for a second, thinking. Then he flops back into the cushions with a sigh and pulls his hood down over his eyes. No dialogue, no speech, no subtitles, no text on screen. Sound: phone vibration, a heavy sofa flop, a long sigh. Stylized 3D, smooth clay-like render.
```

**Клип 2** (кадр `53_02`)
```
The sofa comes alive in a playful way: the puffy cushions slowly inflate and wrap around Jasur like soft hands, gently pulling him deeper; the blue checkered blanket slides up over him by itself; a TV remote hops from the table straight into his hand. He doesn't resist, yawns and smiles lazily. Camera slowly orbits around the sofa from a high angle. No dialogue, no speech, no subtitles, no text on screen. Sound: soft squishy cushion sounds, a yawn. Stylized 3D, smooth clay-like render.
```

**Клип 3** (Frames to video: первый кадр `53_03`, последний `53_04`)
```
Jasur peeks over the back of the sofa at the dark misty mountain behind the open front door, his eyes widen, he gulps and slowly ducks down out of sight behind the sofa. The camera slowly rises and pulls back to a wide view of the sunny room. In the doorway the fog clears and warm sunrise light breaks through: the dark mountain transforms into a sunlit staircase of warm stone steps, the first step right at the doormat next to the orange sneakers. Smooth continuous camera move, soft drifting fog. No dialogue, no speech, no subtitles, no text on screen. Sound: low wind, a rising whoosh, a soft chime when the stairs appear. Stylized 3D, smooth clay-like render.
```

**Клип 4** (кадр `53_05`)
```
Jasur sits on the edge of the sofa with his eyes closed and his open hand raised. He folds his fingers one by one, steadily, five, four, three, two, one, until his hand becomes a fist. On the last finger his eyes snap open and he springs up off the sofa in dramatic slow motion, cushions and the blanket flying into the air. Camera stays on his hand, then whip-pans up following his jump. No dialogue, no speech, no lip movement, no subtitles, no text on screen. Sound: a tick on each folded finger, a big whoosh on the jump. Stylized 3D, smooth clay-like render.
```

**Клип 5** (кадр `53_06`)
```
Fast energetic sequence: Jasur runs up the giant warm-stone staircase into the sunrise, each step glowing warm under his feet as he lands on it, his smile growing wider, the sun rising higher behind him. Camera tracks alongside and slightly below him, keeping pace, clouds sliding past in the background. No dialogue, no speech, no subtitles, no text on screen. Sound: rhythmic footsteps, light wind. Stylized 3D, smooth clay-like render.
```

**Клип 6** (кадр `53_07`)
```
Jasur, happy and a bit sweaty, lowers his hand, turns to his lazy friend Bobur lying wrapped in a blanket on the sofa and shows him something on his phone; Bobur glances, rolls his eyes and sighs. Jasur laughs, turns straight to the camera, raises one open hand with five fingers spread toward the lens and winks. The camera slowly pushes in until the open hand fills the frame. No dialogue, no speech, no subtitles, no text on screen. Sound: a short laugh, Bobur's sigh. Stylized 3D, smooth clay-like render.
```
