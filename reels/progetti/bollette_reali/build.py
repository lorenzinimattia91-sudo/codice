#!/usr/bin/env python3
"""Reel senza faccia "Il prezzo della distrazione": bollette reali (ritagli oscurati in assets/b*.png) + animazioni.
Voce = assets/voce.wav (Algieba, approvata), tempi parole in assets/voce.wav.json. Scrive index.html, compositions/, sfx.json."""
import json, html
W, H = 1080, 1920
YEL, CORAL, RED, GREEN, WA, BLUE = "#FFD21F", "#E8453C", "#E3262F", "#1FA34A", "#25D366", "#2F6BFF"
words = json.load(open("assets/voce.wav.json"))
VOICE = 75.56
TOTAL = 76.6
T6 = [4.4, 6.5, 9.8, 11.0, 12.2, 13.2]
esc = lambda s: html.escape(s, quote=True)

# ---------------------------------------------------------------- sottotitoli (in basso, sotto i contenuti)
FIX = {"bollete": "bollette", "fisseoneri,": "fissa e oneri,", "fisseoneri": "fissa e oneri", "istimati,": "stimati,", "kWh,": "al kilowattora,", "mandalo": "Mandalo", "istimati.": "stimati.", "metrocubo.": "metro cubo.", "fisse": "fissa", "All": "A", "'Ivorno": "Livorno", "a": "a", "eccole": "ecco le",
       "Viagra": "via", "ribaldi": "Garibaldi", "Questo": "Questa", "risparmia": "Risparmia", "facile.": "Facile.", "facile,": "Facile,"}
toks = []
for i, w in enumerate(words):
    t = w[0]
    if t == "non" and i + 1 < len(words) and words[i + 1][0] == "la" and words[i - 1][0] == "almeno": continue
    if t == "a" and i + 1 < len(words) and words[i + 1][0] == "risparmia": continue
    if t.startswith(",") and toks:  # "0 ,153" -> "0,153"
        toks[-1]["w"] += t; toks[-1]["e"] = w[2]; continue
    if t.startswith("'") and toks:
        toks[-1]["w"] = (toks[-1]["w"] if toks[-1]["w"] != "A" else "A") + t if toks[-1]["w"] != "A" else "A Livorno"; toks[-1]["e"] = w[2]; continue
    toks.append(dict(w=FIX.get(t, t), s=w[1], e=w[2]))
toks = [t for t in toks if t["w"] != "prende."]
for k, t in enumerate(toks):
    if t["w"] == "solo" and 52 < t["s"] < 53: t["w"] = "sono"
    if t["w"] == "a" and 30 < t["s"] < 30.4: t["w"] = "al"
    if t["w"] in ("capisce", "capisci.", "capis."): t["w"] = "capisce."
    if t["w"] == "marti": t["w"] = "martedì"
    if t["w"] == "gassa": t["w"] = "gas"
    if t["w"] == ",18." and t["s"] > 52.5: t["w"] = ",69."
    if t["w"] == "di" and 55.3 < t["s"] < 55.5: t["w"] = "\x00"
toks = [t for t in toks if t["w"] != "\x00"]
KEY = {"794", "euro", "stimati", "variabile", "2", "15", "riga.", "18", "59.", "quota", "fissa", "oneri", "spenta.", "peggiore?", "2021.", "373",
       "davvero.", "Risparmia", "Facile.", "0,153", "0,154", "0,179", "0,56", "0,676", "0,69.", "700", "martedì", "22", "ultimo", "3", "gennaio.",
       "lunedì.", "lunedì", "gratis.", "Garibaldi", "86,", "Franza."}
chunks, cur = [], []
for t in toks:
    cur.append(t)
    if len(cur) == 3 or t["w"][-1] in ".,?!:" or len(t["w"]) > 9:
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
subs = []
for j, c in enumerate(chunks):
    a = c[0]["s"]; b = chunks[j + 1][0]["s"] if j + 1 < len(chunks) else c[-1]["e"] + .5
    b = min(b, c[-1]["e"] + .6)
    if a >= 69.9: continue   # cartello finale: testo proprio
    parts = [f'<span{" class=k" if t["w"].strip(".,?!") in {k.strip(".,?!") for k in KEY} else ""}>{esc(t["w"])}</span>' for t in c]
    subs.append((round(a, 2), round(b - a, 2), " ".join(parts)))

# ---------------------------------------------------------------- scene
SC = [("s1", 0.0, 4.6), ("s2", 4.6, 13.3), ("s3", 13.3, 20.8), ("s4", 20.8, 30.1), ("s5", 30.1, 38.9),
      ("s6", 38.9, 53.7), ("s7", 53.7, 58.0), ("s8", 58.0, 69.9), ("s9", 69.9, TOTAL)]
CSS = f'''
    .hd {{ left:0; top:250px; width:{W}px; text-align:center; font:900 italic 74px Inter; letter-spacing:-.02em; }}
    .hd em {{ display:block; font:italic 700 54px 'Playfair Display Italic',serif; color:{YEL}; margin-top:6px; }}
    .tag {{ left:{W//2-170}px; top:150px; width:340px; text-align:center; padding:10px; border-radius:40px; background:{RED}; font:900 38px Inter; }}
    .doc {{ left:60px; width:960px; background:#fff; border-radius:22px; overflow:hidden; box-shadow:0 24px 60px rgba(0,0,0,.55); }}
    .doc img {{ display:block; width:100%; }}
    .hl {{ position:absolute; left:-6px; border:7px solid {RED}; border-radius:12px; box-shadow:0 0 0 9999px rgba(0,0,0,0); }}
    .big {{ left:0; width:{W}px; text-align:center; font:900 italic 200px Inter; color:{YEL}; letter-spacing:-.05em; line-height:1; text-shadow:0 10px 40px rgba(0,0,0,.6); }}
    .lab {{ left:0; width:{W}px; text-align:center; font:900 56px Inter; }}
    .stamp {{ padding:6px 26px; border:10px solid {RED}; border-radius:20px; color:{RED}; background:rgba(255,255,255,.94); font:900 84px Inter; transform:rotate(-8deg); }}
    .card {{ width:300px; height:400px; border-radius:26px; background:#fff; color:#111; padding:26px; box-shadow:0 18px 40px rgba(0,0,0,.5); }}
    .card i {{ display:block; height:16px; margin:18px 0; border-radius:8px; background:#DDD; }}
    .card b {{ display:block; font:900 76px Inter; color:{RED}; margin-top:40px; text-align:center; }}
    .bar {{ left:110px; width:860px; height:90px; border-radius:20px; background:rgba(255,255,255,.12); overflow:hidden; }}
    .bar i {{ display:block; height:100%; transform-origin:0 50%; }}
    .bar span {{ position:absolute; left:24px; top:0; font:900 44px/90px Inter; }}
    .chk {{ left:90px; width:900px; padding:24px 30px; border-radius:24px; background:rgba(255,255,255,.95); color:#111; font:800 46px Inter; display:flex; gap:22px; align-items:center; }}
    .chk span {{ flex:none; width:70px; height:70px; border-radius:50%; background:{GREEN}; color:#fff; font:900 44px/70px Inter; text-align:center; }}
    .shop {{ left:{W//2-380}px; top:330px; width:760px; height:560px; border-radius:30px; overflow:hidden; border:6px solid #fff; }}
    .shop img {{ width:100%; height:100%; object-fit:cover; object-position:50% 30%; }}
    .logo {{ left:{W//2-380}px; width:760px; padding:26px; border-radius:26px; background:#fff; }} .logo img {{ width:100%; display:block; }}
    .col {{ top:300px; width:470px; text-align:center; font:900 60px Inter; }}
    .of {{ width:470px; height:300px; border-radius:28px; padding:24px 20px; text-align:center; color:#111; box-shadow:0 14px 34px rgba(0,0,0,.45); }}
    .of b {{ display:block; font:900 92px Inter; letter-spacing:-.04em; line-height:1.05; }} .of small {{ display:block; font:800 30px Inter; opacity:.75; }}
    .of em {{ display:block; font:800 34px Inter; font-style:normal; margin-top:10px; }}
    .of.sm {{ width:470px; height:200px; padding:16px 20px; }} .of.sm b {{ font-size:70px; }} .of.sm em {{ font-size:28px; margin-top:4px; }}
    .of.hot {{ height:280px; outline:6px solid {RED}; }}
    .seal {{ position:absolute; right:-14px; top:-20px; padding:8px 16px; border-radius:16px; background:{RED}; color:#fff; font:900 28px Inter; transform:rotate(8deg); }}
    .fix {{ position:absolute; left:-12px; top:-20px; padding:8px 16px; border-radius:16px; background:#111; color:{YEL}; font:900 28px Inter; transform:rotate(-6deg); }}
    .note {{ left:60px; top:1420px; width:{W - 120}px; text-align:center; font:600 30px Inter; color:rgba(255,255,255,.75); }}
    .cal {{ left:43px; top:420px; width:994px; display:flex; flex-wrap:wrap; gap:14px; }}
    .day {{ position:relative; width:130px; height:130px; border-radius:20px; background:#fff; color:#111; font:900 52px/130px Inter; text-align:center; overflow:hidden; }}
    .day small {{ position:absolute; left:0; top:8px; width:100%; font:800 22px Inter; line-height:1; color:#888; }}
    .day .x {{ position:absolute; inset:0; background:{RED}; opacity:.9; color:#fff; font:900 70px/130px Inter; transform-origin:0 50%; }}
    .day.go {{ background:{GREEN}; color:#fff; }} .day.go small {{ color:#DFF5E5; }}
    .pill {{ left:{W//2-460}px; width:920px; padding:22px; border-radius:30px; text-align:center; font:900 44px Inter; }}
    .fam {{ left:{W//2-300}px; top:380px; width:600px; text-align:center; font-size:200px; line-height:1; }}
'''
def comp(cid, body, js, bg):
    return f'''<template>
  <style>
    #root {{ position:absolute; inset:0; overflow:hidden; background:{bg}; font-family:Inter,sans-serif; color:#fff; }}
    .abs {{ position:absolute; }}
    {CSS}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}" data-layout-allow-overlap data-layout-allow-occlusion>
{body}
  <div id="{cid}-fl" class="abs" style="inset:0;background:#fff"></div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#{cid}-fl",{{opacity:.45}},{{opacity:0,duration:.25,ease:"power2.out"}},0);
{js}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
'''
pop = lambda sel, t, extra="": f'tl.fromTo("{sel}",{{scale:.3,opacity:0}},{{scale:1,opacity:1,duration:.3,ease:"back.out(2.2)"{extra}}},{t:.2f});\n'
upin = lambda sel, t: f'tl.fromTo("{sel}",{{y:80,opacity:0}},{{y:0,opacity:1,duration:.35,ease:"back.out(1.6)"}},{t:.2f});\n'
def doc(cid, img, top, hl=()):
    sc = 960 / {"b1_tabella": 884, "b2_tabella": 624, "b3_tabella": 980, "b3_offerta": 980, "b1_importo": 440, "b2_totale": 330}[img]
    boxes = "".join(f'<div class="hl" id="{cid}-h{k}" style="top:{y0 * sc - 6:.0f}px;height:{(y1 - y0) * sc + 12:.0f}px;width:972px"></div>' for k, (y0, y1) in enumerate(hl))
    return f'<div class="abs doc" id="{cid}-d" style="top:{top}px"><img src="assets/{img}.png">{boxes}</div>'
hlin = lambda sel, t: f'tl.fromTo("{sel}",{{opacity:0,scale:1.15}},{{opacity:1,scale:1,duration:.25,ease:"power3.out"}},{t:.2f});\n'
S = {}
o = 0.0
S["s1"] = ("#120A0A", f'''  <div class="abs hd" id="s1-t" style="top:300px">3 BOLLETTE VERE<em>una di queste forse ce l'hai anche tu</em></div>
  <div class="abs" id="s1-c" style="left:60px;top:560px;width:960px;height:420px">
    <div class="abs card" id="s1-c0" style="left:0;top:0"><i></i><i></i><i></i><b>1</b></div>
    <div class="abs card" id="s1-c1" style="left:330px;top:0"><i></i><i></i><i></i><b>2</b></div>
    <div class="abs card" id="s1-c2" style="left:660px;top:0;background:{YEL}"><i></i><i></i><b style="color:#111;font-size:64px;margin-top:20px">794 €</b><i></i></div></div>
  <div class="abs lab" id="s1-p" style="top:1020px;color:{CORAL}">LA PEGGIORE?</div>
  <div class="abs stamp" id="s1-st" style="left:250px;top:1120px;font-size:56px">LA VEDI ALLA FINE 👀</div>''',
  upin("#s1-t", 0.05) + "".join(f'tl.fromTo("#s1-c{k}",{{y:500,rotation:{[-8, 4, 10][k]},opacity:0}},{{y:0,rotation:{[-4, 0, 4][k]},opacity:1,duration:.35,ease:"back.out(1.4)"}},{0.3 + k * .15:.2f});' for k in range(3))
  + "\n" + pop("#s1-p", 1.6) + 'tl.to("#s1-c2",{keyframes:[{scale:1.12,rotation:-6,duration:.12},{rotation:6,duration:.08},{rotation:-5,duration:.08},{rotation:4,duration:.08},{scale:1,rotation:4,duration:.2}]},2.05);\n' + pop("#s1-st", 2.6))
S["s2"] = ("#0D1F12", f'''  <div class="abs tag">BOLLETTA 1/3</div>
  {doc("s2", "b2_tabella", 280, [(32, 47), (112, 215), (331, 347)])}
  <div class="abs bar" id="s2-b1" style="top:930px"><i style="background:{GREEN};width:31.6%"></i><span>⚡ energia 18,64 €</span></div>
  <div class="abs bar" id="s2-b2" style="top:1040px"><i style="background:{RED};width:100%"></i><span>totale 59,00 €</span></div>
  <div class="abs lab" id="s2-q" style="top:1160px;color:{YEL}">💡 quota fissa e oneri: anche a luce spenta</div>
  <div class="abs hd" id="s2-l" style="top:1260px;font-size:54px;opacity:0">…ed è la più leggera</div>''',
  upin("#s2-d", 0.05) + hlin("#s2-h0", 2.6) + upin("#s2-b1", 2.6) + 'tl.fromTo("#s2-b1 i",{scaleX:0},{scaleX:1,duration:.5,ease:"power2.out"},2.7);'
  + hlin("#s2-h2", 3.45) + upin("#s2-b2", 3.45) + 'tl.fromTo("#s2-b2 i",{scaleX:0},{scaleX:1,duration:.6,ease:"power2.out"},3.55);'
  + hlin("#s2-h1", 5.4) + pop("#s2-q", 6.9) + 'tl.fromTo("#s2-l",{opacity:0,y:30},{opacity:1,y:0,duration:.3},7.6);\n')
S["s3"] = ("#1C0B0B", f'''  <div class="abs tag">BOLLETTA 2/3</div>
  {doc("s3", "b3_offerta", 300, [(44, 60), (108, 140), (142, 161)])}
  <div class="abs big" id="s3-y" style="top:620px;font-size:170px"><span id="s3-yv">2021</span></div>
  <div class="abs lab" id="s3-m" style="top:800px;color:{CORAL}">mai più guardato</div>
  {doc("s3b", "b3_tabella", 900, [(337, 356)])}
  <div class="abs hd" id="s3-n" style="top:1290px;font-size:56px;opacity:0">Ma la peggiore…<em>è la prossima</em></div>''',
  upin("#s3-d", 0.05) + hlin("#s3-h0", 0.7) + hlin("#s3-h1", 1.6) + pop("#s3-y", 1.7)
  + '(function(){const el=document.querySelector("#s3-yv");const o={v:2021};tl.to(o,{v:2026,duration:1.2,ease:"none",onUpdate:()=>{el.textContent=Math.round(o.v);}},2.2);})();\n'
  + upin("#s3-m", 2.6) + upin("#s3b-d", 3.1) + hlin("#s3b-h0", 3.3) + 'tl.to(["#s3-y","#s3-m"],{opacity:0,duration:.2},5.1);tl.fromTo("#s3-n",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},5.2);\n')
S["s4"] = ("#0B1626", f'''  <div class="abs tag">BOLLETTA 3/3</div>
  <div class="abs doc" id="s4-i" style="top:260px;left:{W//2-360}px;width:720px"><img src="assets/b1_importo.png"></div>
  <div class="abs big" id="s4-n" style="top:700px;font-size:170px"><span id="s4-v">0</span> €</div>
  {doc("s4", "b1_tabella", 640, [(52, 74), (277, 294)])}
  <div class="abs stamp" id="s4-st" style="left:120px;top:1000px">TUTTI STIMATI</div>
  <div class="abs lab" id="s4-c" style="top:1150px;color:{CORAL}">nessuno ha letto il contatore</div>
  <div class="abs lab" id="s4-p" style="top:1240px;color:{YEL}">prezzo VARIABILE: 2,15 €/m³</div>''',
  upin("#s4-i", 0.1) + pop("#s4-n", 0.4) + '(function(){const el=document.querySelector("#s4-v");const o={v:0};tl.to(o,{v:794,duration:1.0,ease:"power2.out",onUpdate:()=>{el.textContent=Math.round(o.v);}},0.5);})();\n'
  + 'tl.to("#s4-n",{opacity:0,duration:.2},3.0);' + upin("#s4-d", 3.1) + hlin("#s4-h0", 3.3) + pop("#s4-st", 4.7) + upin("#s4-c", 5.6) + pop("#s4-p", 6.8) + hlin("#s4-h1", 7.4))
S["s5"] = ("#1A0F05", f'''  <div class="abs shop" id="s5-s"><img src="assets/negozio.jpg" style="filter:blur(22px) brightness(.8)"><div class="abs" style="inset:0;text-align:center;font:900 300px/560px Inter;color:#fff">?</div></div>
  <div class="abs chk" id="s5-c0" style="top:950px"><span>✓</span>Ti spiegano prima quanto pagherai davvero</div>
  <div class="abs chk" id="s5-c1" style="top:1090px"><span>✓</span>Vedi quota fissa e oneri prima di firmare</div>
  <div class="abs pill" id="s5-a" style="top:1240px;background:{YEL};color:#111">Aspetta… prima le offerte 👇</div>''',
  'tl.fromTo("#s5-s img",{scale:1.2},{scale:1,duration:9,ease:"none"},0);' + upin("#s5-s", 0.05)
  + 'tl.fromTo("#s5-c0",{x:-900},{x:0,duration:.35,ease:"back.out(1.4)"},1.1);tl.fromTo("#s5-c1",{x:900},{x:0,duration:.35,ease:"back.out(1.4)"},3.2);\n'
  + pop("#s5-a", 5.6))
# v4: tutte a prezzo fisso. In alto le 2 che scadono lunedi, sotto le 4 entro martedi.
OFF = [("l1", "#FFE680", "LUCE", "0,154 €", "/kWh", "quota fissa 12 €/mese", 50, 400, 1),
       ("g0", "#A8E1FF", "GAS", "0,56 €", "/m³", "quota fissa 12 €/mese", 560, 400, 1),
       ("l0", "#FFE680", "LUCE", "0,153 €", "/kWh", "quota fissa 12 €/mese", 50, 800, 0),
       ("l2", "#FFE680", "LUCE", "0,179 €", "/kWh", "quota fissa 7 €/mese", 50, 1030, 0),
       ("g1", "#A8E1FF", "GAS", "0,676 €", "/m³", "quota fissa 10 €/mese", 560, 800, 0),
       ("g2", "#A8E1FF", "GAS", "0,69 €", "/m³", "quota fissa 7 €/mese", 560, 1030, 0)]
OFT = dict(l1=T6[0], g0=T6[1], l0=T6[2], l2=T6[3], g1=T6[4], g2=T6[5])
ofh = "".join((f'<div class="abs of hot" id="s6-{i}" style="left:{x}px;top:{y}px;background:{bg}"><small>{lab}</small><b>{p}<span style="font-size:36px">{u}</span></b><em>{q}</em><div class="seal">SCADE LUNEDÌ</div></div>' if hot else
               f'<div class="abs of sm" id="s6-{i}" style="left:{x}px;top:{y}px;background:{bg}"><small>{lab}</small><b>{p}<span style="font-size:30px">{u}</span></b><em>{q}</em></div>')
              for i, bg, lab, p, u, q, x, y, hot in OFF)
S["s6"] = ("#140B2E", f'''  <div class="abs tag" id="s6-t" style="width:700px;left:{W//2-350}px;background:{GREEN};top:215px">🔒 TUTTE A PREZZO FISSO</div>
  <div class="abs lab" id="s6-h1" style="top:318px;color:{RED};font-size:52px">⏰ SCADONO LUNEDÌ</div>
  <div class="abs lab" id="s6-h2" style="top:725px;color:#fff;font-size:46px">⏳ Le altre: entro martedì 22</div>
  {ofh}
  <div class="abs note" style="top:1290px">Condizioni complete in negozio</div>''',
  pop("#s6-t", 0.1) + pop("#s6-h1", T6[0] - 1.2) + "".join(pop(f"#s6-{i}", OFT[i]) for i, *_ in OFF) + pop("#s6-h2", T6[2] - 1.1)
  + 'tl.to(".hot",{scale:1.05,duration:.35,yoyo:true,repeat:5,ease:"sine.inOut"},%.2f);\n' % (T6[1] + 0.5))
# 6 carte in 2 colonne x 3 righe: correggo posizioni (r = riga 0..2, c = colonna 0 luce / 1 gas)
S["s7"] = ("#0B2A22", f'''  <div class="abs fam" id="s7-f">👨‍👩‍👦</div>
  <div class="abs lab" id="s7-t" style="top:620px">Famiglia di 3 persone</div>
  <div class="abs big" id="s7-n" style="top:740px;font-size:170px">≈ <span id="s7-v">0</span> €</div>
  <div class="abs lab" id="s7-a" style="top:930px;color:{YEL}">in meno all'anno</div>
  <div class="abs stamp" id="s7-st" style="left:330px;top:950px;background:{RED};color:#fff;border:6px solid #fff">RISPARMIO ANNUO!</div>
  <div class="abs note" style="top:1100px">Stima su consumi medi di una famiglia di 3 persone, confronto della spesa di vendita con le bollette mostrate. Il risparmio dipende dai consumi.</div>''',
  pop("#s7-f", 0.05) + upin("#s7-t", 0.3) + pop("#s7-n", 2.8) + pop("#s7-st", 3.4)
  + '(function(){const el=document.querySelector("#s7-v");const o={v:0};tl.to(o,{v:700,duration:1.0,ease:"power2.out",onUpdate:()=>{el.textContent=Math.round(o.v);}},2.6);})();\n'
  + upin("#s7-a", 3.3))
days = [("LUN", 21, "go"), ("MAR", 22, "go")] + [("DIC", d, "x") for d in range(23, 32)] + [("GEN", d, "x") for d in (1, 2, 3)]
calh = "".join(f'<div class="day {"go" if k == "go" else ""}" id="s8-d{n}"><small>{m}</small>{d}{"<div class=x id=s8-x" + str(n) + ">✕</div>" if k == "x" else ""}</div>' for n, (m, d, k) in enumerate(days))
S["s8"] = ("#2A0E12", f'''  <div class="abs hd" id="s8-h" style="top:230px">ULTIMI 2 GIORNI<em>martedì 22 è l'ultimo giorno</em></div>
  <div class="abs cal" id="s8-c">{calh}</div>
  <div class="abs pill" id="s8-p" style="top:780px;background:{RED}">CHIUSO PER FERIE fino al 3 gennaio</div>
  <div class="abs pill" id="s8-o" style="top:920px;background:#fff;color:#111">⚡ 0,154 e 🔥 0,56: scadono LUNEDÌ</div>
  <div class="abs pill" id="s8-g" style="top:1060px;background:{GREEN}">Lunedì o martedì · porta la bolletta</div>
  <div class="abs pill" id="s8-f" style="top:1200px;background:{YEL};color:#111">Controllo GRATIS ✓</div>''',
  upin("#s8-h", 0.05) + upin("#s8-c", 0.2) + 'tl.fromTo(["#s8-d0","#s8-d1"],{scale:1},{scale:1.15,duration:.25,yoyo:true,repeat:3},0.7);\n'
  + "".join(f'tl.set("#s8-x{n}",{{scaleX:0}},0);tl.to("#s8-x{n}",{{scaleX:1,duration:.15}},{2.9 + (n - 2) * .08:.2f});' for n in range(2, len(days)))
  + "\n" + pop("#s8-p", 3.1) + pop("#s8-o", 4.9) + pop("#s8-g", 8.5) + pop("#s8-f", 11.3))
S["s9"] = ("#0E2A1C", f'''  <div class="abs shop" id="s9-s" style="top:250px;height:470px"><img src="assets/negozio.jpg"></div>
  <div class="abs logo" id="s9-l" style="top:650px;left:{W//2-260}px;width:520px;padding:16px"><img src="assets/logo.png"></div>
  <div class="abs pill" id="s9-a" style="top:830px;background:#fff;color:#111">📍 Via Garibaldi 86 · di fronte a Franza</div>
  <div class="abs pill" id="s9-w" style="top:960px;background:{WA}">💬 WhatsApp 329 418 8563</div>
  <div class="abs pill" id="s9-u" style="top:1090px;background:{RED}">⏳ Offerte entro martedì 22</div>
  <div class="abs hd" id="s9-m" style="top:1230px;font-size:50px">Mandalo a chi ha appena ricevuto<em>una bolletta che non capisce</em></div>''',
  'tl.fromTo("#s9-s img",{scale:1.2},{scale:1,duration:7,ease:"none"},0);' + upin("#s9-s", 0.05) + pop("#s9-l", 0.3) + upin("#s9-a", 1.5) + pop("#s9-w", 2.4) + pop("#s9-u", 3.0) + upin("#s9-m", 3.7))

# offerte: griglia 3 righe x 2 colonne (luce a sinistra, gas a destra)
grid = {"l0": (0, 0), "l1": (0, 1), "l2": (0, 2), "g0": (1, 0), "g1": (1, 1), "g2": (1, 2)}
body = S["s6"][1]
for i, (c, r) in grid.items():
    for rr in range(2):
        for cc in range(3):
            body = body.replace(f'id="s6-{i}" style="left:{50 + cc * 510}px;top:{330 + rr * 340}px', f'id="s6-{i}" style="left:{50 + c * 510}px;top:{300 + r * 340}px')
S["s6"] = (S["s6"][0], body, S["s6"][2])

hosts = []
for cid, a, b in SC:
    bg, bd, js = S[cid]
    open(f"compositions/{cid}.html", "w").write(comp(cid, bd, js, bg))
    hosts.append(f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{a:.2f}" '
                 f'data-duration="{b - a:.2f}" data-track-index="2" data-width="{W}" data-height="{H}"></div>')
sub_html = "\n".join(f'      <div id="sb{k}" class="clip sub" data-start="{a:.2f}" data-duration="{d:.2f}" data-track-index="8">{t}</div>' for k, (a, d, t) in enumerate(subs))
sub_js = "\n".join(f'tl.fromTo("#sb{k}",{{scale:.85,opacity:0}},{{scale:1,opacity:1,duration:.1,ease:"power2.out"}},{a:.2f});' for k, (a, d, t) in enumerate(subs))
idx = f'''<!doctype html>
<html lang="it">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: 'Playfair Display Italic'; src: url('assets/fonts/PlayfairDisplay-Italic.ttf'); font-style: italic; font-weight: 400 900; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ margin:0; width:{W}px; height:{H}px; overflow:hidden; background:#000; }}
      #root {{ width:100%; height:100%; position:relative; overflow:hidden; font-family:Inter,sans-serif; }}
      .sub {{ position:absolute; left:40px; top:1500px; width:{W - 80}px; text-align:center; font:800 60px Inter; color:#fff; letter-spacing:-.01em;
              text-shadow:0 0 3px #000, 0 0 3px #000, 0 4px 16px rgba(0,0,0,.8); }}
      .sub .k {{ color:{YEL}; }}
      .wm {{ position:absolute; right:40px; top:60px; width:190px; padding:8px 12px; background:#fff; border-radius:14px; }} .wm img {{ display:block; width:100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
{chr(10).join(hosts)}
{sub_html}
      <div id="wm" class="clip wm" data-start="0" data-duration="69.9" data-track-index="9"><img src="assets/logo.png" alt="Risparmia Facile"></div>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {sub_js}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open("index.html", "w").write(idx)
cues = [dict(t=a, n="whoosh", v=.5) for _, a, _ in SC[1:]] + [
    dict(t=0.3, n="pop", v=.3), dict(t=0.45, n="pop", v=.3), dict(t=0.6, n="pop", v=.3), dict(t=2.05, n="ding", v=.55), dict(t=3.6, n="stamp", v=.4),
    dict(t=8.4, n="click", v=.4), dict(t=9.2, n="impact", v=.45), dict(t=11.2, n="click", v=.4), dict(t=13.4, n="notif", v=.3),
    dict(t=16.1, n="impact", v=.4), dict(t=16.6, n="tics", v=.35), dict(t=17.6, n="click", v=.4), dict(t=19.6, n="riser", v=.35),
    dict(t=22.4, n="counter", v=.4), dict(t=22.9, n="impact", v=.5), dict(t=26.6, n="stamp", v=.45), dict(t=28.7, n="impact", v=.4),
    dict(t=32.3, n="pop", v=.35), dict(t=34.4, n="pop", v=.35), dict(t=36.8, n="notif", v=.35)] + \
    [dict(t=38.9 + t, n="pop", v=.35, k=1) for t in T6] + [dict(t=38.9 + 3.2, n="stamp", v=.35, k=1), dict(t=38.9 + 8.7, n="whoosh", v=.3, k=1),
    dict(t=52.6, n="counter", v=.4), dict(t=53.2, n="chime", v=.45), dict(t=55.5, n="impact", v=.4), dict(t=57.2, n="tics", v=.35),
    dict(t=59.2, n="notif", v=.35), dict(t=62.8, n="pop", v=.35), dict(t=65.6, n="ding", v=.4), dict(t=66.4, n="chime", v=.45), dict(t=67.7, n="pop", v=.35)]
def _m(t):
    return t if t < 2.1 else t - 1.0 if t < 5.7 else t - 1.1 if t < 50 else t + 3.69
cues = [c if (c["n"] == "whoosh" and c["v"] == .5) or c.get("k") else dict(c, t=round(_m(c["t"]), 2)) for c in cues]
json.dump(dict(total=TOTAL, cues=cues, svolta=30.1), open("sfx.json", "w"), indent=1)
print("sottotitoli", len(subs), "durata", TOTAL)
