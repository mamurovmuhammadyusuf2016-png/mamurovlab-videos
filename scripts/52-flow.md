# 52 — «Svetni kim o'chirdi?»: промты Flow с местом под рекламу

## Как устроена реклама
Во всех 6 клипах есть товар одного «бренда»: ярко-оранжевая упаковка и белый круглый пустой логотип. Это выглядит как один спонсор на весь ролик. Когда появится рекламодатель, в Ingredients кладём фото его товара и логотип и перегенерируем только эти клипы.

| Клип | Рекламное место |
|---|---|
| 1 | оранжевая коробка чая на столе (бабушка заваривает) |
| 2 | оранжевый фонарик у бабушки в кармане |
| 3 | оранжевый пауэрбанк у папы |
| 4 | оранжевая бутылка сока на столе |
| 5 | телевизор включается: оранжевый экран «REKLAMA UCHUN JOY» |
| 6 | оранжевая коробка чая рядом с корзиной телефонов, финальный пэкшот |

В углу ролика ставлю плашку «REKLAMA UCHUN JOY · @mamurovlab» (как в 49). Если Flow исказит надпись на ТВ, заменю её при монтаже.

## Какая картинка к какому клипу
- Клип 1 — `52_01` (все в телефонах)
- Клип 2 — `52_02` (бабушка у щитка)
- Клип 3 — `52_03` (темнота, спичка)
- Клип 4 — `52_04` (ужин при свечах)
- Клип 5 — первый кадр `52_04`, последний кадр `52_05` (бабушка подмигивает)
- Клип 6 — `52_06` (корзина с телефонами)
- В Ingredients можно добавить лист семьи `52_00_oila`.

---

**Клип 1**
```
Slow dolly-in toward the grandmother at the table. She picks up a bright orange box of tea with a plain white round logo badge, turns it so the box faces the camera, spoons tea into the teapot and sets the orange box on the table in the foreground. She pours tea into a piyola cup and holds it out toward her family, but nobody looks up: the father keeps scrolling on the sofa, the son taps his phone game, the daughter swipes her tablet, the mother scrolls at the counter. The grandmother lowers the cup and sighs. Cold blue screen glow on their faces, warm lamp light on her and on the orange tea box. No dialogue, no speech, no subtitles. Ambient room tone, faint notification pings. Stylized 3D, smooth clay-like render.
```

**Клип 2**
```
The grandmother quietly glances back toward the living room, gives a tiny determined nod, and pulls the main switch of the electrical panel down. Click. All lights and the blue glow of the phones go out; darkness. A beat later she takes a small bright orange flashlight with a white round logo badge out of her vest pocket and clicks it on; its beam lights her sly smile from below and catches the orange flashlight body. Camera: low angle over her shoulder, slight push-in. No dialogue, no speech, no subtitles. Sound: switch click, electrical hum dying, flashlight click. Stylized 3D, smooth clay-like render.
```

**Клип 3**
```
Dark living room. The son shakes his phone, the daughter taps her black tablet, the mother frowns. The father proudly pulls out a bright orange power bank with a white round logo badge, plugs in his phone, the power bank's orange light glows, he holds the phone up searching for a signal, then gives up with a shrug and puts the orange power bank on the table facing the camera. One by one they lower their phones and look at each other awkwardly. In the foreground the grandmother strikes a match and lights a candle; the warm flame reveals the faces. Slow pull-back. No dialogue, no speech, no subtitles. Sound: groans, match strike. Stylized 3D, smooth clay-like render.
```

**Клип 4**
```
Warm candlelit family dinner. The mother opens a bright orange bottle of juice with a white round logo badge and pours it into the children's cups, then sets the bottle on the table, label toward the camera, lit by the candle. The father tells an animated story with big gestures, everyone bursts out laughing, the son wipes a tear of laughter, the daughter hugs the grandmother. Candle flames flicker, steam rises from the tea. Slow circular camera orbit around the table. No dialogue, no lip-synced speech, only laughter. No subtitles. Stylized 3D, smooth clay-like render.
```

**Клип 5** (Frames to video: первый кадр `52_04`, последний `52_05`)
```
The candlelit dinner continues, then suddenly the lights snap back on and the TV on the wall turns on by itself showing a bright orange full-screen ad with big white text "REKLAMA UCHUN JOY". Everyone blinks and squints, hands reach toward their phones and then stop. The camera quickly whip-pans to the hallway and lands on the grandmother next to the open electrical panel, her hand on the switch; she looks into the camera and winks with a sly, warm smile. No dialogue, no speech, no subtitles. Sound: electrical hum of lights turning on, TV jingle, a soft chime on the wink. Stylized 3D, smooth clay-like render.
```

**Клип 6**
```
The next evening, the whole family eats plov together and laughs at the table. The camera starts on the family, then slowly pulls back and racks focus to the foreground: the wicker basket holding four dark smartphones, and next to it a bright orange box of tea with a white round logo badge, facing the camera. The grandmother glances at the basket and smiles. Final frame: basket and orange tea box sharp, the happy family softly blurred behind. No dialogue, no speech, no subtitles. Sound: warm chatter and laughter. Stylized 3D, smooth clay-like render.
```
