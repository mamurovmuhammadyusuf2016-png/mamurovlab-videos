# Build the 6-clip Flow sheet (photos + prompts) -> 53-flow-6-clips.html
import base64, html
img = {k: "data:image/jpeg;base64," + base64.b64encode(open(f"build/ref/{k}.jpg","rb").read()).decode() for k in ["H","M","U1","U2"]}
name = {"H":"Дворец<br>1000022567","M":"Миллиардер<br>1000022566","U1":"Usta 1 (худи)<br>1000022562","U2":"Usta 2 (жилет)<br>1000022563"}
END = " No text, no subtitles, no music."
clips = [
 ("Обвал купола","0–8 с","Frames to video — дворец первым кадром",["H"],
  "Photorealistic cinematic vertical shot, low angle looking up at this giant white-marble palace with the golden dome. The golden dome cracks loudly, large cracks spread across it, then the dome collapses inward and crashes down, a huge cloud of white dust and debris rolls toward the camera and fills the frame. Camera slowly pushes in, then shakes on impact. Golden-hour light, epic scale, shallow depth of field."+END),
 ("Мировые строители проваливаются","8–16 с","Ingredients",["H","M"],
  "Photorealistic cinematic vertical shot, fast chaotic comedy at the construction site in front of the marble palace from the reference. European engineers in white helmets proudly point at a new marble wall that tilts and falls flat in a burst of dust; behind them a white industrial bricklaying robot sparks and smokes; a craftsman in a black beret jumps back as polished marble floor tiles crack and pop up like dominoes. Then the billionaire from the reference in a white suit, covered in white dust, sits on the marble staircase, lifts his head to the sky and shouts in despair with arms spread wide. Quick whip pans between the disasters, handheld camera."+END),
 ("Появление героев","16–24 с","Ingredients",["U1","U2","H"],
  "Photorealistic cinematic vertical shot, slow motion. In front of the palace gates from the reference, an old dusty white minivan brakes and stops, lifting a cloud of dust. The two Uzbek builders from the references step out and walk toward the camera through the dust in a heroic slow-motion walk: the younger one in the orange safety vest and beige T-shirt carries a shovel on his shoulder, the older one in the dark dusty hoodie and cargo pants carries a construction bucket. Calm, confident faces. Low camera angle, golden-hour backlight, lens flare."+END),
 ("«Bizga bitta imkoniyat bering» + смех + ключи","24–32 с","Ingredients",["U1","U2","M"],
  "Photorealistic cinematic vertical shot on a marble palace staircase. The older Uzbek builder in the dark dusty hoodie from the reference calmly says one short sentence to the dusty billionaire in the white suit from the reference, the younger builder in the orange vest stands behind him holding a shovel. The billionaire and foreign engineers in white helmets burst out laughing and point at them. Then the billionaire waves his hand dismissively and tosses a golden key ring; the older builder catches it with one hand without looking, still calm, in slow motion."+END),
 ("Работа: таймлапс","32–40 с","Ingredients",["U1","U2","H"],
  "Photorealistic cinematic vertical shot, fast timelapse with speed ramps at the marble palace from the reference. The two Uzbek builders from the references work at superhuman speed: mixing cement in a bucket, laying blocks in perfectly straight rows, plastering a wall smooth in one sweep, laying polished marble tiles that click perfectly into place; then a crane lifts a brand-new golden dome and the older builder in the dark hoodie guides it onto the roof. The sun races across the sky, day turns to night with work lights and back to sunrise. Camera orbits and cranes up to the dome. Dynamic, energetic."+END),
 ("Финал: «Faqat So'qoqda»","40–48 с","Ingredients",["U1","U2","M"],
  "Photorealistic cinematic vertical shot at golden hour. A huge white-marble palace with a golden dome, snowy mountains behind, now stands perfect and shining, fountains running. The billionaire in a clean white suit from the reference hugs the two Uzbek builders from the references with tears of joy, foreign engineers in white helmets applaud in the background. Then the older builder in the dark hoodie turns to the camera, calmly says a short phrase and gives a small confident smile. Camera moves from a wide shot of the palace into a medium close-up of the builder."+END),
]
cards = ""
for i,(t,tm,mode,refs,p) in enumerate(clips,1):
    th = "".join(f'<figure><img src="{img[r]}"><figcaption>{name[r]}</figcaption></figure>' for r in refs)
    cards += f'''<section><h2><span>{i}</span>{html.escape(t)}</h2><div class="meta">{tm} · 8 с · 9:16 · <b>{mode}</b></div>
<div class="refs">{th}</div><pre id="p{i}">{html.escape(p)}</pre><button onclick="navigator.clipboard.writeText(document.getElementById('p{i}').innerText);this.textContent='Скопировано ✓'">Скопировать промт</button></section>'''
open("53-flow-6-clips.html","w").write(f'''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Ustalar — 6 клипов для Flow</title>
<style>body{{margin:0;background:#14161a;color:#eee;font:15px/1.45 system-ui,sans-serif;padding:16px;max-width:760px;margin:auto}}
h1{{font-size:22px;margin:4px 0 14px}}section{{background:#1f2228;border-radius:14px;padding:14px;margin-bottom:16px}}
h2{{font-size:18px;margin:0 0 4px;display:flex;gap:10px;align-items:center}}h2 span{{background:#f5a623;color:#111;border-radius:50%;width:30px;height:30px;display:grid;place-items:center;flex:none}}
.meta{{color:#aaa;font-size:13px;margin-bottom:10px}}.meta b{{color:#f5a623}}.refs{{display:flex;gap:10px;flex-wrap:wrap}}
figure{{margin:0;width:150px}}figure img{{width:150px;height:200px;object-fit:cover;border-radius:10px;display:block}}figcaption{{font-size:12px;color:#ccc;text-align:center;margin-top:4px}}
pre{{white-space:pre-wrap;background:#111316;padding:10px;border-radius:8px;font-size:13px;margin:12px 0 8px}}button{{background:#f5a623;border:0;border-radius:8px;padding:9px 14px;font-weight:600}}</style></head>
<body><h1>Ustalar — 6 клипов для Flow</h1>{cards}<p style="color:#999">Текст, голос, музыку и плашку с телефонами делаю я.</p></body></html>''')
