# 41 — Kelin vs qaynona: serviz (мультик для маминого канала @eski_idishlar_olaman)

Канал: @eski_idishlar_olaman (мама скупает старую посуду: хрусталь, фарфор, сервизы, Ташкент). Аккаунт НЕ подключён к Zernio — публикация вручную или после подключения.
Формат: 3D-мультик. Сделан БЕЗ Flow (пользователь попросил 05.12): персонажи-«игрушки», комната и сервант собраны кодом в three.js (`video/41-kelin-qaynona/scene.html`), губы двигаются по громкости голоса. Озвучка: Q и O — gemini-3.8-flash-tts, все реплики K — gemini-3.8-flash-lite-tts (лимит). Генерация картинок Gemini на бесплатном ключе недоступна (лимит 0).
Длина: **~33 с** (4 × 8 с + ~1 с финальной карточки; озвучка ~63 слова).
Механика канала: спор в первом кадре, вопрос с ответом одной цифрой («1» или «2»), повод переслать («qaynonangizga / kelinigizga yuboring»), петля: последняя фраза «Bu mening sepim!» повторяет фразу из первого клипа, только теперь её говорит невестка.
Продающая часть: скупщица («Opa») — герой, который мирит семью; телефон и Telegram висят плашкой весь ролик и крупно в финале.

## Озвучка (voice.txt; Q — qaynona, K — kelin, O — opa)
1. K: Oyi, shu servizni o'ttiz yilda bir marta ham ishlatmadingiz-ku!
2. Q: Tegma! Bu mening sepim!
3. K: Har hafta changini artaman! Uyda joy yo'q!
4. Q: Mehmon kelsa-chi? Uyat bo'ladi!
5. K: Mehmonlar bir martalik stakandan ichyapti-ku!
6. O: Xrustal, chinni, serviz — hammasini olamiz. Toshkent bo'ylab, uyingizdan olib ketamiz.
7. Q: Voy... shunchami?! Kelin, sening sepingdagi servizni ham olib chiq!
8. K: Yo'q! Bu mening sepim!
9. O: Kim haq? Kelin bo'lsa — bir, qaynona bo'lsa — ikki deb yozing.

Голоса Gemini TTS: Q — Gacrux (зрелый), K — Leda (молодой), O — Sulafat (тёплый). Q и K — одним multi-speaker запросом (экономит дневной лимит), O — отдельно.

## Раскадровка (✅ — выбранный вариант)
1. Хук (0–8 с) «30 лет без дела»:
   - ✅ Гостиная, сервант до потолка набит хрусталём. Невестка тянется к сервизу с пустой коробкой, свекровь встаёт между ней и сервантом, раскинув руки. Камера с уровня полки: на переднем плане размыт хрустальный бокал, в фокусе лица. С первого кадра огромное «30 YIL», под ним «1 marta ham ishlatilmagan»; на «Tegma!» текст дрожит и ломается.
   - Перетягивание сервиза за два края, чашки звенят.
   - Крупно: пыльная чашка, палец проводит полосу по пыли, отъезд к спорящим.
   - Сервант говорит сам («Meni 30 yil hech kim ochmadi»).
2. Спор (8–16 с) «пыль против гостей»:
   - ✅ Сплит-экран как в ринге: слева невестка чихает от облака пыли (метка «1 — KELIN»), справа свекровь с гордостью держит вазу (метка «2 — QAYNONA»). На «бир мартали стакан» влетает пластиковый стаканчик, свекровь застывает. Камера качается от одной к другой, motion blur на перебросах.
   - Флешбэк: свадьба 1995 года, сервиз в приданом.
   - Счётчик пыли «52 hafta × 30 yil».
   - Гости за дастарханом пьют из пластиковых стаканчиков, сервиз смотрит на это из серванта.
3. Решение (16–24 с) «звонок в дверь»:
   - ✅ Звонок в дверь. Входит Opa (скупщица), поднимает хрустальную вазу к свету (блики, DOF), пишет что-то в блокнот и показывает свекрови, сама цифра не видна. Плашка «📲 Rasmini Telegramga yuboring → narxini aytamiz». Камера облетает вазу.
   - Невестка тайком фотографирует сервант и отправляет в Telegram.
   - Свекровь сама звонит по номеру с плашки.
   - Табличка «Eski idish olamiz» на двери соседа.
4. Поворот + петля (24–33 с) «теперь продаёт свекровь»:
   - ✅ Свекровь с деньгами в руке сияет, сама выгребает хрусталь из второго шкафа и показывает на нераспакованную коробку с сервизом невестки. Невестка обнимает свою коробку: «Yo'q! Bu mening sepim!»: та же поза, что у свекрови в первом кадре. На паузе стоп-кадр и финальная карточка: «KIM HAQ? 1 — KELIN · 2 — QAYNONA», телефон, Telegram, «Toshkent bo'ylab eski idish olamiz», «Qaynonangizga yuboring 😄». Последний кадр стыкуется с первым.
   - Свекровь и невестка вместе пересчитывают деньги, мир.
   - Свекровь покупает на эти деньги новый современный сервиз и снова прячет его в сервант (бесконечный круг).
   - Opa уходит, а свекровь кричит ей вслед: «Yana keling!»

## Общий стиль (в конец каждого промта Flow)
3D animated film, Pixar-style, expressive comedic faces, warm cozy cinematic lighting, shallow depth of field, Uzbek family in a Tashkent apartment, vertical 9:16. Characters talk with lively mouth movement and gestures, but no audible speech, no text, no subtitles, no music — only soft room ambience and glass clinks.

## Ingredients (сначала картинки, сохранить как ингредиенты)
- QAYNONA: 3D Pixar-style animated character, Uzbek grandmother about 62, round kind but stubborn face, dark eyebrows, colorful atlas-pattern headscarf tied at the back, long floral house dress with a knitted vest, gold tooth hint in her smile, full body, neutral standing pose, plain light grey background, soft studio light.
- KELIN: 3D Pixar-style animated character, young Uzbek woman about 25, long dark braid, light headscarf pushed back, modern pastel house dress with an apron, yellow rubber gloves, full body, neutral standing pose, plain light grey background, soft studio light.
- OPA: 3D Pixar-style animated character, friendly Uzbek woman about 50, confident smile, neat dark coat over a dress, small leather handbag, small notebook and pen in hand, full body, neutral standing pose, plain light grey background, soft studio light. (Если хотите, чтобы была похожа на маму, пришлите её фото.)
- ROOM: 3D Pixar-style interior, Uzbek living room (mehmonxona) in a Tashkent apartment, huge dark wooden Soviet-era display cabinet (servant) floor to ceiling packed with cut crystal vases, crystal bowls, cobalt-and-gold porcelain tea sets and stacked plates, red patterned carpet on the floor and wall, soft afternoon window light with dust in the air, vertical 9:16, no people.

## Клипы (Ingredients to video, 9:16, 8 с)
1. [QAYNONA + KELIN + ROOM] — Young woman in yellow gloves walks toward the crystal-packed cabinet holding an empty cardboard box and points at the porcelain tea set; grandmother rushes in and stands between her and the cabinet, arms spread wide, shaking her head dramatically. Low camera from a cabinet shelf, a blurred crystal glass in the foreground, slow push-in between the two faces.
2. [QAYNONA + KELIN + ROOM] — Young woman wipes a shelf, a cloud of dust puffs up and she sneezes comically; grandmother lifts a crystal vase proudly to her chest like a treasure, then freezes in surprise when the young woman holds up a cheap plastic cup. Camera swings left-right between them like a boxing match.
3. [OPA + QAYNONA + ROOM] — Doorbell; a friendly woman with a notebook enters, lifts a crystal vase toward the window light so it sparkles, nods approvingly, writes in her notebook and shows the page to the grandmother (page not readable); grandmother's eyes go wide. Camera slowly orbits the sparkling vase, shallow depth of field.
4. [QAYNONA + KELIN + ROOM] — Grandmother happily holds a stack of banknotes, then eagerly pulls more crystal out of the cabinet and points at a sealed gift box with a new tea set; the young woman hugs that box to her chest, arms wrapped around it, shaking her head — mirroring the grandmother's pose from the beginning. Ends on a freeze-worthy wide shot of both.

## Надписи и звук
- Первый кадр: «30 YIL» + «1 marta ham ishlatilmagan». Метки «1 — KELIN» / «2 — QAYNONA» во 2-м клипе. Плашка внизу весь ролик: «Eski idish olamiz · +998903165369 · Telegram».
- Финал: «KIM HAQ? 1 — KELIN · 2 — QAYNONA», «📞 +998903165369», «Telegram: @gulfina2505», «Toshkent bo'ylab eski idish olamiz», «QAYNONANGIZGA YUBORING 😄».
- Музыка: озорная комедийная (пиццикато + дойра), стоп на «Tegma!», скрэтч пластинки на повороте. SFX: звон хрусталя, чих, звонок в дверь, «дзынь» кассы на деньгах, удар-«бум» на финальной карточке.

## Подпись
Qaynona: "Bu mening sepim!" 😤 Kelin: "30 yilda bir marta ham ishlatilmadi!" 🙄 Kim haq? Kelin bo'lsa — 1, qaynona bo'lsa — 2 deb yozing 👇 Qaynonangizga yuboring 😄

Uyingizda ishlatilmay yotgan xrustal, chinni, serviz bormi? Toshkent bo'ylab uyingizdan olib ketamiz 🍽️
📞 +998903165369
📲 Telegram: rasmini yuboring — narxini aytamiz

#xrustal #serviz #chinni #eskiidish #toshkent

## Обложка
Кадр из клипа 1: свекровь раскинула руки перед сервантом, невестка с коробкой. Текст: «KELIN vs QAYNONA» / «KIM HAQ? 1 yoki 2». В зоне y=240–1680.
Запасной фон FLUX (без текста): 3D Pixar-style Uzbek grandmother in a colorful headscarf standing protectively with arms spread in front of a tall wooden cabinet full of sparkling crystal and porcelain, young woman with a cardboard box beside her, warm cozy light, vertical, no text.

## Первый комментарий
Kim haq? Faqat 1 yoki 2 deb yozing 👇 Uyingizda eski serviz bo'lsa, rasmini Telegramga yuboring 📲
