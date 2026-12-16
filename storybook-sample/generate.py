"""Generate the sample storybook art with a Gemini (Nano Banana) image model.
Usage: python3 generate.py MODEL_ID [out_dir]
The API key is injected by the session proxy for generativelanguage.googleapis.com.
After the character sheet is made, it is sent along with every page as a reference image."""
import base64, json, os, sys, urllib.request
model = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else "art"
os.makedirs(out, exist_ok=True)
P = json.load(open(os.path.join(os.path.dirname(__file__), "prompts.json")))
url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
ref = None
for name, scene in P["pages"]:
    path = os.path.join(out, name + ".png")
    if os.path.exists(path):
        ref = ref or (open(path, "rb").read() if name.startswith("00") else None); continue
    parts = []
    if ref:
        parts.append({"inline_data": {"mime_type": "image/png", "data": base64.b64encode(ref).decode()}})
        parts.append({"text": "Use the attached character reference exactly: same faces, hair, outfits and puppy."})
    parts.append({"text": f"{P['style']}\n\n{P['characters']}\n\nSCENE: {scene}"})
    body = {"contents": [{"parts": parts}],
            "generationConfig": {"responseModalities": ["IMAGE"],
                                 "imageConfig": {"aspectRatio": "1:1" if name.startswith("00") else "4:3"}}}
    req = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json", "x-goog-api-key": "injected-by-proxy"})
    r = json.load(urllib.request.urlopen(req, timeout=300))
    img = next(p["inlineData"]["data"] for p in r["candidates"][0]["content"]["parts"] if "inlineData" in p)
    data = base64.b64decode(img)
    open(path, "wb").write(data)
    if name.startswith("00"): ref = data
    print("saved", path, len(data) // 1024, "KB", flush=True)
