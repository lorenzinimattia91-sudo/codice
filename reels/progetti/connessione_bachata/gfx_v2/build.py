#!/usr/bin/env python3
"""Grafiche animate v2: sostituiscono le 9 schermate di solo testo della v1 (stessi tempi della voce)."""
W, H = 1080, 1920
GOLD, RED, WHITE, GREY = "#FFC23B", "#E3262F", "#FFFFFF", "#BDBDBD"
# (inizio nel reel, durata, nome grafica, righe [(t_assoluto, testo, stile, colore)])
CARDS = [
 (2.2, 4.35, "contact", [(2.25, "È ciò che accade", "i", WHITE), (2.85, "ATTRAVERSO IL CONTATTO", "b", GOLD), (4.33, "Quando balliamo Bachata,", "i", WHITE), (5.59, "siamo abituati a pensare…", "i", GREY)]),
 (9.0, 5.2, "spark", [(9.05, "Ma c'è qualcosa che viene prima…", "i", WHITE), (11.25, "LA CONNESSIONE", "b", GOLD), (12.6, "E non è una sola.", "i", WHITE)]),
 (14.2, 3.0, "triad", [(14.2, "Connessione con…", "i", GREY)]),
 (23.6, 7.1, "rise", [(23.65, "Il suolo ci restituisce energia", "i", WHITE), (27.0, "attraversa il corpo, si organizza nel movimento", "s", GREY), (29.4, "COMUNICAZIONE", "b", GOLD)]),
 (37.7, 6.5, "noforce", [(37.75, "L'intenzione arriva al partner.", "i", WHITE), (39.85, "Ma attenzione:", "i", GREY)]),
 (53.2, 4.8, "music", [(53.25, "E POI… LA MUSICA", "b", GOLD), (54.25, "Non basta andare a tempo.", "i", WHITE), (55.4, "Bisogna ascoltare ciò che suggerisce.", "s", GREY)]),
 (62.4, 2.6, "accordion", [(62.45, "È qui che entra in gioco", "i", WHITE), (63.4, "L'EFFETTO FISARMONICA", "b", GOLD)]),
 (76.6, 3.0, "chain", [(76.65, "E quando tutto questo si integra…", "i", WHITE), (78.2, "SUCCEDE QUALCOSA DI DIVERSO", "b", GOLD)]),
 (93.8, 2.6, "venn", [(93.85, "SENTIRE · INTERPRETARE", "b", WHITE), (95.7, "DIVENTARE MOVIMENTO", "b", GOLD)]),
 (96.4, 4.2, "versus", [(96.45, "La differenza tra", "i", GREY), (98.75, "e imparare davvero", "i", WHITE)]),
]

def fig(i, x, gy, s=1.0, col="#F4EDE4", face=1):
    """sagoma stilizzata: x = centro, gy = suolo, face = 1 guarda a destra, -1 a sinistra"""
    h = 300 * s; hx = x; top = gy - h
    sw = 20 * s
    return f'''<g id="{i}" stroke="{col}" stroke-width="{sw:.0f}" stroke-linecap="round" fill="none">
      <circle cx="{hx}" cy="{top+28*s:.0f}" r="{26*s:.0f}" fill="{col}" stroke="none"/>
      <line x1="{hx}" y1="{top+64*s:.0f}" x2="{hx}" y2="{top+170*s:.0f}"/>
      <line x1="{hx}" y1="{top+170*s:.0f}" x2="{hx-28*s:.0f}" y2="{gy}"/>
      <line x1="{hx}" y1="{top+170*s:.0f}" x2="{hx+28*s:.0f}" y2="{gy}"/>
      <line id="{i}-arm" x1="{hx}" y1="{top+80*s:.0f}" x2="{hx+face*95*s:.0f}" y2="{top+120*s:.0f}"/>
      <line x1="{hx}" y1="{top+80*s:.0f}" x2="{hx-face*40*s:.0f}" y2="{top+150*s:.0f}"/>
    </g>'''

def svg(inner, h=620):
    return f'<svg class="g" width="{W}" height="{h}" viewBox="0 0 {W} {h}">{inner}</svg>'

def gfx(kind, c, t0, d):
    """ritorna (html, js) con tempi relativi all'inizio della scena (t0 = 0)"""
    A = lambda t: round(t, 2)
    if kind == "spark":
        h = svg(f'''<defs><radialGradient id="{c}gl"><stop offset="0" stop-color="{GOLD}" stop-opacity=".9"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient></defs>
          <line x1="0" y1="560" x2="1080" y2="560" stroke="rgba(255,255,255,.18)" stroke-width="4"/>
          {fig(c+"a", 330, 560)}{fig(c+"b", 750, 560, face=-1)}
          <path id="{c}th" d="M425 380 C 500 330, 580 430, 655 380" stroke="{GOLD}" stroke-width="8" fill="none" stroke-dasharray="300" stroke-dashoffset="300"/>
          <circle id="{c}glow" cx="540" cy="380" r="120" fill="url(#{c}gl)" opacity="0"/>''')
        js = (f'tl.fromTo("#{c}a",{{x:-260,opacity:0}},{{x:0,opacity:1,duration:.7,ease:"power3.out"}},0.05);'
              f'tl.fromTo("#{c}b",{{x:260,opacity:0}},{{x:0,opacity:1,duration:.7,ease:"power3.out"}},0.05);'
              f'tl.to("#{c}th",{{strokeDashoffset:0,duration:.9,ease:"power2.inOut"}},1.0);'
              f'tl.fromTo("#{c}glow",{{opacity:0,scale:.3,transformOrigin:"540px 380px"}},{{opacity:1,scale:1.3,duration:.6,ease:"back.out(2)"}},{A(2.25)});'
              f'tl.to("#{c}glow",{{scale:1,opacity:.6,duration:.8,yoyo:true,repeat:3,ease:"sine.inOut"}},{A(2.9)});')
        return h, js
    if kind == "triad":
        nodes = [("SUOLO", 270, 520, 0.6, GOLD), ("MUSICA", 540, 120, 1.4, WHITE), ("PARTNER", 810, 520, 2.4, RED)]
        inner = f'<path id="{c}tri" d="M270 520 L540 120 L810 520 Z" stroke="rgba(255,194,59,.6)" stroke-width="6" fill="none" stroke-dasharray="1500" stroke-dashoffset="1500"/>'
        js = f'tl.to("#{c}tri",{{strokeDashoffset:0,duration:2.4,ease:"none"}},0.3);'
        for k, (lab, x, y, t, col) in enumerate(nodes):
            inner += (f'<g id="{c}n{k}"><circle cx="{x}" cy="{y}" r="74" fill="#111" stroke="{col}" stroke-width="8"/>'
                      f'<text x="{x}" y="{y+14}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="{col}">{lab}</text></g>')
            js += f'tl.fromTo("#{c}n{k}",{{scale:0,transformOrigin:"{x}px {y}px"}},{{scale:1,duration:.4,ease:"back.out(2.2)"}},{t});'
        return svg(inner), js
    if kind == "rise":
        pts = [(540, 560), (520, 470), (540, 400), (540, 330), (540, 290), (635, 300)]
        inner = (f'<rect x="140" y="556" width="800" height="10" rx="5" fill="{GOLD}" opacity=".35" id="{c}gr"/>{fig(c+"f", 540, 560, 1.05)}'
                 f'<path id="{c}en" d="M540 560 L520 470 L540 400 L540 330 L540 290 L635 300" stroke="{GOLD}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" fill="none" stroke-dasharray="520" stroke-dashoffset="520" style="filter:drop-shadow(0 0 14px {GOLD})"/>')
        js = f'tl.fromTo("#{c}gr",{{scaleX:0,transformOrigin:"540px 560px"}},{{scaleX:1,duration:.6,ease:"power3.out"}},0.05);'
        js += f'tl.fromTo("#{c}f",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.5}},0.1);'
        js += f'tl.to("#{c}en",{{strokeDashoffset:0,duration:3.4,ease:"power1.inOut"}},1.0);'
        for k, (x, y) in enumerate(pts):
            inner += f'<circle id="{c}j{k}" cx="{x}" cy="{y}" r="16" fill="{GOLD}"/>'
            js += f'tl.fromTo("#{c}j{k}",{{scale:0,transformOrigin:"{x}px {y}px"}},{{scale:1,duration:.3,ease:"back.out(3)"}},{A(1.0+k*0.65)});'
        for k in range(3):
            inner += f'<circle id="{c}w{k}" cx="660" cy="300" r="40" fill="none" stroke="{GOLD}" stroke-width="5" opacity="0"/>'
            js += f'tl.fromTo("#{c}w{k}",{{scale:.3,opacity:1,transformOrigin:"660px 300px"}},{{scale:4,opacity:0,duration:1.3,ease:"power2.out"}},{A(5.6+k*0.4)});'
        return svg(inner), js
    if kind == "noforce":
        inner = f'{fig(c+"a", 300, 330, .8)}{fig(c+"b", 780, 330, .8, face=-1)}<circle id="{c}dot" cx="376" cy="190" r="18" fill="{GOLD}" style="filter:drop-shadow(0 0 16px {GOLD})"/>'
        js = (f'tl.fromTo("#{c}a,#{c}b",{{opacity:0}},{{opacity:1,duration:.4}},0.05);'
              f'tl.fromTo("#{c}dot",{{x:0,opacity:0}},{{x:330,opacity:1,duration:1.4,ease:"power2.inOut"}},0.4);'
              f'tl.to("#{c}b",{{keyframes:{{x:[0,12,-6,0]}},duration:.5}},1.8);')
        for k, (w, t) in enumerate([("SPINGERE", 3.5), ("TIRARE", 4.05), ("IMPORRE", 5.05)]):
            x = 60 + k * 330
            inner += (f'<g id="{c}c{k}"><rect x="{x}" y="420" width="300" height="110" rx="26" fill="#1C1C1C" stroke="rgba(255,255,255,.25)" stroke-width="3"/>'
                      f'<text x="{x+150}" y="490" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#fff">{w}</text>'
                      f'<g id="{c}x{k}" stroke="{RED}" stroke-width="12" stroke-linecap="round"><line x1="{x+40}" y1="440" x2="{x+260}" y2="510"/><line x1="{x+260}" y1="440" x2="{x+40}" y2="510"/></g></g>')
            js += (f'tl.fromTo("#{c}c{k}",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.35,ease:"back.out(1.8)"}},{A(t-0.2)});'
                   f'tl.fromTo("#{c}x{k}",{{scale:2.5,opacity:0,transformOrigin:"{x+150}px 475px"}},{{scale:1,opacity:1,duration:.22,ease:"power4.in"}},{A(t+0.15)});')
        return svg(inner), js
    if kind == "music":
        inner, js = "", ""
        for k in range(13):
            x = 150 + k * 65
            inner += f'<rect id="{c}b{k}" x="{x}" y="200" width="40" height="300" rx="20" fill="{GOLD if k % 4 == 1 else WHITE}" opacity=".9"/>'
            js += (f'tl.fromTo("#{c}b{k}",{{scaleY:.15,transformOrigin:"{x+20}px 350px"}},{{scaleY:{0.3 + (k * 37 % 10) / 14:.2f},duration:{0.25 + (k % 3) * 0.08:.2f},'
                   f'yoyo:true,repeat:{int(4.8 / (0.25 + (k % 3) * 0.08))},ease:"sine.inOut"}},{A(0.05 + k * 0.03)});')
        inner += f'<path id="{c}wv" d="M80 560 Q 200 500 320 560 T 560 560 T 800 560 T 1040 560" stroke="{GOLD}" stroke-width="6" fill="none" stroke-dasharray="1100" stroke-dashoffset="1100"/>'
        js += f'tl.to("#{c}wv",{{strokeDashoffset:0,duration:2.2,ease:"none"}},{A(2.2)});'
        return svg(inner), js
    if kind == "accordion":
        zz = " ".join(f"L {420 + k*30} {300 + (60 if k % 2 else -60)}" for k in range(1, 8))
        inner = (f'{fig(c+"a", 300, 520, .9)}{fig(c+"b", 780, 520, .9, face=-1)}'
                 f'<path id="{c}bel" d="M 386 300 {zz} L 694 300" stroke="{GOLD}" stroke-width="10" fill="none" stroke-linejoin="round"/>'
                 f'<text id="{c}t1" x="540" y="150" text-anchor="middle" font-family="Inter" font-weight="900" font-size="44" fill="{RED}">TENSIONE</text>'
                 f'<text id="{c}t2" x="540" y="150" text-anchor="middle" font-family="Inter" font-weight="900" font-size="44" fill="{GOLD}">COMPRESSIONE</text>')
        js = (f'tl.fromTo("#{c}bel",{{scaleX:1,transformOrigin:"540px 300px"}},{{scaleX:.45,duration:.6,yoyo:true,repeat:3,ease:"sine.inOut"}},0.1);'
              f'tl.fromTo("#{c}a",{{x:0}},{{x:85,duration:.6,yoyo:true,repeat:3,ease:"sine.inOut"}},0.1);'
              f'tl.fromTo("#{c}b",{{x:0}},{{x:-85,duration:.6,yoyo:true,repeat:3,ease:"sine.inOut"}},0.1);'
              f'tl.fromTo("#{c}t1",{{opacity:1}},{{opacity:0,duration:.3,yoyo:true,repeat:3}},0.1);'
              f'tl.fromTo("#{c}t2",{{opacity:0}},{{opacity:1,duration:.3,yoyo:true,repeat:3}},0.1);')
        return svg(inner), js
    if kind == "chain":
        inner = ""
        js = ""
        for k in range(3):
            x = 120 + k * 300
            inner += (f'<g id="{c}k{k}"><rect x="{x}" y="260" width="240" height="120" rx="24" fill="#1C1C1C" stroke="rgba(255,255,255,.3)" stroke-width="3"/>'
                      f'<text x="{x+120}" y="333" text-anchor="middle" font-family="Inter" font-weight="800" font-size="36" fill="#fff">azione {k+1}</text></g>')
            js += f'tl.fromTo("#{c}k{k}",{{y:50,opacity:0}},{{y:0,opacity:1,duration:.3,ease:"back.out(1.8)"}},{A(0.1+k*0.25)});'
            js += f'tl.to("#{c}k{k}",{{opacity:0,scale:.6,transformOrigin:"{x+120}px 320px",duration:.35}},1.55);'
        inner += f'<path id="{c}wv" d="M100 320 Q 230 200 360 320 T 620 320 T 880 320 T 1000 300" stroke="{GOLD}" stroke-width="14" stroke-linecap="round" fill="none" stroke-dasharray="1200" stroke-dashoffset="1200" style="filter:drop-shadow(0 0 14px {GOLD})"/>'
        js += f'tl.to("#{c}wv",{{strokeDashoffset:0,duration:1.0,ease:"power2.out"}},1.6);'
        return svg(inner), js
    if kind == "venn":
        inner = (f'<circle id="{c}a" cx="400" cy="320" r="190" fill="rgba(255,255,255,.08)" stroke="#fff" stroke-width="6"/>'
                 f'<circle id="{c}b" cx="680" cy="320" r="190" fill="rgba(227,38,47,.12)" stroke="{RED}" stroke-width="6"/>'
                 f'<text id="{c}t" x="540" y="335" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="{GOLD}">NOI</text>')
        js = (f'tl.fromTo("#{c}a",{{x:-260,opacity:0}},{{x:0,opacity:1,duration:.8,ease:"power3.out"}},0.05);'
              f'tl.fromTo("#{c}b",{{x:260,opacity:0}},{{x:0,opacity:1,duration:.8,ease:"power3.out"}},0.05);'
              f'tl.fromTo("#{c}t",{{scale:0,transformOrigin:"540px 320px"}},{{scale:1.2,duration:.4,ease:"back.out(3)"}},1.0);')
        return svg(inner), js
    if kind == "versus":
        inner = (f'<g id="{c}l"><rect x="80" y="160" width="420" height="300" rx="30" fill="#1C1C1C" stroke="rgba(255,255,255,.25)" stroke-width="3"/>'
                 f'<text x="290" y="290" text-anchor="middle" font-family="Inter" font-weight="900" font-size="50" fill="{GREY}">ESEGUIRE</text>'
                 f'<text x="290" y="360" text-anchor="middle" font-family="Inter" font-weight="700" font-size="32" fill="{GREY}">1 · 2 · 3 … 5 · 6 · 7</text></g>'
                 f'<g id="{c}r"><rect x="580" y="160" width="420" height="300" rx="30" fill="#2A1A05" stroke="{GOLD}" stroke-width="5"/>'
                 f'<text x="790" y="290" text-anchor="middle" font-family="Inter" font-weight="900" font-size="50" fill="{GOLD}">ABITARE</text>'
                 f'<path d="M640 370 Q 715 320 790 370 T 940 370" stroke="{GOLD}" stroke-width="8" fill="none"/></g>'
                 f'<text id="{c}vs" x="540" y="325" text-anchor="middle" font-family="Playfair Display" font-style="italic" font-size="52" fill="#fff">vs</text>')
        js = (f'tl.fromTo("#{c}l",{{x:-300,opacity:0}},{{x:0,opacity:1,duration:.5,ease:"power3.out"}},1.3);'
              f'tl.fromTo("#{c}vs",{{opacity:0}},{{opacity:1,duration:.3}},1.8);'
              f'tl.to("#{c}l",{{opacity:.35,duration:.4}},3.4);'
              f'tl.fromTo("#{c}r",{{x:300,opacity:0}},{{x:0,opacity:1,duration:.5,ease:"power3.out"}},3.4);')
        return svg(inner), js
    if kind == "contact":  # due sagome, le mani si toccano, l'energia passa attraverso il contatto
        inner = (f'<defs><radialGradient id="{c}gl"><stop offset="0" stop-color="{GOLD}" stop-opacity=".95"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient></defs>'
                 f'<line x1="60" y1="560" x2="1020" y2="560" stroke="rgba(255,194,59,.35)" stroke-width="6"/>'
                 f'{fig(c+"a", 400, 560)}{fig(c+"b", 680, 560, face=-1)}'
                 f'<circle id="{c}glow" cx="540" cy="380" r="140" fill="url(#{c}gl)"/>'
                 f'<path id="{c}en" d="M372 560 L400 430 L400 324 L495 380 L585 380 L680 324 L680 430 L708 560" stroke="{GOLD}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" fill="none" stroke-dasharray="900" stroke-dashoffset="900" style="filter:drop-shadow(0 0 14px {GOLD})"/>')
        for k in range(3):
            inner += f'<circle id="{c}w{k}" cx="540" cy="380" r="40" fill="none" stroke="{GOLD}" stroke-width="5" opacity="0"/>'
        js = (f'tl.fromTo("#{c}a",{{x:-120,opacity:0}},{{x:0,opacity:1,duration:.5,ease:"power3.out"}},0.0);'
              f'tl.fromTo("#{c}b",{{x:120,opacity:0}},{{x:0,opacity:1,duration:.5,ease:"power3.out"}},0.0);'
              f'tl.fromTo("#{c}glow",{{scale:0,opacity:0,transformOrigin:"540px 380px"}},{{scale:1,opacity:1,duration:.4,ease:"back.out(2.5)"}},0.45);'
              f'tl.to("#{c}en",{{strokeDashoffset:0,duration:1.6,ease:"power1.inOut"}},0.65);'
              f'tl.to("#{c}b",{{keyframes:{{x:[0,10,-6,0]}},duration:.5}},2.1);')
        for k in range(3):
            js += f'tl.fromTo("#{c}w{k}",{{scale:.3,opacity:1,transformOrigin:"540px 380px"}},{{scale:4,opacity:0,duration:1.2,ease:"power2.out"}},{A(1.2+k*0.5)});'
        return svg(inner), js
    return "", ""

def main():
    tot = sum(d for _, d, _, _ in CARDS)
    hosts, js_all, t = [], [], 0.0
    for n, (a, d, kind, lines) in enumerate(CARDS):
        c = f"c{n}"
        gh, gjs = gfx(kind, c, a, d)
        rows = ""
        y = 1060
        for k, (lt, tx, st, col) in enumerate(lines):
            fs = int(min({"b": 92, "i": 66, "s": 46}[st], 980 / (len(tx) * {"b": .64, "i": .46, "s": .5}[st])))
            fam = {"b": "Inter", "i": "Playfair Display", "s": "Inter"}[st]
            rows += (f'<div id="{c}l{k}" class="ln" style="top:{y}px;font-family:{fam};font-size:{fs}px;font-weight:{900 if st=="b" else 600};'
                     f'font-style:{"italic" if st=="i" else "normal"};color:{col}">{tx}</div>')
            js_all.append(f'tl.fromTo("#{c}l{k}",{{opacity:0,y:40,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.35,ease:"power3.out"}},{t + lt - a:.2f});')
            y += int(fs * 1.35)
        bg = ["#3A0508", "#2A1A05"][n % 2]
        hosts.append(f'''<div id="{c}" class="clip sc" data-start="{t:.2f}" data-duration="{d:.2f}" data-track-index="1"
   style="background:radial-gradient(120% 80% at 50% 38%, {bg} 0%, #000 75%)">
  <div class="gwrap">{gh}</div>
  <svg class="conn" width="1080" height="130"><path id="{c}cn" d="M 540 4 C 680 30, 400 70, 560 96 S 520 120, 540 126" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="6" stroke-dasharray="14 12" /></svg>
  {rows}</div>''')
        js_all.append(f'tl.fromTo("#{c} .gwrap",{{scale:1}},{{scale:1.04,duration:{d},ease:"none"}},{t:.2f});')
        js_all.append(f'tl.fromTo("#{c}cn",{{opacity:0}},{{opacity:1,duration:.4}},{t + .2:.2f});')
        js_all.append(gjs.replace("},", "},").replace(f'}},', '},') if False else "")
        # sposta i tempi della grafica all'inizio della scena
        import re
        js_all.append(re.sub(r'\},(\d+(?:\.\d+)?)\);', lambda m: f'}},{float(m.group(1)) + t:.2f});', gjs))
        t += d
    html = f'''<!doctype html><html lang="it"><head><meta charset="UTF-8"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#000}}
#root{{position:relative;width:{W}px;height:{H}px}}
.sc{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;overflow:hidden}}
.gwrap{{position:absolute;left:0;top:300px;width:{W}px;height:620px;transform-origin:50% 60%;scale:1.3}}
.conn{{position:absolute;left:0;top:925px}}
.ln{{position:absolute;left:0;width:{W}px;text-align:center;white-space:nowrap;letter-spacing:-.01em}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{tot:.2f}" data-width="{W}" data-height="{H}">
{chr(10).join(hosts)}
</div>
<script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});
{chr(10).join(j for j in js_all if j)}
window.__timelines["main"]=tl;</script></body></html>'''
    open("index.html", "w").write(html)
    print("durata", round(tot, 2))

main()
