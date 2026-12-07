#!/usr/bin/env python3
"""Genera index.html + compositions/*.html del Reel faceless "storia bolletta" (stile preset faceless-ai).
Modifica COPIONE/SCENE qui sotto e rilancia:  python3 build.py
Testo: *parola* = parola chiave colorata (colore della riga, chiave "kw").
Stili riga: s = bastoni (Inter 700), i = corsivo con grazie (Playfair Italic), b = bastoni grande 900.
"""
import html
import json
import os

W, H = 1080, 1920
RED, GREEN, ORANGE, NEON, VIOLET = "#E3262F", "#1FA34A", "#F07A1A", "#39FF14", "#6B2BD9"
BG = {
    "white": ("#F4F3EF", "#111111", "radial-gradient(120% 80% at 50% 40%, #FFFFFF 0%, #ECEBE6 100%)"),
    "black": ("#000000", "#FFFFFF", "radial-gradient(110% 70% at 50% 45%, #141414 0%, #000000 100%)"),
    "teal": ("#06191B", "#FFFFFF", "radial-gradient(120% 80% at 50% 38%, #0E4A4F 0%, #072427 55%, #050B0D 100%)"),
}

# ---------------------------------------------------------------- copione
# ogni scena: sfondo, grafica opzionale, pagine di righe [(testo, stile, colore_kw)]
SCENE = [
    dict(id="s1", bg="white", gfx=dict(type="bill", amount=None, label="BOLLETTA LUCE E GAS"),
         pages=[[("Ogni mese", "s", None), ("apri la *bolletta*…", "i", RED), ("e incroci le dita.", "s", None)]]),
    dict(id="s2", bg="black", gfx=dict(type="bill", amount=162, label="LUCE E GAS · MARCO", dark=True),
         pages=[[("Marco faceva così.", "s", None)],
                [("Luce e gas:", "s", None), ("*162 euro*", "b", RED), ("al mese.", "i", None)],
                [("Pensava fosse", "s", None), ("*normale.*", "i", ORANGE)]]),
    dict(id="s3", bg="teal", gfx=dict(type="chips", items=["Offerte", "Call center", "Clausole", "Penali?"]),
         pages=[[("Ha provato a", "s", None), ("cambiare da solo.", "i", None)],
                [("Offerte.", "s", None), ("Call center.", "s", None), ("Clausole *piccolissime.*", "i", ORANGE)],
                [("Alla fine…", "i", None), ("ha *lasciato perdere.*", "s", RED)]]),
    dict(id="s4", bg="white", gfx=None,
         pages=[[("Il problema", "s", None), ("non era", "s", None), ("la bolletta.", "i", None)],
                [("Era non sapere", "s", None), ("*a chi chiedere.*", "i", VIOLET)]]),
    dict(id="s5", bg="black", gfx=dict(type="pin", title="Risparmia Facile", sub="Via Garibaldi 86 · Livorno"),
         pages=[[("Un giorno entra da", "s", None), ("*Risparmia Facile*", "b", RED)],
                [("via Garibaldi 86,", "s", None), ("Livorno.", "i", None)],
                [("Con la bolletta", "s", None), ("in mano.", "i", None)]]),
    dict(id="s6", bg="teal", gfx=dict(type="timer", label="5 min"),
         pages=[[("*Cinque minuti.*", "b", NEON)],
                [("Un confronto", "s", None), ("vero.", "i", None)],
                [("Nessun *vincolo.*", "s", GREEN)]]),
    dict(id="s7", bg="black", gfx=dict(type="bill", amount=162, to=112, label="LUCE E GAS · MARCO", dark=True),
         pages=[[("Oggi paga", "s", None), ("*112 euro.*", "b", NEON)],
                [("*50 euro* al mese.", "s", NEON)],
                [("*600 euro*", "b", NEON), ("all'anno.", "i", None)]]),
    dict(id="s8", bg="white", gfx=dict(type="card", title="RISPARMIA FACILE", sub="Luce · Gas · Telefonia",
                                        foot="Via Garibaldi 86, Livorno"),
         pages=[[("Porta la tua bolletta", "s", None), ("da *Risparmia Facile.*", "i", RED)],
                [("Ti diciamo quanto", "s", None), ("puoi risparmiare.", "i", None), ("*Gratis.*", "b", GREEN)],
                [("E la prossima volta", "s", None), ("che apri la bolletta…", "i", None), ("*sorridi.*", "b", ORANGE)]]),
]

WPS = 3.2          # parole al secondo di lettura (ritmo voce)
LINE_GAP = 0.18    # pausa dopo ogni riga
PAGE_HOLD = 0.45   # pausa a fine pagina
SIZES = {"s": 78, "i": 92, "b": 120}


def esc(s):
    return html.escape(s, quote=True)


def rich(text, kw):
    out, parts = [], text.split("*")
    for k, p in enumerate(parts):
        for w in p.split(" "):
            if not w:
                continue
            cls = "w kw" if (k % 2 and kw) else "w"
            st = f' style="color:{kw}"' if (k % 2 and kw) else ""
            if k % 2 and kw == NEON:
                st = f' style="color:{kw};text-shadow:0 0 24px rgba(57,255,20,.65)"'
            glue = bool(out) and w[0] in "….,:;!?"
            out.append(("" if glue or not out else " ") + f'<span class="{cls}"{st}>{esc(w)}</span>')
    return "".join(out)


def nwords(t):
    return len(t.replace("*", "").split())


def plain(t):
    return t.replace("*", "")


def fit_size(text, style):
    base = SIZES[style]
    ratio = {"s": 0.56, "i": 0.47, "b": 0.60}[style]
    return int(min(base, 740 / max(len(plain(text)) * ratio, 1)))


def gfx_html(sid, g, ink, dark):
    if not g:
        return "", ""
    t = g["type"]
    card_bg = "#16181A" if dark else "#FFFFFF"
    card_ink = "#FFFFFF" if dark else "#111111"
    js = ""
    if t == "bill":
        amt = g.get("amount")
        amount_html = (f'<div id="{sid}-amt" class="amt">0,00 €</div>' if amt is not None else
                       f'<div id="{sid}-amt" class="amt q">? ? ?</div>')
        to_html = ""
        if g.get("to"):
            to_html = f'<div id="{sid}-strike" class="strike"></div><div id="{sid}-to" class="amt to">{g["to"]},00 €</div>'
        h = f'''
  <div id="{sid}-gfx" class="gfx bill" style="background:{card_bg};color:{card_ink}">
    <div class="bill-head"><span class="dot"></span>{esc(g["label"])}</div>
    <div class="bar" style="width:78%"></div><div class="bar" style="width:62%"></div><div class="bar" style="width:70%"></div>
    <div class="bill-tot">Totale da pagare</div>
    <div class="amt-wrap{' two' if g.get('to') else ''}">{amount_html}{to_html}</div>
  </div>'''
        js = f'tl.fromTo("#{sid}-gfx",{{y:80,opacity:0,rotation:-4,scale:.9}},{{y:0,opacity:1,rotation:-2,scale:1,duration:.6,ease:"back.out(1.6)"}},0.15);\n'
        js += f'tl.to("#{sid}-gfx",{{y:-18,duration:6,ease:"sine.inOut"}},0.8);\n'
        if amt is not None:
            start_v = amt if g.get("to") else 0
            js += (f'(function(){{const el=document.querySelector("#{sid}-amt");const o={{v:{start_v}}};'
                   f'tl.to(o,{{v:{amt},duration:{0.01 if g.get("to") else 1.6},ease:"power2.out",onUpdate:()=>{{el.textContent=Math.round(o.v)+",00 €";}}}},0.5);'
                   f'el.textContent="{start_v},00 €";}})();\n')
        else:
            js += f'tl.fromTo("#{sid}-amt",{{opacity:.2}},{{opacity:1,duration:.5,yoyo:true,repeat:5,ease:"sine.inOut"}},0.6);\n'
        if g.get("to"):
            js += f'tl.fromTo("#{sid}-strike",{{scaleX:0}},{{scaleX:1,duration:.35,ease:"power3.out"}},1.0);\n'
            js += f'tl.to("#{sid}-amt",{{opacity:.35,duration:.3}},1.2);\n'
            js += f'tl.fromTo("#{sid}-to",{{opacity:0,y:30,scale:.6}},{{opacity:1,y:0,scale:1,duration:.5,ease:"back.out(2)"}},1.3);\n'
        return h, js
    if t == "chips":
        pos = [(-250, -150, -8), (230, -170, 6), (-200, 120, 5), (240, 110, -7)]
        chips = "".join(
            f'<div id="{sid}-c{i}" class="chip" style="left:{540 + x - 150}px;top:{560 + y - 45}px">{esc(it)}</div>'
            for i, (it, (x, y, r)) in enumerate(zip(g["items"], pos)))
        svg = (f'<svg id="{sid}-dash" class="dash" width="1080" height="1100" viewBox="0 0 1080 1100">'
               f'<path id="{sid}-path" d="M 290 415 C 520 300, 560 520, 770 395 S 520 760, 340 680 S 700 600, 780 665" '
               f'fill="none" stroke="rgba(255,255,255,.55)" stroke-width="5" stroke-dasharray="14 14"/></svg>')
        h = f'<div id="{sid}-gfx" class="gfx-free">{svg}{chips}</div>'
        js = f'tl.fromTo("#{sid}-path",{{strokeDashoffset:1400,opacity:0}},{{strokeDashoffset:0,opacity:1,duration:3.5,ease:"none"}},0.3);\n'
        for i, (_, _, r) in enumerate(pos[:len(g["items"])]):
            js += (f'tl.fromTo("#{sid}-c{i}",{{scale:0,opacity:0,rotation:0}},{{scale:1,opacity:1,rotation:{r},duration:.45,'
                   f'ease:"back.out(2.2)"}},{0.4 + i * 0.7});\n')
            js += f'tl.fromTo("#{sid}-c{i}",{{y:0}},{{y:{-14 if i % 2 else 14},duration:3,ease:"sine.inOut"}},{0.9 + i * 0.7});\n'
        return h, js
    if t == "pin":
        h = f'''
  <div id="{sid}-gfx" class="gfx-free">
    <div id="{sid}-ring" class="ring"></div>
    <svg id="{sid}-pin" class="pin" viewBox="0 0 120 160" width="170" height="226">
      <path d="M60 4C30 4 8 27 8 56c0 38 52 96 52 96s52-58 52-96C112 27 90 4 60 4z" fill="{RED}"/>
      <circle cx="60" cy="56" r="20" fill="#fff"/></svg>
    <div id="{sid}-lab" class="pinlab"><b>{esc(g["title"])}</b><span>{esc(g["sub"])}</span></div>
  </div>'''
        js = (f'tl.fromTo("#{sid}-pin",{{y:-260,opacity:0}},{{y:0,opacity:1,duration:.7,ease:"bounce.out"}},0.2);\n'
              f'tl.fromTo("#{sid}-ring",{{scale:.2,opacity:.9}},{{scale:2.4,opacity:0,duration:1.4,ease:"power2.out",repeat:3}},0.85);\n'
              f'tl.fromTo("#{sid}-lab",{{y:30,opacity:0,filter:"blur(10px)"}},{{y:0,opacity:1,filter:"blur(0px)",duration:.45,ease:"power3.out"}},0.9);\n')
        return h, js
    if t == "timer":
        h = f'''
  <div id="{sid}-gfx" class="gfx-free">
    <svg class="timer" viewBox="0 0 300 300" width="380" height="380">
      <circle cx="150" cy="150" r="128" fill="none" stroke="rgba(255,255,255,.15)" stroke-width="18"/>
      <circle id="{sid}-arc" cx="150" cy="150" r="128" fill="none" stroke="{NEON}" stroke-width="18"
        stroke-linecap="round" stroke-dasharray="804" stroke-dashoffset="804" transform="rotate(-90 150 150)"/>
    </svg>
    <div id="{sid}-tlab" class="tlab">{esc(g["label"])}</div>
  </div>'''
        js = (f'tl.fromTo("#{sid}-gfx",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"back.out(1.8)"}},0.1);\n'
              f'tl.fromTo("#{sid}-arc",{{strokeDashoffset:804}},{{strokeDashoffset:0,duration:2.4,ease:"power1.inOut"}},0.3);\n')
        return h, js
    if t == "card":
        h = f'''
  <div id="{sid}-gfx" class="gfx shop">
    <div class="shop-t">{esc(g["title"])}</div>
    <div class="shop-s">{esc(g["sub"])}</div>
    <div class="shop-f"><span class="pdot"></span>{esc(g["foot"])}</div>
  </div>'''
        js = (f'tl.fromTo("#{sid}-gfx",{{y:60,opacity:0,scale:.92}},{{y:0,opacity:1,scale:1,duration:.6,ease:"back.out(1.6)"}},0.15);\n'
              f'tl.to("#{sid}-gfx",{{rotation:-1.5,duration:5,ease:"sine.inOut"}},0.8);\n')
        return h, js
    return "", ""


def build_scene(sc):
    sid = sc["id"]
    ground, ink, grad = BG[sc["bg"]]
    dark = sc["bg"] != "white"
    gh, gjs = gfx_html(sid, sc.get("gfx"), ink, dark)
    has_g = bool(gh)
    first = sc is SCENE[0]
    t = 0.0 if first else (0.35 if not has_g else 0.6)
    lines_html, js = [], []
    li = 0
    for p_i, page in enumerate(sc["pages"]):
        sizes = [fit_size(tx, st) for tx, st, _ in page]
        heights = [int(s * 1.18) for s in sizes]
        block = sum(heights)
        center = 1030 if has_g else 760
        y = center - block // 2
        p_start = t
        starts = []
        for (tx, st, kw), s, hh in zip(page, sizes, heights):
            starts.append((t, tx, st, kw, s, hh, y))
            y += hh
            t += 0.25 + nwords(tx) / WPS + LINE_GAP
        p_end = t + PAGE_HOLD
        for (ls, tx, st, kw, s, hh, yy) in starts:
            lid = f"{sid}-l{li}"
            li += 1
            fam = "'Playfair Display Italic', serif" if st == "i" else "Inter, sans-serif"
            weight = {"s": 700, "i": 600, "b": 900}[st]
            fs = "italic" if st == "i" else "normal"
            ls_ = "-0.01em" if st == "i" else "-0.035em"
            lines_html.append(
                f'  <div id="{lid}" class="clip line" data-start="{ls:.2f}" data-duration="{p_end - ls:.2f}" '
                f'data-track-index="2" style="top:{yy}px;font-size:{s}px;font-family:{fam};font-weight:{weight};'
                f'font-style:{fs};letter-spacing:{ls_};color:{ink}"><div class="in">{rich(tx, kw)}</div></div>')
            if first and li == 1:
                pass  # first line already on screen at frame 0 (thumbnail)
            else:
              js.append(f'tl.fromTo("#{lid} .w",{{opacity:0,filter:"blur(14px)",y:26,scale:1.08}},'
                      f'{{opacity:1,filter:"blur(0px)",y:0,scale:1,duration:.24,ease:"power3.out",stagger:{min(0.32, 1 / WPS):.2f}}},{ls:.2f});')
            if not (sc is SCENE[-1] and p_i == len(sc["pages"]) - 1):
              js.append(f'tl.fromTo("#{lid} .in",{{opacity:1,filter:"blur(0px)",y:0}},'
                      f'{{opacity:0,filter:"blur(12px)",y:-30,duration:.18,ease:"power2.in"}},{p_end - 0.2:.2f});')
        t = p_end + 0.1
    dur = round(t + 0.1, 2)
    body = "\n".join(lines_html)
    jsall = "\n".join(js)
    return dur, f'''<template>
  <style>
    #root {{ position:absolute; inset:0; overflow:hidden; background:{ground}; }}
    #{sid}-bg {{ position:absolute; inset:-6%; background:{grad}; }}
    #{sid}-flash {{ position:absolute; inset:0; background:#FFF6E0; pointer-events:none; }}
    .line {{ position:absolute; left:0; width:{W}px; text-align:center; line-height:1.1; white-space:nowrap; }}
    .line .in {{ display:inline-block; }}
    .line .w {{ display:inline-block; }}
    .gfx {{ position:absolute; left:{(W - 620) // 2}px; top:330px; width:620px; border-radius:34px; padding:40px 44px;
            box-shadow:0 30px 80px rgba(0,0,0,.35); font-family:Inter,sans-serif; }}
    .bill-head {{ font-weight:900; font-size:30px; letter-spacing:.08em; display:flex; align-items:center; gap:14px; margin-bottom:26px; }}
    .bill-head .dot {{ width:22px; height:22px; border-radius:50%; background:{RED}; display:inline-block; }}
    .bar {{ height:16px; border-radius:8px; background:rgba(128,128,128,.28); margin:14px 0; }}
    .bill-tot {{ margin-top:28px; font-size:28px; opacity:.6; font-weight:700; }}
    .amt-wrap {{ position:relative; height:120px; }}
    .amt-wrap.two {{ height:230px; }}
    .amt {{ position:absolute; left:0; top:4px; font-size:96px; font-weight:900; letter-spacing:-.04em; color:{RED}; }}
    .amt.q {{ color:#5E5E5E; }}
    .amt.to {{ top:112px; color:{NEON}; text-shadow:0 0 26px rgba(57,255,20,.6); }}
    .strike {{ position:absolute; left:-6px; top:58px; width:410px; height:10px; background:{RED}; transform-origin:left center; border-radius:5px; }}
    .gfx-free {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; }}
    .dash {{ position:absolute; left:0; top:120px; }}
    .chip {{ position:absolute; width:300px; height:90px; border-radius:45px; background:rgba(255,255,255,.95); color:#0B2A2D;
             font:800 40px Inter,sans-serif; display:flex; align-items:center; justify-content:center; box-shadow:0 18px 50px rgba(0,0,0,.35); }}
    .pin {{ position:absolute; left:{W // 2 - 85}px; top:330px; }}
    .ring {{ position:absolute; left:{W // 2 - 60}px; top:540px; width:120px; height:40px; border-radius:50%; border:5px solid {RED}; }}
    .pinlab {{ position:absolute; left:{W // 2 - 300}px; top:610px; width:600px; text-align:center; color:#fff; font-family:Inter,sans-serif; }}
    .pinlab b {{ display:block; font-size:50px; font-weight:900; letter-spacing:-.02em; }}
    .pinlab span {{ display:block; font-size:34px; opacity:.75; margin-top:6px; font-weight:700; }}
    .timer {{ position:absolute; left:{W // 2 - 190}px; top:330px; }}
    .tlab {{ position:absolute; left:0; width:{W}px; top:475px; text-align:center; color:#fff; font:900 88px Inter,sans-serif; letter-spacing:-.04em; }}
    .shop {{ background:#111; color:#fff; text-align:center; }}
    .shop-t {{ font:900 64px Inter,sans-serif; letter-spacing:-.02em; color:{RED}; font-style:italic; }}
    .shop-s {{ font:700 34px Inter,sans-serif; opacity:.85; margin-top:10px; }}
    .shop-f {{ font:700 30px Inter,sans-serif; margin-top:24px; opacity:.75; display:flex; gap:12px; justify-content:center; align-items:center; }}
    .pdot {{ width:16px; height:16px; border-radius:50%; background:{RED}; display:inline-block; }}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
  <div id="{sid}-bg"></div>
{gh}
{body}
  <div id="{sid}-flash"></div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#{sid}-flash",{{opacity:{0 if sc is SCENE[0] else .85}}},{{opacity:0,duration:.28,ease:"power2.out"}},0);
    tl.fromTo("#{sid}-bg",{{scale:1.08}},{{scale:1,duration:{dur},ease:"none"}},0);
{gjs}
{jsall}
    window.__timelines["{sid}"] = tl;
  </script>
</template>
'''


def main():
    os.makedirs("compositions", exist_ok=True)
    hosts, t, timing = [], 0.0, []
    for sc in SCENE:
        dur, src = build_scene(sc)
        open(f"compositions/{sc['id']}.html", "w").write(src)
        hosts.append(f'      <div id="{sc["id"]}" data-composition-id="{sc["id"]}" data-composition-src="compositions/{sc["id"]}.html" '
                     f'data-start="{t:.2f}" data-duration="{dur:.2f}" data-track-index="1" data-track-kind="graphics" '
                     f'data-width="{W}" data-height="{H}"></div>')
        timing.append({"scene": sc["id"], "start": round(t, 2), "dur": dur,
                       "testo": [" ".join(plain(l[0]) for l in p) for p in sc["pages"]]})
        t += dur
    total = round(t, 2)
    fonts = "\n".join([
        "@font-face { font-family: 'Playfair Display Italic'; src: url('assets/fonts/PlayfairDisplay-Italic.ttf'); font-style: italic; font-weight: 400 900; }",
    ])
    idx = f'''<!doctype html>
<html lang="it">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      {fonts}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ margin:0; width:{W}px; height:{H}px; overflow:hidden; background:#000; }}
      #root {{ width:100%; height:100%; position:relative; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}">
{chr(10).join(hosts)}
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
'''
    open("index.html", "w").write(idx)
    json.dump(timing, open("timing.json", "w"), ensure_ascii=False, indent=1)
    print("durata totale", total, "s")


if __name__ == "__main__":
    main()
