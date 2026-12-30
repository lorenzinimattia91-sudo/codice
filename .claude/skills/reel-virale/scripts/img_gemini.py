import requests,base64,sys
from concurrent.futures import ThreadPoolExecutor
ST=" Premium cinematic 3D render, black and gold palette, deep pure black background, warm golden rim light, floating gold dust, a tiny accent of red, razor sharp, high contrast, absolutely no text, no letters, no numbers, no logos, no human faces."
P={
"hook":("9:16","A tall row of glossy golden bar-chart columns rising to the right with a golden arrow, but the tallest column is cracked open and gold coins pour out of the crack and fall into darkness. Dramatic low angle. Main subject in the lower two thirds, dark empty space on top."),
"errore":("9:16","Close-up of a businessman's hands (no face) on a dark desk with a calculator and paper reports, a glowing red warning light reflecting on the papers, golden desk lamp light. Dark empty space on top."),
"box":("1:1","A single elegant matte black product box with golden edges and gold ribbon band, centered, floating, isolated on pure black background."),
"gift":("1:1","A small shiny golden gift box with black bow, centered, floating, isolated on pure black background."),
"coins":("1:1","A neat tall stack of shiny gold coins, centered, isolated on pure black background."),
"struttura":("9:16","A miniature shop building with golden lit windows standing on a pillar made of stacked gold coins, the coins support the whole building. Dark empty space on top."),
"forbici":("9:16","Large golden scissors cutting a big stack of gold coins in half, the coins split and fly apart, sparks, red glow. Dark empty space on top."),
"regalo":("9:16","A businessman's hand in dark suit sleeve handing a black premium product box with a small golden gift on top to a customer's hand across a shop counter, golden sparkles, no faces. Dark empty space on top."),
"finale":("9:16","A golden glowing brain made of tiny gears and rising bar charts floating above an open dark hand, golden particles rising. Dark empty space on top."),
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
