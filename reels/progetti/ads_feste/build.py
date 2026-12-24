#!/usr/bin/env python3
"""Reel ADS festività (faccia + scene) -> index.html + compositions/*.html + sfx.json
Faccia = taglio_hd.mp4 (da taglio.py). Scene a tutto schermo = compositions/fX.html.
Regole: niente testo sul volto (fascia y 1040-1290), sottotitoli a top 1310, contenuti chiave dentro il 4:5 (y 285-1635)."""
import json, html, random
W, H = 1080, 1920
YEL, CORAL, RED, GREEN, GOLD, WA = "#FFD21F", "#E8453C", "#E3262F", "#1FA34A", "#FFC23B", "#25D366"
words = json.load(open("taglio.words.json"))
cuts = json.load(open("taglio.cuts.json"))
VID = 72.40
TOTAL = 75.8
esc = lambda s: html.escape(s, quote=True)

# ---------------------------------------------------------------- sottotitoli
toks = [dict(w="Tre", s=0.0, e=0.7)]
for i, w in enumerate(words):
    t = w["w"]
    if t == "franza": t = "Franza"
    if t.startswith("'") and toks:
        toks[-1]["w"] += t; toks[-1]["e"] = w["e"]; continue
    if abs(w["s"] - 21.84) < .01:  # seconda ripresa di "Nuove offerte bomba" (parole fuse nel grezzo)
        toks += [dict(w="Nuove", s=20.7, e=21.0), dict(w="offerte", s=21.0, e=21.35), dict(w="bomba,", s=21.35, e=21.8)]
    toks.append(dict(w=t, s=w["s"], e=w["e"]))
PROPER = {"Franza", "Garibaldi", "Credipass", "Risparmia", "Facile", "Livorno", "WhatsApp", "Natale.", "Natale", "Tre", "In"}
KEY = {"chiusura", "offerte", "reperibilità", "chiuso", "23", "pomeriggio", "3", "gennaio", "chiusi", "bomba", "martedì", "22", "13",
       "57", "16", "72", "domiciliazione", "bollettino", "riscaldamento", "negozio", "regali", "WhatsApp", "329", "418", "8563",
       "consulenza", "urgenza", "video", "call", "Livorno", "86", "Garibaldi"}
core = lambda t: t.strip(".,!?«»:;").split("'")[-1]

TITLES = [  # (start, end, riga1, riga2, colore riga2) nella fascia sotto il mento
    (0.0, 1.55, "3 COSE DA SAPERE", "prima di Natale 🎄", YEL),
    (20.62, 21.84, "NUOVE OFFERTE", "bomba 💣", CORAL),
    (41.55, 43.9, "CORRI IN NEGOZIO", "entro martedì 22 ⏳", YEL),
    (51.95, 53.7, "NEGOZIO CHIUSO?", "io ci sono 📱", YEL),
]
FS = [  # scene a tutto schermo (id, start, end): io sparisco
    ("fa", 8.50, 11.45), ("fb", 12.90, 20.62), ("fc", 25.20, 29.60), ("fd", 32.30, 37.60), ("fe", 45.90, 50.05),
    ("ff", 53.70, 59.60), ("fg", 62.90, 67.30), ("fh", 72.25, TOTAL)]
NOSUB = [(0.0, 6.6), (20.62, 25.2), (41.55, 43.9), (51.95, 53.7), (59.6, 62.9), (72.25, TOTAL)]
chunks, cur = [], []
for t in toks:
    cur.append(t)
    if len(cur) == 2 or t["w"][-1] in ".,?!:" or len(t["w"]) > 9:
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

# ---------------------------------------------------------------- zoom della faccia
zoom_js, z = [], 0
starts = [w["s"] for k, w in enumerate(words) if k == 0 or words[k - 1]["w"][-1] in ".,"]
pts, last = [], -9
for c in sorted(set([0.0] + cuts[:-1] + starts)):
    if c - last >= 2.2 or c in cuts:
        pts.append(c); last = c
for c in pts:
    z += 1
    zoom_js.append(f'tl.set("#facewrap",{{scale:{[1.0, 1.12, 1.05, 1.16][z % 4]},x:{[0, -18, 12, -8][z % 4]}}},{c:.2f});')
for t0 in (0.0, 20.62, 41.55, 51.95):  # punch-in sui titoli
    zoom_js.append(f'tl.fromTo("#facewrap",{{scale:1.02}},{{scale:1.18,duration:.25,ease:"power3.out"}},{t0:.2f});')


# ---------------------------------------------------------------- cappello di Babbo Natale che segue la testa (testa.json da track_testa.py)
def _hat():
    """Cappello "indossato": cono di velluto rosso che ricade a destra, fascia di pelo sfrangiata (turbolenza + displacement),
    ombra sulla fronte, leggera morbidezza da fotocamera. Origine (150,262) = centro del bordo inferiore della fascia."""
    return ('<svg id="hat" viewBox="0 0 320 300" width="320" height="300" overflow="visible">'
            '<defs><radialGradient id="hr" cx="35%" cy="28%" r="80%"><stop offset="0" stop-color="#E42A36"/><stop offset=".5" stop-color="#B3111D"/><stop offset="1" stop-color="#5E0710"/></radialGradient>'
            '<linearGradient id="hb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FBFAF6"/><stop offset=".6" stop-color="#ECE9E1"/><stop offset="1" stop-color="#C9C4B8"/></linearGradient>'
            '<radialGradient id="hp" cx="40%" cy="35%" r="65%"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#CFCAC0"/></radialGradient>'
            '<filter id="fur" x="-10%" y="-25%" width="120%" height="150%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4" result="n"/>'
            '<feDisplacementMap in="SourceGraphic" in2="n" scale="9" xChannelSelector="R" yChannelSelector="G" result="d"/>'
            '<feTurbulence type="fractalNoise" baseFrequency="1.6" numOctaves="1" seed="9" result="n2"/><feColorMatrix in="n2" type="saturate" values="0" result="g"/>'
            '<feComposite in="g" in2="d" operator="in" result="gt"/><feBlend in="d" in2="gt" mode="multiply" result="m"/>'
            '<feComposite in="m" in2="d" operator="in"/></filter>'
            '<filter id="vel" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="2.2" numOctaves="1" seed="2" result="n"/>'
            '<feColorMatrix in="n" type="saturate" values="0" result="g"/><feComposite in="g" in2="SourceGraphic" operator="in" result="gt"/>'
            '<feBlend in="SourceGraphic" in2="gt" mode="soft-light"/></filter>'
            '<filter id="sb" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="7"/></filter>'
            '<filter id="sb2"><feGaussianBlur stdDeviation="5"/></filter></defs>'
            '<g style="filter:blur(.6px)">'
            # ombra sulla fronte
            '<path d="M44 252 Q150 284 256 252 L250 276 Q150 306 50 276 Z" fill="#1A0B06" opacity=".45" filter="url(#sb)"/>'
            # cono di velluto che ricade a destra
            '<g filter="url(#vel)"><path d="M36 214 C44 140 100 70 176 60 C232 54 270 92 282 150 C286 168 284 182 276 186 '
            'C268 158 252 132 222 136 C240 166 254 192 266 214 Z" fill="url(#hr)"/></g>'
            '<path d="M78 206 C94 152 132 104 184 86" fill="none" stroke="#3E0409" stroke-width="18" stroke-linecap="round" opacity=".35" filter="url(#sb2)"/>'
            '<path d="M160 210 C178 176 200 150 224 138" fill="none" stroke="#3E0409" stroke-width="14" stroke-linecap="round" opacity=".4" filter="url(#sb2)"/>'
            '<path d="M118 118 C146 90 184 76 222 80" fill="none" stroke="#FF8A92" stroke-width="10" stroke-linecap="round" opacity=".3" filter="url(#sb2)"/>'
            # fascia di pelo che avvolge la testa
            '<g filter="url(#fur)"><path d="M28 208 Q150 186 272 208 L272 250 Q150 274 28 250 Z" fill="url(#hb)"/>'
            '<circle cx="280" cy="186" r="24" fill="url(#hp)"/></g>'
            '<path d="M30 246 Q150 270 270 246" fill="none" stroke="#9C968B" stroke-width="6" opacity=".45" filter="url(#sb2)"/>'
            '</g></svg>')
import os
HAT = _hat() if os.environ.get("CAPPELLO") else ""   # cappello disattivato: in 2D sembra finto (feedback utente 16/12)
hat_js = []
try:
    if not HAT: raise FileNotFoundError
    TR = json.load(open("testa.json"))
    HW, HB = 1.16, 0.22          # fascia larga 1.16 x viso (copre i capelli ai lati), bordo basso sopra le sopracciglia
    prev = None
    for t, cx, top, fw, ang in TR:
        if t > VID: break
        sc = HW * fw / 244
        x = cx - 150; y = top + HB * fw - 262
        st = dict(x=round(x), y=round(y), scale=round(sc, 3), rotation=round(ang, 1))
        args = ",".join(f"{k}:{v}" for k, v in st.items())
        if prev is None: hat_js.append(f'tl.set("#hat",{{{args}}},0);')
        else: hat_js.append(f'tl.to("#hat",{{{args},duration:{t - prev:.3f},ease:"none"}},{prev:.3f});')
        prev = t
except FileNotFoundError:
    HAT = ""
# ---------------------------------------------------------------- overlay
ov_html, ov_js = [], []
def ov(id_, a, b, inner, cls="ov", track=6):
    ov_html.append(f'      <div id="{id_}" class="clip {cls}" data-start="{a:.2f}" data-duration="{b - a:.2f}" data-track-index="{track}">{inner}</div>')
for k, (a, b, r1, r2, col) in enumerate(TITLES):
    ov(f"tt{k}", a, b, f'<div class="t1">{esc(r1)}</div><div class="t2" style="color:{col}">{esc(r2)}</div>', "ov title")
    ov_js.append(f'tl.fromTo("#tt{k}",{{scale:.3,opacity:0}},{{keyframes:[{{scale:1.12,opacity:1,duration:.16}},{{scale:1,duration:.12}}]}},{a:.2f});')
# lista delle 3 cose (si spunta mentre le dico)
LIST = [(1.55, "1", "Chiusura per le feste"), (3.40, "2", "Offerte bomba · prezzi tra poco 👀"), (4.86, "3", "Reperibile anche a negozio chiuso")]
for k, (a, n, txt) in enumerate(LIST):
    ov(f"ls{k}", a, 6.62, f'<span>{n}</span>{esc(txt)}', "ov row")
    ov_html[-1] = ov_html[-1].replace('class="clip ov row"', f'class="clip ov row" style="top:{1040 + k * 84}px"')
    ov_js.append(f'tl.fromTo("#ls{k}",{{x:-600,opacity:0}},{{x:0,opacity:1,duration:.3,ease:"back.out(1.6)"}},{a:.2f});')
# BREAKING NEWS in alto mentre dico "tre comunicazioni" (sopra la testa, mai sul viso)
TK = "🎄 3 COMUNICAZIONI IMPORTANTI DA RISPARMIA FACILE &nbsp;•&nbsp; CHIUSURA PER LE FESTE &nbsp;•&nbsp; OFFERTE BOMBA IN SCADENZA &nbsp;•&nbsp; REPERIBILITÀ NEI GIORNI ROSSI &nbsp;•&nbsp; "
ov("bn", 0.0, 6.62, f'<div class="bnl">BREAKING NEWS</div><div class="bnt"><div id="bnx">{TK * 2}</div></div>', "ov bnov", 10)
ov_js.append('tl.fromTo("#bn",{y:-160},{y:0,duration:.3,ease:"power3.out"},0.0);')
ov_js.append('tl.fromTo("#bnx",{x:0},{x:-2600,duration:6.6,ease:"none"},0.0);')
ov_js.append('tl.fromTo("#bn .bnl",{scale:1},{scale:1.06,duration:.3,yoyo:true,repeat:9,ease:"sine.inOut"},0.3);')
# icone animate a destra per le 3 comunicazioni: lucchetto che si chiude, bomba-offerta, telefono che vibra
LOCK = ('<svg viewBox="0 0 200 240" width="200" height="240"><path id="lk-sh" d="M50 110 V70 a50 50 0 0 1 100 0 V110" fill="none" stroke="#D9DDE3" stroke-width="22" stroke-linecap="round"/>'
        f'<rect x="20" y="100" width="160" height="130" rx="26" fill="{GOLD}"/><circle cx="100" cy="155" r="16" fill="#6B4A00"/><rect x="93" y="160" width="14" height="40" rx="6" fill="#6B4A00"/></svg>')
BOMB = ('<svg viewBox="0 0 220 240" width="210" height="230"><circle cx="100" cy="140" r="88" fill="#1B1B1F"/><circle cx="70" cy="110" r="22" fill="rgba(255,255,255,.18)"/>'
        '<rect x="80" y="38" width="40" height="30" rx="6" fill="#3A3A40"/><path d="M110 40 Q140 10 170 22" fill="none" stroke="#C8A46A" stroke-width="8"/>'
        f'<g id="bm-sp"><circle cx="172" cy="22" r="16" fill="{YEL}"/><circle cx="172" cy="22" r="8" fill="#fff"/></g>'
        f'<text x="100" y="172" text-anchor="middle" font-family="Inter" font-weight="900" font-size="96" fill="{YEL}">€</text></svg>')
PHONE = ('<svg viewBox="0 0 220 260" width="210" height="250"><path id="ph-w1" d="M30 90 Q12 130 30 170" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
         '<path id="ph-w2" d="M190 90 Q208 130 190 170" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
         f'<g id="ph-b"><rect x="55" y="20" width="110" height="220" rx="22" fill="#2A2D31"/><rect x="65" y="40" width="90" height="170" rx="10" fill="{WA}"/>'
         '<text x="110" y="145" text-anchor="middle" font-size="60">📞</text></g></svg>')
for k, (a, b, svg) in enumerate([(1.55, 3.40, LOCK), (3.40, 4.86, BOMB), (4.86, 6.62, PHONE)]):
    ov(f"ic{k}", a, b, svg, "ov icon")
    ov_js.append(f'tl.fromTo("#ic{k} svg",{{scale:0,rotation:-20}},{{scale:1,rotation:0,duration:.3,ease:"back.out(2.2)"}},{a:.2f});')
ov_js.append('tl.fromTo("#lk-sh",{y:-34},{y:0,duration:.18,ease:"power4.in"},2.05);')
ov_js.append('tl.fromTo("#ic0 svg",{y:0},{keyframes:{y:[0,10,-4,0]},duration:.25},2.23);')
ov_js.append('tl.fromTo("#bm-sp",{scale:.7,transformOrigin:"172px 22px"},{scale:1.4,duration:.12,yoyo:true,repeat:11,ease:"sine.inOut"},3.45);')
ov_js.append('tl.fromTo("#ic1 svg",{rotation:0},{keyframes:{rotation:[0,-6,6,-4,4,0]},duration:.5},3.9);')
ov_js.append('tl.fromTo("#ph-b",{rotation:0,svgOrigin:"110 130"},{rotation:7,svgOrigin:"110 130",duration:.05,yoyo:true,repeat:31,ease:"none"},5.0);')
ov_js.append('tl.fromTo(["#ph-w1","#ph-w2"],{opacity:0,scale:.8,transformOrigin:"50% 50%"},{opacity:1,scale:1.1,duration:.25,yoyo:true,repeat:5},5.0);')
# countdown "attivabili entro martedì 22"
ov("cd", 21.84, 25.2, '<div class="cd1">⏳ attivabili entro e non oltre</div><div class="cd2">MARTEDÌ 22</div><div class="cd3">dicembre</div>', "ov cdov")
ov_js.append('tl.fromTo("#cd .cd2",{scale:.3,opacity:0},{scale:1,opacity:1,duration:.35,ease:"back.out(2)"},23.42);')
ov_js.append('tl.fromTo("#cd .cd1",{y:30,opacity:0},{y:0,opacity:1,duration:.3},21.86);')
ov_js.append('tl.to("#cd .cd2",{scale:1.08,duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"},24.0);')
# chip "riscaldamento acceso"
ov("heat", 40.6, 41.55, '<div class="chip">🔥 riscaldamento acceso</div>', "ov chipov")
ov_js.append('tl.fromTo("#heat .chip",{scale:0},{scale:1,duration:.3,ease:"back.out(2.2)"},40.62);')
# chip consulenza / urgenza
for k, (a, txt) in enumerate([(60.9, "💬 Consulenza"), (61.95, "🚨 Urgenza")]):
    ov(f"cu{k}", a, 62.9, f'<div class="chip">{txt}</div>', "ov chipov")
    ov_html[-1] = ov_html[-1].replace('class="clip ov chipov"', f'class="clip ov chipov" style="top:{1050 + k * 110}px"')
    ov_js.append(f'tl.fromTo("#cu{k} .chip",{{scale:0}},{{scale:1,duration:.3,ease:"back.out(2.2)"}},{a:.2f});')
# firma: logo + whatsapp
ov("sig", 67.35, 72.25, '<div class="slogo"><img src="assets/logo.png" alt="Risparmia Facile"></div><div id="wa" class="swa">WhatsApp 329 418 8563</div>', "ov sigov")
ov_js.append('tl.fromTo("#sig .slogo",{y:-60,opacity:0},{y:0,opacity:1,duration:.45,ease:"back.out(1.6)"},67.4);')
ov_js.append('tl.fromTo("#wa",{scale:0},{scale:1,duration:.4,ease:"back.out(2.4)"},69.5);')
# barra di avanzamento 1/3 2/3 3/3 (crea attesa: si vede quanto manca)
SEC = [(6.62, 20.62, "1/3 · CHIUSURA FESTE"), (20.62, 50.05, "2/3 · OFFERTE BOMBA"), (50.05, 67.35, "3/3 · SEMPRE REPERIBILE")]
bar = '<div class="pbar">' + "".join(f'<div class="seg"><i id="pg{k}"></i></div>' for k in range(3)) + "</div>"
ov("prog", 6.62, 67.35, bar, "ov progov", 10)
for k, (a, b, lab) in enumerate(SEC):
    ov_js.append(f'tl.fromTo("#pg{k}",{{scaleX:0}},{{scaleX:1,duration:{b - a:.2f},ease:"none"}},{a:.2f});')
    ov(f"pl{k}", a, b, f'<div class="plab">{lab}</div>', "ov plabov", 10)
    ov_js.append(f'tl.fromTo("#pl{k} .plab",{{y:-30,opacity:0}},{{y:0,opacity:1,duration:.3,ease:"back.out(2)"}},{a:.2f});')

# neve leggera su tutto il video (deterministica)
rnd = random.Random(3); snow_html, snow_js = [], []
for k in range(34):
    x, sz, dur, y0 = rnd.randint(0, W), rnd.randint(6, 15), rnd.uniform(7, 12), rnd.randint(0, H)
    snow_html.append(f'<i class="fl" id="fl{k}" style="left:{x}px;top:{y0}px;width:{sz}px;height:{sz}px;opacity:{rnd.uniform(.35, .75):.2f}"></i>')
    dx = rnd.choice([-60, -30, 30, 60]); d1 = dur * (H + 40 - y0) / (H + 80)
    reps = int((TOTAL - d1) / dur) + 1
    snow_js.append(f'tl.fromTo("#fl{k}",{{y:0,x:0}},{{y:{H + 40 - y0},x:{dx},duration:{d1:.2f},ease:"none"}},0);'
                   f'tl.fromTo("#fl{k}",{{y:{-y0 - 40},x:0}},{{y:{H + 40 - y0},x:{dx},duration:{dur:.2f},ease:"none",repeat:{reps},immediateRender:false}},{d1:.2f});')

# ---------------------------------------------------------------- scene a tutto schermo
def comp(cid, body, js, bg):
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
    tl.fromTo("#{cid}-fl",{{opacity:.5}},{{opacity:0,duration:.3,ease:"power2.out"}},0);
{js}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
'''
CSS_FS = f'''
    .hd {{ left:0; top:330px; width:{W}px; text-align:center; font:900 italic 76px Inter; letter-spacing:-.02em; }}
    .hd em {{ display:block; font:italic 700 56px 'Playfair Display Italic',serif; color:{YEL}; margin-top:8px; }}
    .note {{ left:60px; top:1430px; width:{W - 120}px; text-align:center; font:600 30px Inter; color:rgba(255,255,255,.75); }}
    .shopimg {{ left:{W//2-400}px; top:330px; width:800px; height:640px; border-radius:30px; overflow:hidden; border:6px solid #fff; }}
    .shopimg img {{ width:100%; height:100%; object-fit:cover; object-position:50% 30%; }}
    .pin {{ left:{W//2-420}px; top:1010px; width:840px; padding:28px; border-radius:30px; background:#fff; color:#111; text-align:center; }}
    .pin b {{ display:block; font:900 56px Inter; }} .pin span {{ display:block; font:700 34px Inter; color:#555; margin-top:8px; }}
    .cal {{ left:43px; top:560px; width:994px; }}
    .wd {{ display:flex; gap:14px; margin-bottom:12px; }} .wd b {{ width:130px; text-align:center; font:800 30px Inter; color:rgba(255,255,255,.6); }}
    .wk {{ display:flex; gap:14px; margin-bottom:14px; }}
    .day {{ position:relative; width:130px; height:130px; border-radius:20px; background:#fff; color:#111; font:900 54px/130px Inter; text-align:center; overflow:hidden; }}
    .day small {{ position:absolute; left:0; top:8px; width:100%; font:800 20px Inter; line-height:1; color:#888; }}
    .day .x {{ position:absolute; inset:0; background:{RED}; opacity:.92; color:#fff; font:900 70px/130px Inter; transform-origin:0 50%; }}
    .day .half {{ position:absolute; left:0; bottom:0; width:100%; height:34px; background:{RED}; color:#fff; font:900 24px/34px Inter; transform-origin:0 50%; }}
    .range {{ left:{W//2-420}px; top:1000px; width:840px; padding:22px; border-radius:30px; background:{YEL}; color:#111; text-align:center; font:900 62px Inter; }}
    .stamp {{ left:{W//2-300}px; top:760px; width:600px; padding:10px; border:12px solid {RED}; border-radius:24px; color:{RED}; background:rgba(255,255,255,.92);
              text-align:center; font:900 110px Inter; letter-spacing:.04em; transform:rotate(-9deg); }}
    .pcard {{ left:{W//2-420}px; width:840px; height:290px; border-radius:36px; padding:30px 44px; color:#111; }}
    .pcard small {{ display:block; font:900 44px Inter; letter-spacing:.04em; }}
    .pcard .q, .pcard .v {{ position:absolute; left:44px; top:96px; font:900 150px Inter; letter-spacing:-.04em; }}
    .pcard .q {{ color:rgba(0,0,0,.25); filter:blur(10px); }}
    .pcard .u {{ font:800 48px Inter; letter-spacing:0; margin-left:12px; }}
    .badge {{ left:{W//2-260}px; top:1170px; width:520px; padding:18px; border-radius:60px; background:{RED}; text-align:center; font:900 44px Inter; }}
    .col {{ top:560px; width:470px; height:720px; border-radius:34px; padding:34px 30px; text-align:center; }}
    .col h3 {{ font:900 46px Inter; }} .col h4 {{ font:700 30px Inter; opacity:.7; margin-top:6px; }}
    .col .pr {{ margin-top:46px; font:800 40px Inter; }} .col .pr b {{ display:block; font:900 110px Inter; letter-spacing:-.03em; line-height:1.05; }}
    .gift {{ width:220px; height:200px; border-radius:16px; }}
    .gift::before {{ content:""; position:absolute; left:calc(50% - 18px); top:0; width:36px; height:100%; background:{YEL}; }}
    .gift::after {{ content:""; position:absolute; left:0; top:calc(50% - 18px); width:100%; height:36px; background:{YEL}; }}
    .gift b {{ position:absolute; left:calc(50% - 50px); top:-54px; width:100px; height:60px; border:16px solid {YEL}; border-radius:50% 50% 0 0; border-bottom:none; }}
    .tree {{ left:{W//2-190}px; top:500px; width:380px; height:520px; }}
    .phone {{ left:{W//2-280}px; top:330px; width:560px; height:940px; border-radius:64px; border:16px solid #2A2D31; background:#ECE5DD; overflow:hidden; color:#111; }}
    .wah {{ height:150px; background:#075E54; color:#fff; padding:56px 30px 0; font:800 38px Inter; }} .wah small {{ display:block; font:600 28px Inter; opacity:.8; }}
    .msg {{ position:absolute; left:30px; max-width:460px; padding:18px 24px; border-radius:22px; background:#fff; font:700 34px Inter; box-shadow:0 2px 4px rgba(0,0,0,.15); }}
    .msg.me {{ left:auto; right:30px; background:#DCF8C6; }}
    .num {{ position:absolute; left:30px; right:30px; top:430px; padding:26px; border-radius:26px; background:#fff; text-align:center; font:900 66px Inter; letter-spacing:-.01em; }}
    .num span {{ display:inline-block; }}
    .vc {{ left:{W//2-280}px; top:330px; width:560px; height:940px; border-radius:64px; border:16px solid #2A2D31; background:#1C1F24; overflow:hidden; }}
    .vc .who {{ position:absolute; left:80px; top:170px; width:368px; height:368px; border-radius:50%; overflow:hidden; border:8px solid {WA}; }}
    .vc .who img {{ width:100%; height:100%; object-fit:cover; object-position:50% 30%; }}
    .vc h5 {{ position:absolute; left:0; top:580px; width:100%; text-align:center; font:800 40px Inter; }}
    .vc .tm {{ position:absolute; left:0; top:640px; width:100%; text-align:center; font:600 32px Inter; opacity:.7; }}
    .btn {{ position:absolute; top:760px; width:110px; height:110px; border-radius:50%; font:900 54px/110px Inter; text-align:center; }}
    .endlogo {{ left:{W//2-420}px; top:420px; width:840px; padding:36px; border-radius:30px; background:#fff; }} .endlogo img {{ width:100%; display:block; }}
    .endwa {{ left:{W//2-420}px; top:770px; width:840px; text-align:center; padding:26px; border-radius:70px; background:{WA}; font:900 56px Inter; }}
    .endl {{ left:60px; width:{W - 120}px; text-align:center; padding:20px; border-radius:26px; font:800 42px Inter; }}
'''
SCN = {}
SCN["fa"] = ('#1A0F05', '''  <div class="abs shopimg" id="fa-s"><img src="assets/negozio.jpg"></div>
  <div class="abs pin" id="fa-p"><b>📍 Via Garibaldi 86</b><span>di fronte a Franza · accanto a Credipass</span></div>''',
  'tl.fromTo("#fa-s img",{scale:1.2},{scale:1,duration:3,ease:"none"},0);tl.fromTo("#fa-s",{opacity:0},{opacity:1,duration:.3},0);\n'
  'tl.fromTo("#fa-p",{y:80,opacity:0},{y:0,opacity:1,duration:.4,ease:"back.out(1.6)"},0.2);')
# calendario: lun 21 dic -> dom 3 gen
days = [(d, "DIC") for d in range(21, 32)] + [(d, "GEN") for d in (1, 2, 3)]
rows = ""
for r in range(2):
    rows += '<div class="wk">'
    for c in range(7):
        k = r * 7 + c; d, m = days[k]
        extra = '<div class="half" id="fb-h">pom.</div>' if d == 23 and m == "DIC" else (f'<div class="x" id="fb-x{k}">✕</div>' if k > 2 else "")
        rows += f'<div class="day" id="fb-d{k}"><small>{m}</small>{d}{extra}</div>'
    rows += "</div>"
SCN["fb"] = ('#0E2A1C', f'''  <div class="abs hd" id="fb-hd">CHIUSI PER LE FESTE<em>il negozio riapre il 4 gennaio</em></div>
  <div class="abs cal" id="fb-c"><div class="wd">{"".join(f"<b>{x}</b>" for x in "LMMGVSD")}</div>{rows}</div>
  <div class="abs range" id="fb-r">23 DIC pom. → 3 GEN</div>
  <div class="abs stamp" id="fb-st">CHIUSO</div>''',
  'tl.fromTo("#fb-hd",{y:-40,opacity:0},{y:0,opacity:1,duration:.35},0.05);\n'
  'tl.fromTo("#fb-c",{y:60,opacity:0},{y:0,opacity:1,duration:.4,ease:"back.out(1.4)"},0.15);\n'
  'tl.set("#fb-h",{scaleX:0},0);' + "".join(f'tl.set("#fb-x{k}",{{scaleX:0}},0);' for k in range(3, 14)) + '\n'
  'tl.to("#fb-h",{scaleX:1,duration:.35,ease:"power2.out"},0.4);tl.fromTo("#fb-d2",{scale:1},{scale:1.15,duration:.2,yoyo:true,repeat:1},0.4);\n'
  + "".join(f'tl.to("#fb-x{k}",{{scaleX:1,duration:.18,ease:"power2.out"}},{2.4 + (k - 3) * .085:.2f});' for k in range(3, 14)) + '\n'
  'tl.fromTo("#fb-r",{scale:.3,opacity:0},{scale:1,opacity:1,duration:.35,ease:"back.out(2)"},4.85);\n'
  'tl.fromTo("#fb-st",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:.25,ease:"power4.in"},6.85);\n'
  'tl.to("#fb-c",{keyframes:{x:[0,-10,8,-5,0]},duration:.3},7.1);')
# prezzi svelati
def pcard(cid, top, bg, lab, val, unit):
    return (f'<div class="abs pcard" id="{cid}" style="top:{top}px;background:{bg}"><small>{lab}</small>'
            f'<div class="q" id="{cid}-q">?,??<span class="u">{unit}</span></div><div class="v" id="{cid}-v">{val}<span class="u">{unit}</span></div></div>')
SCN["fc"] = ('#140B2E', f'''  <div class="abs hd" id="fc-hd">NUOVE OFFERTE 💣<em>con domiciliazione bancaria</em></div>
  {pcard("fc-l", 540, YEL, "💡 LUCE", "0,13 €", "/kWh")}
  {pcard("fc-g", 860, "#7FD3FF", "🔥 GAS", "0,57 €", "/Smc")}
  <div class="abs badge" id="fc-b">⏳ entro martedì 22</div>
  <div class="abs note">Condizioni complete in negozio</div>''',
  'tl.fromTo(["#fc-l","#fc-g"],{x:900,opacity:0},{x:0,opacity:1,duration:.35,stagger:.12,ease:"back.out(1.4)"},0.0);\n'
  'tl.set(["#fc-l-v","#fc-g-v"],{opacity:0},0);\n'
  'tl.to("#fc-l-q",{opacity:0,duration:.15},0.55);tl.fromTo("#fc-l-v",{scale:.4,opacity:0},{scale:1,opacity:1,duration:.3,ease:"back.out(2.4)"},0.55);\n'
  'tl.to("#fc-g-q",{opacity:0,duration:.15},2.65);tl.fromTo("#fc-g-v",{scale:.4,opacity:0},{scale:1,opacity:1,duration:.3,ease:"back.out(2.4)"},2.65);\n'
  'tl.fromTo("#fc-b",{y:60,opacity:0},{y:0,opacity:1,duration:.35,ease:"back.out(2)"},3.4);')
# domiciliazione vs bollettino
SCN["fd"] = ('#0B1A2E', f'''  <div class="abs hd" id="fd-hd">QUANTO PAGHI?<em>dipende da come paghi</em></div>
  <div class="abs col" id="fd-a" style="left:50px;background:{GREEN}"><h3>🏦 Domiciliazione</h3><h4>bancaria</h4>
    <div class="pr">💡 Luce<b>0,13 €</b></div><div class="pr">🔥 Gas<b>0,57 €</b></div></div>
  <div class="abs col" id="fd-b" style="left:560px;background:#3A3F48"><h3>✉️ Bollettino</h3><h4>postale</h4>
    <div class="pr" id="fd-bl">💡 Luce<b>0,16 €</b></div><div class="pr" id="fd-bg">🔥 Gas<b>0,72 €</b></div></div>
  <div class="abs note">Prezzi al kWh (luce) e allo Smc (gas) · condizioni complete in negozio</div>''',
  'tl.fromTo("#fd-a",{x:-600,opacity:0},{x:0,opacity:1,duration:.35,ease:"back.out(1.4)"},0.0);\n'
  'tl.fromTo("#fd-b",{x:600,opacity:0},{x:0,opacity:1,duration:.35,ease:"back.out(1.4)"},0.6);\n'
  'tl.fromTo("#fd-bl",{scale:.3,opacity:0},{scale:1,opacity:1,duration:.3,ease:"back.out(2.4)"},1.35);\n'
  'tl.fromTo("#fd-bg",{scale:.3,opacity:0},{scale:1,opacity:1,duration:.3,ease:"back.out(2.4)"},3.35);\n'
  'tl.fromTo("#fd-a",{scale:1},{scale:1.04,duration:.3,yoyo:true,repeat:1},4.4);')
# regali di Natale
TREE = (f'<svg class="abs tree" id="fe-t" viewBox="0 0 380 520"><polygon points="190,20 330,230 270,230 360,400 20,400 110,230 50,230" fill="#1F8A4C"/>'
        f'<rect x="165" y="400" width="50" height="80" fill="#7A4A21"/><circle cx="190" cy="22" r="22" fill="{YEL}"/>'
        + "".join(f'<circle class="bb" cx="{x}" cy="{y}" r="16" fill="{c}"/>' for x, y, c in [(150, 180, RED), (230, 200, YEL), (110, 330, YEL), (200, 300, RED), (280, 350, "#7FD3FF"), (170, 370, "#fff")])
        + "</svg>")
gifts = "".join(f'<div class="abs gift" id="fe-g{k}" style="left:{x}px;top:{y}px;background:{c}"><b></b></div>'
                for k, (x, y, c) in enumerate([(90, 1050, RED), (430, 1080, "#7FD3FF"), (770, 1050, "#B57BFF")]))
SCN["fe"] = ('#2A0E12', f'''  {TREE}
  {gifts}
  <div class="abs hd" id="fe-hd">E SBIZZARRISCITI<em>nei regali di Natale 🎁</em></div>
  <div class="abs note">Il risparmio dipende dai consumi</div>''',
  'tl.fromTo("#fe-t",{scale:.6,opacity:0,transformOrigin:"50% 100%"},{scale:1,opacity:1,duration:.45,ease:"back.out(1.6)"},0.0);\n'
  'tl.fromTo("#fe-t .bb",{scale:0,transformOrigin:"50% 50%"},{scale:1,duration:.25,stagger:.08,ease:"back.out(3)"},0.4);\n'
  + "".join(f'tl.fromTo("#fe-g{k}",{{y:-700,rotation:{[-10, 6, -4][k]}}},{{y:0,rotation:0,duration:.5,ease:"bounce.out"}},{1.6 + k * .3:.2f});' for k in range(3)) + '\n'
  'tl.fromTo("#fe-hd",{y:40,opacity:0},{y:0,opacity:1,duration:.35},1.9);')
# WhatsApp: numero cifra per cifra
SCN["ff"] = ('#0B2A22', f'''  <div class="abs phone" id="ff-p"><div class="wah">Risparmia Facile<small>online · anche nei giorni rossi</small></div>
    <div class="msg me" id="ff-m1" style="top:200px">Il negozio è chiuso? 🤔</div>
    <div class="msg" id="ff-m2" style="top:300px">Scrivimi qui, ci sono! ✅</div>
    <div class="num" id="ff-n"><span id="ff-a">329</span> <span id="ff-b">418</span> <span id="ff-c">8563</span></div>
    <div class="msg" id="ff-m3" style="top:600px">📲 WhatsApp sempre attivo</div></div>''',
  'tl.fromTo("#ff-p",{y:120,opacity:0},{y:0,opacity:1,duration:.4,ease:"power3.out"},0.0);\n'
  'tl.fromTo("#ff-m1",{scale:0,transformOrigin:"100% 50%"},{scale:1,duration:.25,ease:"back.out(2)"},0.5);\n'
  'tl.fromTo("#ff-m2",{scale:0,transformOrigin:"0% 50%"},{scale:1,duration:.25,ease:"back.out(2)"},1.3);\n'
  'tl.set(["#ff-a","#ff-b","#ff-c"],{opacity:0},0);tl.fromTo("#ff-n",{opacity:0},{opacity:1,duration:.2},2.7);\n'
  'tl.fromTo("#ff-a",{scale:.3,opacity:0},{scale:1,opacity:1,duration:.25,ease:"back.out(2.5)"},2.8);\n'
  'tl.fromTo("#ff-b",{scale:.3,opacity:0},{scale:1,opacity:1,duration:.25,ease:"back.out(2.5)"},3.73);\n'
  'tl.fromTo("#ff-c",{scale:.3,opacity:0},{scale:1,opacity:1,duration:.25,ease:"back.out(2.5)"},5.03);\n'
  'tl.fromTo("#ff-m3",{scale:0,transformOrigin:"0% 50%"},{scale:1,duration:.25,ease:"back.out(2)"},5.4);')
# videochiamata
SCN["fg"] = ('#101418', f'''  <div class="abs vc" id="fg-v"><div class="who"><img src="assets/negozio.jpg"></div><h5>Videochiamata</h5><div class="tm" id="fg-tm">Risparmia Facile · in corso</div>
    <div class="btn" style="left:110px;background:{RED}">✕</div><div class="btn" id="fg-ok" style="left:310px;background:{WA}">📹</div></div>''',
  'tl.fromTo("#fg-v",{scale:.8,opacity:0},{scale:1,opacity:1,duration:.4,ease:"back.out(1.6)"},0.0);\n'
  'tl.fromTo("#fg-v .who",{scale:1},{scale:1.06,duration:.35,yoyo:true,repeat:5,ease:"sine.inOut"},0.4);\n'
  'tl.fromTo("#fg-ok",{scale:1},{scale:1.2,duration:.25,yoyo:true,repeat:3},0.5);')
SCN["fh"] = ('#0E2A1C', f'''  <div class="abs endlogo" id="fh-l"><img src="assets/logo.png"></div>
  <div class="abs endwa" id="fh-w">💬 WhatsApp 329 418 8563</div>
  <div class="abs endl" id="fh-1" style="top:960px;background:{YEL};color:#111">⏳ Offerte attivabili entro martedì 22</div>
  <div class="abs endl" id="fh-2" style="top:1090px;background:rgba(255,255,255,.12)">Chiusi 23 dic pom. → 3 gen · Via Garibaldi 86</div>''',
  'tl.fromTo("#fh-l",{scale:.7,opacity:0},{scale:1,opacity:1,duration:.4,ease:"back.out(1.6)"},0.05);\n'
  'tl.fromTo("#fh-w",{scale:0},{scale:1,duration:.4,ease:"back.out(2.4)"},0.35);\n'
  'tl.fromTo(["#fh-1","#fh-2"],{y:50,opacity:0},{y:0,opacity:1,duration:.35,stagger:.2},0.7);')

hosts = []
for cid, a, b in FS:
    bg, body, js = SCN[cid]
    open(f"compositions/{cid}.html", "w").write(comp(cid, body, js, bg))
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
      #facewrap {{ position:absolute; inset:0; transform-origin:50% 22%; }}
      #hat {{ position:absolute; left:0; top:0; transform-origin:150px 262px; }}
      #face {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; object-fit:cover; }}
      .ov {{ position:absolute; left:0; width:{W}px; text-align:center; color:#fff; }}
      .title {{ top:1080px; }} .t1 {{ font:900 italic 84px Inter; letter-spacing:-.02em; text-shadow:0 6px 24px rgba(0,0,0,.7); line-height:1; }}
      .t2 {{ display:inline-block; font:italic 700 68px 'Playfair Display Italic',serif; margin-top:10px; padding:0 22px 8px; border-radius:16px; background:rgba(15,15,18,.78); }}
      .row {{ left:60px; width:auto; text-align:left; padding:8px 26px 8px 10px; border-radius:18px; background:rgba(255,255,255,.95); color:#111; font:800 38px Inter; display:flex; align-items:center; gap:18px; }}
      .row span {{ width:58px; height:58px; border-radius:50%; background:{RED}; color:#fff; font:900 36px/58px Inter; text-align:center; }}
      .cdov {{ top:1040px; }} .cd1 {{ display:inline-block; font:800 40px Inter; background:rgba(15,15,18,.8); padding:8px 22px; border-radius:14px; }}
      .cd2 {{ display:inline-block; margin-top:8px; padding:0 30px 6px; border-radius:22px; background:rgba(15,15,18,.85); font:900 italic 120px Inter; color:{YEL}; letter-spacing:-.03em; line-height:1.1; }}
      .cd3 {{ font:italic 700 50px 'Playfair Display Italic',serif; text-shadow:0 4px 16px rgba(0,0,0,.8); }}
      .icon {{ left:{W - 270}px; top:1035px; width:240px; height:260px; }} .icon svg {{ display:block; margin:0 auto; filter:drop-shadow(0 10px 24px rgba(0,0,0,.55)); }}
      .bnov {{ top:40px; height:96px; display:flex; text-align:left; box-shadow:0 8px 24px rgba(0,0,0,.45); }}
      .bnl {{ flex:none; z-index:2; padding:0 24px; background:{RED}; color:#fff; font:900 italic 44px/96px Inter; letter-spacing:.01em; }}
      .bnt {{ flex:1; overflow:hidden; background:rgba(255,255,255,.96); }} #bnx {{ white-space:nowrap; color:#111; font:800 40px/96px Inter; }}
      .chipov {{ top:1100px; }} .chip {{ display:inline-block; padding:16px 34px; border-radius:60px; background:rgba(255,255,255,.95); color:#111; font:900 50px Inter; box-shadow:0 10px 30px rgba(0,0,0,.4); }}
      .sub {{ position:absolute; left:0; top:1310px; width:{W}px; text-align:center; font:600 62px Inter; color:#fff; letter-spacing:-.01em;
              text-shadow:0 0 3px #000, 0 0 3px #000, 0 4px 16px rgba(0,0,0,.8); }}
      .sigov {{ top:1040px; }} .slogo {{ margin:0 auto; width:440px; padding:16px; border-radius:24px; background:#fff; box-shadow:0 14px 40px rgba(0,0,0,.4); }} .slogo img {{ width:100%; display:block; }}
      .swa {{ display:inline-block; margin-top:14px; padding:14px 36px; border-radius:60px; background:{WA}; font:900 44px Inter; }}
      .progov {{ top:140px; }} .pbar {{ display:flex; gap:12px; width:640px; margin:0 auto; }}
      .seg {{ flex:1; height:12px; border-radius:6px; background:rgba(255,255,255,.35); overflow:hidden; }}
      .seg i {{ display:block; width:100%; height:100%; background:{YEL}; transform-origin:0 50%; }}
      .plabov {{ top:166px; }} .plab {{ display:inline-block; padding:6px 20px; border-radius:30px; background:rgba(15,15,18,.75); font:900 32px Inter; color:#fff; }}
      .snow {{ position:absolute; inset:0; pointer-events:none; }}
      .fl {{ position:absolute; top:0; border-radius:50%; background:#fff; }}
      .wm {{ position:absolute; right:40px; top:250px; width:200px; padding:8px 12px; background:#fff; border-radius:14px; box-shadow:0 6px 20px rgba(0,0,0,.3); z-index:20; }}
      .wm img {{ display:block; width:100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
      <div id="facewrap"><video id="face" class="clip" src="taglio_hd.mp4" data-start="0" data-duration="{VID}" data-track-index="1" muted playsinline></video>{HAT}</div>
{chr(10).join(hosts)}
{chr(10).join(ov_html)}
{sub_html}
      <div id="snow" class="clip snow" data-start="0" data-duration="{TOTAL}" data-track-index="11" data-layout-allow-occlusion="true">{"".join(snow_html)}</div>
      <div id="wm" class="clip wm" data-start="6.62" data-duration="{72.25 - 6.62:.2f}" data-track-index="9"><img src="assets/logo.png" alt="Risparmia Facile"></div>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join(zoom_js)}
      {chr(10).join(ov_js)}
      {chr(10).join(snow_js)}
      {chr(10).join(hat_js)}
      {sub_js}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open("index.html", "w").write(idx)
cues = [dict(t=a, n="whoosh", v=.5) for _, a, _ in FS] + [dict(t=a + .02, n="impact", v=.4) for a, *_ in TITLES] + \
       [dict(t=a, n="pop", v=.35) for a, *_ in LIST] + [dict(t=0.02, n="news", v=.45), dict(t=2.2, n="lockclick", v=.5), dict(t=3.45, n="fuse", v=.35), dict(t=5.0, n="buzz", v=.4), dict(t=5.0, n="ring", v=.3)] + [dict(t=a, n="click", v=.35) for a, *_ in SEC] + [
       dict(t=12.9 + .4, n="pop", v=.35), dict(t=12.9 + 2.4, n="tics", v=.35), dict(t=12.9 + 6.85, n="stamp", v=.45),
       dict(t=23.42, n="impact", v=.4), dict(t=21.86, n="clock", v=.3), dict(t=25.75, n="chime", v=.45), dict(t=27.85, n="chime", v=.45),
       dict(t=33.65, n="pop", v=.35), dict(t=35.65, n="pop", v=.35), dict(t=40.62, n="pop", v=.35),
       dict(t=46.3, n="sparkle", v=.35), dict(t=47.5, n="thud", v=.35), dict(t=47.8, n="thud", v=.35), dict(t=48.1, n="thud", v=.35),
       dict(t=54.2, n="notif", v=.35), dict(t=55.0, n="notif", v=.35), dict(t=56.5, n="pop", v=.35), dict(t=57.43, n="pop", v=.35),
       dict(t=58.73, n="pop", v=.35), dict(t=60.9, n="pop", v=.35), dict(t=61.95, n="pop", v=.35), dict(t=63.0, n="halfring", v=.3),
       dict(t=69.5, n="pop", v=.4)]
json.dump(dict(total=TOTAL, cues=cues), open("sfx.json", "w"), indent=1)
print("sottotitoli", len(subs), "durata", TOTAL)
