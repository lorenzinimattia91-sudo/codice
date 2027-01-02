"""python3 -B gemini_copertina.py <cartella> <img stile> <secondo> <x0> <y0> <larghezza> <nome> [caption] : foto.<nome>.png da Gemini, piu' caption.txt se richiesta (chiave dal proxy)"""
import sys,cv2,json,base64,urllib.request,concurrent.futures as c
W,ST,T,x0,y0,w=sys.argv[1:7]; N=sys.argv[7]; x0,y0,w=[float(v)*3 for v in(x0,y0,w)]
f=cv2.imread(f"{W}/sr/{round(float(T)*30):04d}.jpg"); h=w*16/9; f=f[int(y0):int(y0+h),int(x0):int(x0+w)]; f=cv2.resize(f,(1080,1920),interpolation=cv2.INTER_CUBIC); cv2.imwrite(W+f"/base.{N}.jpg",f,[1,95])
b=lambda p:{"inlineData":{"mimeType":"image/jpeg","data":base64.b64encode(open(p,"rb").read()).decode()}}
def call(m,parts,cfg):
    r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",json.dumps({"contents":[{"parts":parts}],"generationConfig":cfg}).encode(),{"x-goog-api-key":"proxy","Content-Type":"application/json"})
    try: return json.load(urllib.request.urlopen(r,timeout=100))["candidates"][0]["content"]["parts"]
    except urllib.error.HTTPError as e: return [{"text":"ERR "+e.read().decode()[:400]}]
IMG="""Image 1 is a real photo of two dancers, a still from their own dance lesson video. Image 2 is the cover of the previous episode of the same series: use it ONLY as reference for light, colour grading and photographic quality.
Retouch image 1 so it looks like a sharp professional event photograph with the same look as image 2: warm amber low-key lighting, soft golden rim light on the couple, dark brown out-of-focus background with the same dance hall, rich contrast, clean skin and fabric detail, no motion blur or compression artefacts.
Keep everything about the two dancers exactly as in image 1: same faces and identity, same expressions, same pose, same flying hair and hand positions, same body shapes, same clothes (his white t-shirt and ripped grey jeans, her black 'I love bachata' crop top and wide black trousers), same framing. Remove the phone-holding bystanders or leave them as dark blurred silhouettes. Keep the top fifth of the image dark and simple. Do NOT add any text, logo, watermark, border or icon. Vertical 9:16."""
CAP="""Scrivi la caption Instagram (in italiano) per il Reel "Bachazouk tutorial in 25 sec - Sequenza 02" di Mattia Lorenzini, insegnante di bachata sensual e bachazouk (scuola Sabor Latino, Livorno e Toscana), che balla con Tonia.
Stesso stile e stessa lunghezza, MOLTO concisa, di quella dell'episodio 01:
---
Bachata sensual: tutorial in 20 secondi 🔥 Sequenza 01

Giro con cambré, head roll, side wave e doppio giro: segui il conteggio a schermo.
La guida parte dal corpo, non dalle braccia.

📌 Salvalo e provalo con chi balla con te
➡️ Seguimi per altri tutorial di bachata sensual

Corsi di bachata a Livorno e in Toscana
---
Contenuto del video: head roll, giri multipli, body drop e hair whip, con conteggio 1-8 a schermo. NON c'e' nessun cambre'. Prima riga con la parola chiave bachazouk. Parole chiave naturali per la ricerca, nessun hashtag, CTA finale che faccia salvare, mandare al partner e seguire. Non inventare fatti. Rispondi solo con la caption."""
def img(k):
    for p in call("gemini-3-pro-image",[{"text":IMG},b(W+f"/base.{N}.jpg"),b(ST)],{"responseModalities":["IMAGE","TEXT"],"imageConfig":{"aspectRatio":"9:16","imageSize":"2K"}}):
        if "inlineData" in p: open(f"{W}/foto.{k}.png","wb").write(base64.b64decode(p["inlineData"]["data"])); return f"ok {k}"
        t=p.get("text","")
    return t
def cap(_):
    t=call("gemini-pro-latest",[{"text":CAP}],{})[-1].get("text",""); open(W+"/caption.txt","w").write(t); return t
with c.ThreadPoolExecutor() as e:
    for r in [e.submit(img,N)]+([e.submit(cap,0)] if len(sys.argv)>8 else []): print(r.result())
