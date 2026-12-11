#!/usr/bin/env python3
"""Reel con la faccia "La storia di Simone" (preset grezzi-parlati) -> index.html + compositions/*.html
Faccia = taglio.mp4 (da taglio.py). Scene a tutto schermo = compositions/fN.html. Sottotitoli da taglio.words.json."""
import json, html
W, H = 1080, 1920
YEL, CORAL, RED, GREEN, GOLD = "#FFD21F", "#E8453C", "#E3262F", "#1FA34A", "#FFC23B"
words = json.load(open("taglio.words.json"))
cuts = json.load(open("taglio.cuts.json"))
VID = 68.07
TOTAL = 70.2
esc = lambda s: html.escape(s, quote=True)

# ---------------------------------------------------------------- sottotitoli
FIX = {"difidenza,": "diffidenza,", "molte": "molti", "correaggio": "coraggio", "paravano": "pagava", "ratuito": "gratuito",
       "offrette": "offerte", "sim": "SIM", "sim,": "SIM,", "crè": "Credipass", "facile,": "Facile,",
       "'Ivogno.": "a Livorno.", "venuto": "è venuto"}
toks = []
for i, w in enumerate(words):
    t = w["w"]
    if t in ("di", "passa") and i > 0 and words[i - 1]["w"] in ("crè", "di") and (t == "di" and words[i - 1]["w"] == "crè" or t == "passa"):
        continue
    if t == "Mi" and words[i + 1]["w"] == "è" and words[i + 2]["w"] == "andato":
        toks.append(dict(w="siamo", s=w["s"], e=w["e"])); continue
    if t in ("è", "andato") and i >= 1 and (words[i - 1]["w"] == "Mi" or (t == "andato" and words[i - 2]["w"] == "Mi")):
        if t == "andato": toks.append(dict(w="andati", s=w["s"], e=w["e"]))
        continue
    if t == "in" and words[i + 1]["w"].startswith("sacco"): t = "un"
    if t == "aveva" and words[i - 2]["w"] == "non": t = "avevano"
    if t == "su" and words[i + 1]["w"] == "prezzo" and words[i + 2]["w"].startswith("soddisf"): t = "super"
    if t == "prezzo" and words[i - 1]["w"] == "su": continue
    if t == "risparmiato" and i + 1 < len(words) and words[i + 1]["w"].startswith("facile"): t = "Risparmia"
    t = FIX.get(t, t)
    if t.startswith("'") and toks and t != "a Livorno.":
        toks[-1]["w"] += t; toks[-1]["e"] = w["e"]; continue
    toks.append(dict(w=t, s=w["s"], e=w["e"]))
PROPER = {"Simone", "Franza", "Garibaldi", "Credipass", "Risparmia", "Facile", "Livorno", "SIM"}
KEY = {"496", "euro", "bollette", "diffidenza", "Simone", "pubblicità", "coraggio", "sacco", "gratuito", "errore", "credito", "rimborso",
       "fisso", "conveniente", "SIM", "indesiderate", "prezzo", "aumentato", "disattivate", "super", "soddisfatto", "impegno",
       "Franza", "Garibaldi", "86", "Risparmia", "Facile", "Livorno", "passate", "compagnia", "applicazione"}
core = lambda t: t.strip(".,!?«»:;'").split("'")[-1]

# finestre in cui c'è un titolo grande o una scena con testo proprio: niente sottotitoli
TITLES = [  # (start, end, riga1, riga2, colore riga2)
    (3.55, 6.2, "BOLLETTE", "quanta diffidenza", YEL),
    (9.7, 11.0, "LA STORIA", "di Simone", CORAL),
    (38.6, 40.9, "GIÀ CHE", "c'eravamo…", YEL),
    (46.3, 47.6, "NON ERA UN AUMENTO", "erano offerte attivate", CORAL),
    (53.2, 55.05, "È USCITO", "super soddisfatto", CORAL),
    (57.6, 59.7, "CONTROLLO GRATUITO", "senza impegno", YEL),
]
NOSUB = [(0, 3.35)] + [(a, b) for a, b, *_ in TITLES] + [(67.9, TOTAL)]
chunks, cur = [], []
for k, t in enumerate(toks):
    cur.append(t)
    end_punct = t["w"][-1] in ".,?!:"
    if len(cur) == 2 or end_punct or len(t["w"]) > 9:
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
subs = []
for j, c in enumerate(chunks):
    a = c[0]["s"]; b = chunks[j + 1][0]["s"] if j + 1 < len(chunks) else c[-1]["e"] + .4
    b = min(b, c[-1]["e"] + .6)
    if any(x <= a + .05 < y for x, y in NOSUB): continue
    for x, y in NOSUB:
        if a < x < b: b = x
    parts = []
    for t in c:
        w = t["w"]; disp = w if core(w) in PROPER else w.lower()
        col = YEL if core(w) in KEY or core(w).lower() in KEY else None
        parts.append(f'<span{f" style=\"color:{col}\"" if col else ""}>{esc(disp)}</span>')
    subs.append((round(a, 2), round(b - a, 2), " ".join(parts)))

# ---------------------------------------------------------------- zoom della faccia a ogni taglio
FS = [  # scene a tutto schermo: (id, start, end)
    ("f1", 11.0, 15.6), ("f2", 20.0, 26.1), ("f3", 33.2, 37.35), ("f4", 40.93, 44.18), ("f5", 47.6, 52.93), ("f6", 59.75, 63.35), ("f7", 67.9, TOTAL)]
zoom_js, z = [], 0
zoom_js.append('tl.set("#facewrap",{scale:1.28},0);tl.to("#facewrap",{scale:1.18,duration:3.3,ease:"none"},0);')
for c in [0] + cuts[:-1]:
    if c < 3.3: continue
    z += 1
    sc = [1.0, 1.16, 1.06, 1.22][z % 4]
    zoom_js.append(f'tl.set("#facewrap",{{scale:{sc},x:{[0, -20, 15, -10][z % 4]}}},{c:.2f});')
# punch-in rapidi sulle frasi forti
for t0 in (44.18, 53.0):
    zoom_js.append(f'tl.fromTo("#facewrap",{{scale:1.08}},{{scale:1.3,duration:.25,ease:"power3.out"}},{t0:.2f});')

# ---------------------------------------------------------------- overlay sopra la faccia
ov_html, ov_js = [], []
def ov(id_, a, b, inner, cls="ov"):
    ov_html.append(f'      <div id="{id_}" class="clip {cls}" data-start="{a:.2f}" data-duration="{b - a:.2f}" data-track-index="6">{inner}</div>')
# hook: contatore 496
ov("hk", 0, 3.35, '<div class="hk-n"><span id="hkn">496</span> €</div><div class="hk-l">in meno all\'anno</div>')
ov_js.append('tl.fromTo("#hk .hk-n",{scale:.3,opacity:0},{scale:1,opacity:1,duration:.35,ease:"back.out(2)"},0.05);')
ov_js.append('(function(){const el=document.querySelector("#hkn");const o={v:0};el.textContent="0";tl.to(o,{v:496,duration:1.4,ease:"power2.out",onUpdate:()=>{el.textContent=Math.round(o.v);}},0.1);})();')
ov_js.append('tl.fromTo("#hk .hk-l",{opacity:0,y:20},{opacity:1,y:0,duration:.4},1.2);')
# titoli a due righe
for k, (a, b, r1, r2, col) in enumerate(TITLES):
    ov(f"tt{k}", a, b, f'<div class="t1"{' style="font-size:68px"' if len(r1) > 12 else ""}>{esc(r1)}</div><div class="t2" style="color:{col}">{esc(r2)}</div>', "ov title")
    ov_js.append(f'tl.fromTo("#tt{k}",{{scale:.3,opacity:0}},{{keyframes:[{{scale:1.12,opacity:1,duration:.16}},{{scale:1,duration:.12}}]}},{a:.2f});')
# bollette che si impilano (15.6-20)
ov("bills", 15.8, 20.0, "".join(f'<div class="bl" id="bl{k}"><b>BOLLETTA</b><i></i><i></i><em>{"€" * (k + 1)}</em></div>' for k in range(3)), "ov billsov\" data-layout-allow-occlusion=\"true")
for k in range(3):
    ov_js.append(f'tl.fromTo("#bl{k}",{{y:-300,opacity:0,rotation:{[-8, 6, -3][k]}}},{{y:0,opacity:1,duration:.35,ease:"bounce.out"}},{16.0 + k * .55:.2f});')
# tre spunte + moneta rimborso (26.1-33.2)
for k, (a, txt) in enumerate([(26.4, "Vecchia compagnia contattata"), (28.8, "Problema risolto"), (30.2, "Credito ottenuto")]):
    ov(f"ck{k}", a, 33.2, f'<span>✓</span>{esc(txt)}', "ov chk")
    ov_html[-1] = ov_html[-1].replace('class="clip ov chk"', f'class="clip ov chk" style="top:{560 + k * 110}px"')
    ov_js.append(f'tl.fromTo("#ck{k}",{{x:-500,opacity:0}},{{x:0,opacity:1,duration:.35,ease:"back.out(1.6)"}},{a:.2f});')
ov("coin", 31.5, 33.2, '<div class="coin">€</div><div class="coinl">RIMBORSO</div>', "ov coinov")
ov_js.append('tl.fromTo("#coin",{scale:0,rotationY:0},{scale:1,rotationY:360,duration:.6,ease:"back.out(1.8)"},31.5);')
# bolla commento (44.2-46.3)
ov("bub", 44.4, 46.3, '<div class="bh"><b>☺</b> Il solito commento</div><div class="bt">«Mi hanno <u>aumentato il prezzo</u>»</div>', "ov bubble")
ov_js.append('tl.fromTo("#bub",{y:40,opacity:0,scale:.9},{y:0,opacity:1,scale:1,duration:.35,ease:"back.out(1.8)"},44.4);')
# firma: logo + whatsapp (63.35-67.9)
ov("sig", 63.4, 67.9, '<div class="slogo"><img src="assets/logo.png" alt="Risparmia Facile"></div><div id="wa" class="swa">WhatsApp 329 418 8563</div>', "ov sigov")
ov_js.append('tl.fromTo("#sig .slogo",{y:-60,opacity:0},{y:0,opacity:1,duration:.45,ease:"back.out(1.6)"},63.4);')
ov_js.append('tl.fromTo("#wa",{scale:0},{scale:1,duration:.4,ease:"back.out(2.4)"},65.6);')

# ---------------------------------------------------------------- scene a tutto schermo
def comp(cid, dur, body, js, bg):
    return f'''<template>
  <style>
    #root {{ position:absolute; inset:0; overflow:hidden; background:{bg}; font-family:Inter,sans-serif; color:#fff; }}
    .abs {{ position:absolute; }}
    {CSS_FS}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
{body}
  <div id="{cid}-fl" class="abs" style="inset:0;background:#FFB13B"></div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#{cid}-fl",{{opacity:.55}},{{opacity:0,duration:.3,ease:"power2.out"}},0);
{js}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
'''
CSS_FS = f'''
    .phone {{ left:{W//2-230}px; top:330px; width:460px; height:860px; border-radius:60px; border:16px solid #2A2D31; background:#0E1013; overflow:hidden; }}
    .feed {{ position:absolute; left:0; top:0; width:100%; }}
    .post {{ height:830px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:20px; border-bottom:2px solid #222; }}
    .post.ad {{ background:linear-gradient(160deg,#1E3D8F,#0C1A3F); }} .post.ad img {{ width:340px; background:#fff; padding:14px; border-radius:16px; }}
    .post.ad b {{ font:900 40px Inter; color:{YEL}; }} .post.x {{ background:#1A1A1A; }} .post.x i {{ width:300px; height:300px; border-radius:30px; background:#2A2A2A; }}
    .eye {{ left:{W//2+170}px; top:360px; padding:14px 24px; border-radius:30px; background:#fff; color:#111; font:900 44px Inter; }}
    .shopimg {{ left:{W//2-380}px; top:360px; width:760px; height:900px; border-radius:30px; overflow:hidden; border:6px solid #fff; }}
    .shopimg img {{ width:100%; height:100%; object-fit:cover; object-position:50% 25%; }}
    .walker {{ left:-200px; top:1000px; }}
    .arch {{ left:{W//2-400}px; top:380px; width:800px; height:760px; }}
    .sheet {{ position:absolute; width:300px; height:380px; border-radius:16px; background:#F4F1EA; color:#222; padding:26px; box-shadow:0 16px 40px rgba(0,0,0,.5); }}
    .sheet b {{ display:block; font:900 26px Inter; }} .sheet small {{ display:block; font:700 22px Inter; color:#888; margin-top:4px; }}
    .sheet i {{ display:block; height:12px; margin:14px 0; background:#D8D3C8; border-radius:6px; }}
    .sheet .err {{ background:#D8D3C8; height:16px; }}
    .lens {{ left:0; top:0; width:220px; height:220px; border-radius:50%; border:16px solid #EDEDED; background:rgba(255,255,255,.12); box-shadow:0 12px 40px rgba(0,0,0,.5); }}
    .ring {{ left:0; top:0; width:330px; height:90px; border:8px solid {RED}; border-radius:50%; }}
    .errl {{ left:{W//2-300}px; top:1180px; width:600px; text-align:center; font:italic 700 80px 'Playfair Display Italic',serif; color:{CORAL}; }}
    .card {{ left:{W//2-330}px; top:420px; width:660px; height:420px; border-radius:34px; padding:40px; }}
    .card.old {{ background:#3A3A3A; }} .card.new {{ background:#fff; color:#111; }}
    .card small {{ display:block; font:800 32px Inter; opacity:.7; }} .card b {{ display:block; font:900 80px Inter; margin-top:20px; }}
    .card em {{ display:block; font:italic 600 46px 'Playfair Display Italic',serif; color:{GREEN}; margin-top:16px; }}
    .lock {{ right:40px; bottom:30px; font-size:90px; }}
    .save {{ left:{W//2-380}px; top:930px; width:760px; text-align:center; font:900 150px Inter; color:{YEL}; letter-spacing:-.03em; }}
    .save small {{ display:block; font:italic 600 54px 'Playfair Display Italic',serif; color:#fff; letter-spacing:0; }}
    .app {{ left:{W//2-260}px; top:330px; width:520px; height:900px; border-radius:60px; border:16px solid #2A2D31; background:#F2F3F5; color:#111; padding:60px 34px; }}
    .app h4 {{ font:900 44px Inter; }} .app h5 {{ font:700 28px Inter; color:#777; margin-top:6px; }}
    .tg {{ display:flex; align-items:center; justify-content:space-between; margin-top:40px; padding:26px; border-radius:24px; background:#fff; font:800 32px Inter; }}
    .sw {{ position:relative; width:110px; height:62px; border-radius:31px; background:{RED}; }}
    .sw i {{ position:absolute; top:6px; left:6px; transform:translateX(48px); width:50px; height:50px; border-radius:50%; background:#fff; }}
    .okp {{ margin-top:50px; padding:24px; border-radius:24px; background:{GREEN}; color:#fff; font:900 36px Inter; text-align:center; opacity:0; }}
    .pin {{ left:{W//2-400}px; top:1000px; width:800px; padding:28px; border-radius:30px; background:#fff; color:#111; text-align:center; }}
    .pin b {{ display:block; font:900 52px Inter; }} .pin span {{ display:block; font:700 34px Inter; color:#555; margin-top:8px; }}
    .endlogo {{ left:{W//2-420}px; top:560px; width:840px; padding:36px; border-radius:30px; background:#fff; }} .endlogo img {{ width:100%; display:block; }}
    .endwa {{ left:{W//2-400}px; top:900px; width:800px; text-align:center; padding:26px; border-radius:70px; background:#25D366; font:900 54px Inter; }}
    .endt {{ left:0; top:1080px; width:{W}px; text-align:center; font:italic 600 54px 'Playfair Display Italic',serif; color:{YEL}; }}
'''
MAN = ('<svg class="abs walker" id="{c}-man" viewBox="0 0 120 200" width="150" height="250"><g stroke="#fff" stroke-width="9" stroke-linecap="round" fill="none">'
       '<circle cx="60" cy="26" r="18" fill="#FFC23B" stroke="none"/><line x1="60" y1="46" x2="60" y2="112"/>'
       '<g id="{c}-a1"><line x1="60" y1="58" x2="60" y2="104"/></g><g id="{c}-a2"><line x1="60" y1="58" x2="60" y2="104"/></g>'
       '<g id="{c}-l1"><line x1="60" y1="112" x2="60" y2="186"/></g><g id="{c}-l2"><line x1="60" y1="112" x2="60" y2="186"/></g></g></svg>')
def walk_js(c, t0, d):
    st = max(int(d / .36), 1); js = ""
    for part, a0 in ((f"{c}-l1", 28), (f"{c}-l2", -28), (f"{c}-a1", -30), (f"{c}-a2", 30)):
        oy = 112 if "-l" in part else 58
        js += f'tl.fromTo("#{part}",{{rotation:{a0},svgOrigin:"60 {oy}"}},{{rotation:{-a0},svgOrigin:"60 {oy}",duration:.36,ease:"sine.inOut",yoyo:true,repeat:{st - 1}}},{t0});\n'
    return js

SCN = {}
# f1 pubblicità vista più volte + si fa coraggio ed entra (11.0-15.6)
feed = "".join('<div class="post ad"><img src="assets/logo.png"><b>Controllo bollette gratuito</b></div>' if k % 2 == 0 else '<div class="post x"><i></i></div>' for k in range(6))
SCN["f1"] = ('#0B0716', f'''  <div class="abs phone" id="f1-ph"><div class="feed" id="f1-feed">{feed}</div></div>
  <div class="abs eye" id="f1-eye">👀 <span id="f1-n">1</span>ª volta</div>
  <div class="abs shopimg" id="f1-shop" style="opacity:0;height:780px"><img src="assets/negozio.jpg"></div>
  {MAN.format(c="f1")}''',
  'tl.fromTo("#f1-ph",{y:80,opacity:0},{y:0,opacity:1,duration:.35},0.05);\n'
  'tl.to("#f1-feed",{y:-830,duration:.35,ease:"power2.inOut"},0.7);tl.to("#f1-feed",{y:-1660,duration:.35,ease:"power2.inOut"},1.3);'
  'tl.to("#f1-feed",{y:-2490,duration:.35,ease:"power2.inOut"},1.9);tl.to("#f1-feed",{y:-3320,duration:.35,ease:"power2.inOut"},2.4);\n'
  'tl.fromTo("#f1-eye",{scale:0},{scale:1,duration:.3,ease:"back.out(2)"},0.3);'
  'tl.set("#f1-n",{textContent:"2"},1.65);tl.set("#f1-n",{textContent:"3"},2.75);'
  'tl.to(["#f1-ph","#f1-eye"],{opacity:0,y:-80,duration:.3},2.95);\n'
  'tl.to("#f1-shop",{opacity:1,duration:.35},3.0);\n'
  'tl.fromTo("#f1-man",{x:0},{x:620,duration:1.5,ease:"none"},3.05);\n' + walk_js("f1", 3.05, 1.5))
# f2 controllo delle bollette passate: lente, errore (20.0-26.1)
sheets = "".join(f'<div class="sheet" id="f2-s{k}" style="left:{(k % 3) * 250}px;top:{(k // 3) * 380}px;transform:rotate({[-4,3,-2,2,-3,4][k]}deg)"><b>BOLLETTA</b><small>{m} 2026</small><i></i><i></i>'
                 f'{"<i class=err id=f2-err></i>" if k == 4 else "<i></i>"}<i></i></div>' for k, m in enumerate(["Gen", "Mar", "Mag", "Lug", "Set", "Nov"]))
SCN["f2"] = ('#101418', f'''  <div class="abs arch" id="f2-ar">{sheets}<div class="abs lens" id="f2-l"></div><div class="abs ring" id="f2-r" style="opacity:0"></div></div>
  <div class="abs errl" id="f2-e" style="opacity:0">piccolo errore</div>''',
  ''.join(f'tl.fromTo("#f2-s{k}",{{y:-200,opacity:0}},{{y:0,opacity:1,duration:.3,ease:"back.out(1.4)"}},{.05 + k * .12:.2f});' for k in range(6)) + '\n'
  'tl.fromTo("#f2-l",{x:0,y:40},{keyframes:[{x:280,y:60,duration:.6},{x:540,y:60,duration:.6},{x:40,y:440,duration:.6},{x:300,y:450,duration:.6}],ease:"sine.inOut"},1.0);\n'
  'tl.set("#f2-r",{x:270,y:640},3.3);tl.to("#f2-r",{opacity:1,duration:.15},3.3);tl.to("#f2-err",{backgroundColor:"' + RED + '",duration:.2},3.3);\n'
  'tl.fromTo("#f2-e",{scale:.4,opacity:0},{scale:1,opacity:1,duration:.35,ease:"back.out(2)"},4.6);\n'
  'tl.to("#f2-ar",{keyframes:{x:[0,-10,8,-5,0]},duration:.3},4.7);')
# f3 cambio: vecchia offerta -> prezzo fisso, -496 (33.2-37.35)
SCN["f3"] = ('#06191B', f'''  <div class="abs card old" id="f3-o"><small>Vecchia offerta</small><b>Prezzo variabile</b></div>
  <div class="abs card new" id="f3-n"><small>Nuova offerta</small><b>PREZZO FISSO</b><em>e più conveniente</em><div class="abs lock" id="f3-lk">🔒</div></div>
  <div class="abs save" id="f3-s" style="opacity:0">−<span id="f3-v">0</span> €<small>all'anno</small></div>''',
  'tl.fromTo("#f3-o",{x:0,opacity:1},{x:-900,rotation:-12,opacity:0,duration:.5,ease:"power3.in"},0.6);\n'
  'tl.fromTo("#f3-n",{x:900,opacity:0},{x:0,opacity:1,duration:.5,ease:"back.out(1.4)"},0.9);\n'
  'tl.fromTo("#f3-lk",{scale:0,rotation:-30},{scale:1,rotation:0,duration:.35,ease:"back.out(2.5)"},1.6);\n'
  'tl.to("#f3-s",{opacity:1,duration:.2},2.4);(function(){const el=document.querySelector("#f3-v");const o={v:0};tl.to(o,{v:496,duration:1.0,ease:"power2.out",onUpdate:()=>{el.textContent=Math.round(o.v);}},2.4);})();')
# f4 app SIM con due offerte attive (40.93-44.18)
def app(cid, on):
    return (f'''  <div class="abs app" id="{cid}-a"><h4>La tua SIM</h4><h5>Offerte attive</h5>
    <div class="tg">Offerta indesiderata 1<div class="sw" id="{cid}-w1"><i></i></div></div>
    <div class="tg">Offerta indesiderata 2<div class="sw" id="{cid}-w2"><i></i></div></div>
    <div class="okp" id="{cid}-ok">✓ Vecchio prezzo ripristinato</div></div>''')
SCN["f4"] = ('#0B0716', app("f4", True),
  'tl.fromTo("#f4-a",{y:100,opacity:0},{y:0,opacity:1,duration:.4,ease:"power3.out"},0.05);\n'
  'tl.fromTo(["#f4-w1","#f4-w2"],{scale:1},{scale:1.15,duration:.2,yoyo:true,repeat:3,stagger:.3},1.1);')
SCN["f5"] = ('#0B0716', app("f5", False),
  'tl.set("#f5-a",{opacity:1},0);\n'
  f'tl.to("#f5-w1",{{backgroundColor:"#BBB",duration:.2}},1.9);tl.to("#f5-w1 i",{{x:0,duration:.2}},1.9);\n'
  f'tl.to("#f5-w2",{{backgroundColor:"#BBB",duration:.2}},2.4);tl.to("#f5-w2 i",{{x:0,duration:.2}},2.4);\n'
  'tl.fromTo("#f5-ok",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"back.out(1.8)"},3.2);')
# f6 dove siamo (59.75-63.35)
SCN["f6"] = ('#1A0F05', '''  <div class="abs shopimg" id="f6-s" style="height:640px"><img src="assets/negozio.jpg"></div>
  <div class="abs pin" id="f6-p"><b>📍 Via Garibaldi 86</b><span>di fronte a Franza · accanto a Credipass</span></div>''',
  'tl.fromTo("#f6-s img",{scale:1.2},{scale:1,duration:3.6,ease:"none"},0);tl.fromTo("#f6-s",{opacity:0},{opacity:1,duration:.3},0);\n'
  'tl.fromTo("#f6-p",{y:80,opacity:0},{y:0,opacity:1,duration:.4,ease:"back.out(1.6)"},0.3);')
# f7 cartello finale
SCN["f7"] = ('#06191B', '''  <div class="abs endlogo" id="f7-l"><img src="assets/logo.png"></div>
  <div class="abs endwa" id="f7-w">WhatsApp 329 418 8563</div>
  <div class="abs endt">luce · gas · telefonia a Livorno</div>''',
  'tl.fromTo("#f7-l",{scale:.7,opacity:0},{scale:1,opacity:1,duration:.4,ease:"back.out(1.6)"},0.05);\n'
  'tl.fromTo("#f7-w",{scale:0},{scale:1,duration:.4,ease:"back.out(2.4)"},0.4);')

hosts = []
for cid, a, b in FS:
    bg, body, js = SCN[cid]
    open(f"compositions/{cid}.html", "w").write(comp(cid, b - a, body, js, bg))
    hosts.append(f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{a:.2f}" '
                 f'data-duration="{b - a:.2f}" data-track-index="4" data-width="{W}" data-height="{H}"></div>')

sub_html = "\n".join(f'      <div id="sb{k}" class="clip sub" data-start="{a:.2f}" data-duration="{d:.2f}" data-track-index="8">{t}</div>'
                     for k, (a, d, t) in enumerate(subs))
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
      #facewrap {{ position:absolute; inset:0; transform-origin:50% 30%; }}
      #face {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; object-fit:cover; }}
      .ov {{ position:absolute; left:0; width:{W}px; text-align:center; color:#fff; }}
      #hk {{ top:980px; }} .hk-n {{ font:900 italic 230px Inter; letter-spacing:-.04em; color:{YEL}; text-shadow:0 10px 40px rgba(0,0,0,.6); line-height:1; }}
      .hk-l {{ display:inline-block; font:italic 700 74px 'Playfair Display Italic',serif; color:{CORAL}; background:rgba(255,255,255,.92); padding:0 26px 8px; border-radius:18px; }}
      .title {{ top:1040px; }} .t1 {{ font:900 italic 84px Inter; letter-spacing:-.02em; text-shadow:0 6px 24px rgba(0,0,0,.7); line-height:1; }}
      .t2 {{ display:inline-block; font:italic 700 68px 'Playfair Display Italic',serif; margin-top:10px; padding:0 22px 8px; border-radius:16px; background:rgba(15,15,18,.78); }}
      .sub {{ position:absolute; left:0; top:1225px; width:{W}px; text-align:center; font:600 62px Inter; color:#fff; letter-spacing:-.01em;
              text-shadow:0 0 3px #000, 0 0 3px #000, 0 4px 16px rgba(0,0,0,.8); }}
      .billsov {{ top:520px; height:500px; }} .bl {{ position:absolute; left:{W - 420}px; width:330px; height:220px; border-radius:16px; background:#fff; color:#111; padding:20px; text-align:left; box-shadow:0 14px 40px rgba(0,0,0,.45); }}
      #bl0 {{ top:0; }} #bl1 {{ top:90px; left:{W - 440}px; }} #bl2 {{ top:180px; }}
      .bl b {{ font:900 30px Inter; }} .bl i {{ display:block; height:12px; margin:12px 0; background:#DDD; border-radius:6px; width:70%; }}
      .bl em {{ position:absolute; right:20px; bottom:14px; font:900 60px Inter; color:{RED}; font-style:normal; }}
      .chk {{ left:60px; width:auto; text-align:left; padding:18px 30px 18px 20px; border-radius:20px; background:rgba(255,255,255,.95); color:#111; font:800 40px Inter; display:flex; align-items:center; gap:18px; }}
      .chk span {{ width:56px; height:56px; border-radius:50%; background:{GREEN}; color:#fff; font:900 36px/56px Inter; text-align:center; }}
      .coinov {{ top:920px; }} .coin {{ margin:0 auto; width:190px; height:190px; border-radius:50%; background:radial-gradient(circle at 35% 30%,#FFE58A,#E0A100); border:10px solid #B57F00; color:#7A5200; font:900 110px/170px Inter; }}
      .coinl {{ font:900 italic 64px Inter; color:{YEL}; text-shadow:0 4px 20px rgba(0,0,0,.7); margin-top:10px; }}
      .bubble {{ left:90px; top:930px; width:900px; text-align:left; padding:26px 32px; border-radius:30px; background:rgba(25,25,28,.92); }}
      .bh {{ font:700 32px Inter; opacity:.8; }} .bh b {{ display:inline-block; width:46px; height:46px; border-radius:50%; background:#444; text-align:center; line-height:46px; margin-right:10px; }}
      .bt {{ font:800 50px Inter; margin-top:12px; }} .bt u {{ text-decoration:none; background:{YEL}; color:#111; padding:0 8px; border-radius:8px; }}
      .sigov {{ top:300px; }} .slogo {{ margin:0 auto; width:600px; padding:22px; border-radius:24px; background:#fff; box-shadow:0 14px 40px rgba(0,0,0,.4); }} .slogo img {{ width:100%; display:block; }}
      .swa {{ display:inline-block; margin-top:640px; padding:22px 44px; border-radius:60px; background:#25D366; font:900 50px Inter; }}
      .wm {{ position:absolute; right:40px; top:250px; width:230px; padding:8px 12px; background:#fff; border-radius:14px; box-shadow:0 6px 20px rgba(0,0,0,.3); z-index:20; }}
      .wm img {{ display:block; width:100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
      <div id="facewrap"><video id="face" class="clip" src="taglio.mp4" data-start="0" data-duration="{VID}" data-track-index="1" muted playsinline></video></div>
{chr(10).join(hosts)}
{chr(10).join(ov_html)}
{sub_html}
      <div id="wm" class="clip wm" data-start="0" data-duration="{67.9}" data-track-index="9"><img src="assets/logo.png" alt="Risparmia Facile"></div>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join(zoom_js)}
      {chr(10).join(ov_js)}
      {sub_js}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open("index.html", "w").write(idx)
# segnali per il mix dei suoni
cues = [dict(t=a, n="whoosh", v=.5) for _, a, _ in FS] + [dict(t=a, n="pop", v=.4) for a, *_ in TITLES] + \
       [dict(t=x, n="pop", v=.35) for x in (26.4, 28.8, 30.2)] + [dict(t=31.5, n="chime", v=.4), dict(t=0.05, n="whoosh", v=.4),
       dict(t=16.0, n="thud", v=.4), dict(t=24.3, n="impact", v=.45), dict(t=44.4, n="notif", v=.4), dict(t=49.5, n="click", v=.5), dict(t=50.0, n="click", v=.5)]
json.dump(dict(total=TOTAL, cues=cues, svolta=55.1), open("sfx.json", "w"), indent=1)
print("sottotitoli", len(subs), "durata", TOTAL)
