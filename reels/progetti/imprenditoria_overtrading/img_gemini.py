import requests,base64,sys
from concurrent.futures import ThreadPoolExecutor
ST=" Premium cinematic 3D render, black and gold palette, deep pure black background, warm golden rim light, floating gold dust, a tiny accent of red, razor sharp, high contrast, absolutely no text, no letters, no numbers, no logos, no human faces."
P={
"hook":("9:16","A tall golden rocket-shaped bar chart arrow shooting upward, but its base is crumbling into falling gold coins and dust that vanish into darkness. Dramatic low angle. Main subject in the lower two thirds, dark empty space on top."),
"vuoto":("9:16","An open luxurious black and gold bank vault, almost completely empty, only two lonely gold coins on the floor, a single golden spotlight, cold red glow at the edges. Dark empty space on top."),
"ordine":("9:16","A huge stack of black shipping crates with golden edges on a dark factory floor, golden light beams from above, sense of a big important order. Dark empty space on top."),
"acciaio":("9:16","Dark industrial steel mill, glowing molten steel and stacks of steel beams lit by warm golden and orange light, sparks flying. Dark empty space on top."),
"clessidra":("9:16","A tall elegant golden hourglass where gold coins instead of sand slowly fall, on a dark reflective surface, dramatic golden rim light. Dark empty space on top."),
"buco":("9:16","A golden upward growth arrow made of gold bars, while underneath a black hole drain swallows a stream of gold coins, red glow inside the hole. Dark empty space on top."),
"accordo":("9:16","Two hands in dark suit sleeves shaking over a dark negotiation table with a golden pen and closed black folder, golden sparkles, no faces. Dark empty space on top."),
"cassa":("9:16","A black and gold safe being filled by a stream of gold coins flowing in from the side, warm glow, sense of balance and security. Dark empty space on top."),
}
def go(k):
    a,p=P[k]
    for m in ("gemini-3.1-flash-image","gemini-2.5-flash-image"):
        try:
            r=requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",headers={"x-goog-api-key":"proxy"},timeout=120,json={"contents":[{"parts":[{"text":p+ST}]}],"generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":a}}})
            for q in r.json()["candidates"][0]["content"]["parts"]:
                if "inlineData" in q: open(f"assets/{k}.png","wb").write(base64.b64decode(q["inlineData"]["data"])); return k+" ok "+m
        except Exception as e: err=repr(e)+r.text[:200]
    return k+" ERR "+err
with ThreadPoolExecutor(9) as ex:
    for x in ex.map(go,sys.argv[1:] or P): print(x,flush=True)
