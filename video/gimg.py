# Usage: GEMINI_API_KEY=... python3 video/gimg.py "prompt" out.png [ref1.png ref2.png ...]   (env: M=model, AR=9:16)
import json, sys, base64, urllib.request, urllib.error, os, time
key = os.environ["GEMINI_API_KEY"]; prompt, out, refs = sys.argv[1], sys.argv[2], sys.argv[3:]
model = os.environ.get("M", "gemini-3.1-flash-image"); ar = os.environ.get("AR", "9:16")
parts = [{"inline_data": {"mime_type": "image/png" if r.endswith(".png") else "image/jpeg", "data": base64.b64encode(open(r, "rb").read()).decode()}} for r in refs]
parts.append({"text": prompt})
body = {"contents": [{"parts": parts}], "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": ar}}}
for i in range(4):
    try:
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent", data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": key})
        r = json.load(urllib.request.urlopen(req, timeout=180)); break
    except urllib.error.HTTPError as e:
        err = e.read().decode(errors="ignore"); print("err", e.code, err[:300], file=sys.stderr)
        if e.code == 429 and "PerDay" in err: sys.exit(2)
        if e.code in (400, 403, 404): sys.exit(3)
        time.sleep(20 * (i + 1))
else: sys.exit(1)
for p in r["candidates"][0]["content"]["parts"]:
    if "inlineData" in p:
        open(out, "wb").write(base64.b64decode(p["inlineData"]["data"])); print("ok", out, p["inlineData"].get("mimeType")); break
else: print("no image", json.dumps(r)[:500], file=sys.stderr); sys.exit(4)
