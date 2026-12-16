import json, sys, base64, urllib.request, os
# Usage: GEMINI_API_KEY=... python3 video/stt.py audio.wav   (env: M=model) -> transcript in the original language
key=os.environ["GEMINI_API_KEY"]; model=os.environ.get("M","gemini-3.5-flash")
data=base64.b64encode(open(sys.argv[1],"rb").read()).decode()
mime="audio/wav" if sys.argv[1].endswith(".wav") else "audio/mpeg"
body={"contents":[{"parts":[{"text":"Transcribe ALL speech word for word in the original language (Uzbek, Latin script). Transcribe English words too. Mark long pauses with ' / '. Output only the transcript."},{"inlineData":{"mimeType":mime,"data":data}}]}]}
req=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",data=json.dumps(body).encode(),headers={"Content-Type":"application/json","x-goog-api-key":key})
r=json.load(urllib.request.urlopen(req,timeout=120))
print(r["candidates"][0]["content"]["parts"][0]["text"])
