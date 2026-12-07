#!/usr/bin/env python3
"""Скачивает бесплатные SFX/музыку Mixkit (лицензия Mixkit: можно в соцсетях, без указания автора).
python3 fetch_mixkit.py sfx pop whoosh ...   -> mixkit/<cat>/<id>-<title>.mp3 + index.csv
python3 fetch_mixkit.py music lo-fi ...       -> music/<tag>/..."""
import re, sys, os, csv, time, urllib.request, html
UA = {"User-Agent": "Mozilla/5.0"}
def get(u):
    for i in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
        except Exception as e: err = e; time.sleep(2)
    raise err
kind, cats = sys.argv[1], sys.argv[2:]
base = "https://mixkit.co/free-sound-effects/" if kind == "sfx" else "https://mixkit.co/free-stock-music/"
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mixkit" if kind == "sfx" else "music")
rows = []
for c in cats:
    page = get(base + c + "/").decode("utf-8", "ignore")
    blocks = page.split('data-controller="audio-player"')[1:][:int(os.environ.get("LIMIT", "999"))]
    d = os.path.join(root, c.split("/")[-1]); os.makedirs(d, exist_ok=True); n = 0
    for b in blocks:
        m = re.search(r'preview-url-value="([^"]+\.mp3)"', b); t = re.search(r'card__title">\s*([^<]+?)\s*<', b)
        if not m: continue
        iid = re.search(r'/(\d+)/\1-preview', m.group(1)) or re.search(r'(\d+)', m.group(1))
        title = html.unescape(t.group(1)) if t else ""
        slug = re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')[:50]
        fn = os.path.join(d, f"{iid.group(1)}-{slug}.mp3")
        if not os.path.exists(fn):
            try: open(fn, "wb").write(get(m.group(1))); n += 1
            except Exception as e: print("fail", m.group(1), e); continue
        rows.append([c, os.path.relpath(fn, root), title])
    print(c, len(blocks), "new", n, flush=True)
idx = os.path.join(root, "index.csv")
old = list(csv.reader(open(idx))) if os.path.exists(idx) else []
seen = {r[1] for r in old}
with open(idx, "w", newline="") as f:
    w = csv.writer(f); [w.writerow(r) for r in old + [r for r in rows if r[1] not in seen]]
