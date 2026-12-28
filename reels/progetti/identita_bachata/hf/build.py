#!/usr/bin/env python3
"""Reel 2 "Less is more · Intenzione · Presenza" — tutto in HyperFrames: clip dell'utente + grafiche animate + voce + musica.
Tempi = assets/voce.wav (voce_final). Rilancia: python3 build.py && npx --yes hyperframes@0.10.17 render -o reel.mp4
"""
W, H = 1080, 1920
GOLD, RED, WHITE, GREY = "#FFC23B", "#E3262F", "#FFFFFF", "#BDBDBD"
TOTAL = 104.6

# line: (t_assoluto, testo, stile b|i|s, colore, flag) flag: "new" = nuova pagina (le righe prima escono), "strike" = barrata dopo 0.6 s
SCENES = [
 ("clip", 0.0, 2.0, 6, 0.3, 1.0, [(0.1, "Quando balli Bachata…", "i", WHITE, "")]),
 ("gfx", 2.0, 4.5, "eyes", [(2.0, "NON PENSARE A QUANTI TI GUARDANO", "b", WHITE, ""), (3.1, "PENSA A CHI HAI DAVANTI", "b", GOLD, "new")]),
 ("clip", 4.5, 9.1, 5, 0.0, 0.84, [(4.8, "Non ricorderà quanto sei stato bravo.", "i", WHITE, ""), (7.5, "Ricorderà", "i", WHITE, "new"), (7.9, "COME L'HAI FATTA SENTIRE", "b", GOLD, "")]),
 ("gfx", 9.1, 13.6, "less", [(9.2, "Un principio che spesso dimentichiamo:", "i", GREY, ""), (11.8, "LESS IS MORE", "b", GOLD, ""), (13.1, "meno è meglio", "i", WHITE, "")]),
 ("clip", 13.6, 18.2, 4, 0.0, 1.0, [(13.7, "Va ben oltre", "i", WHITE, ""), (16.8, "IL NUMERO DI FIGURE", "b", GOLD, "")]),
 ("gfx", 18.2, 22.0, "question", [(18.3, "La prima domanda:", "i", GREY, ""), (20.3, "PER CHI STO BALLANDO?", "b", GOLD, "")]),
 ("clip", 22.0, 29.2, 6, 4.0, 1.0, [(22.1, "Oggi balliamo per", "i", WHITE, ""), (23.6, "MOSTRARCI", "b", RED, ""),
   (24.7, "per l'EGO", "s", WHITE, "new"), (25.7, "per chi ci guarda", "s", WHITE, ""), (26.7, "per il PUBBLICO", "s", WHITE, ""), (28.2, "per una TELECAMERA", "b", RED, "")]),
 ("gfx", 29.2, 35.8, "bubble", [(29.3, "La pista non è un", "i", WHITE, ""), (30.5, "PALCOSCENICO", "b", RED, "strike"), (31.5, "È uno spazio in cui esistiamo", "i", WHITE, "new"), (34.9, "SOLTANTO NOI DUE", "b", GOLD, "")]),
 ("clip", 35.8, 39.4, 2, 3.4, 1.0, [(35.9, "UNA BOLLA", "b", GOLD, ""), (36.6, "tutto il resto perde importanza", "i", WHITE, "")]),
 ("gfx", 39.4, 42.7, "intent", [(39.5, "Il secondo concetto:", "i", GREY, ""), (41.7, "L'INTENZIONE", "b", GOLD, "")]),
 ("clip", 42.7, 47.8, 4, 6.0, 1.0, [(42.8, "Non è…", "i", WHITE, ""), (43.1, "la figura più difficile", "s", WHITE, "strike"), (44.2, "la più spettacolare", "s", WHITE, "strike"), (45.6, "la più di moda", "s", WHITE, "strike")]),
 ("clip", 47.8, 56.0, 3, 0.0, 1.0, [(47.8, "È ciò che mettiamo", "i", WHITE, ""), (48.6, "DENTRO OGNI GESTO", "b", GOLD, ""),
   (50.5, "una pausa", "i", WHITE, "new"), (51.2, "un cambio di peso", "i", WHITE, ""), (52.2, "una mano che accompagna", "i", WHITE, ""), (53.7, "un movimento semplicissimo", "i", GOLD, "")]),
 ("gfx", 56.0, 62.4, "special", [(56.1, "possono diventare", "i", WHITE, ""), (56.7, "STRAORDINARI", "b", GOLD, ""), (57.8, "se l'intenzione è far sentire l'altra persona…", "i", GREY, "")]),
 ("clip", 62.4, 67.5, 1, 0.0, 1.0, [(62.5, "Chi balla da tanti anni", "i", WHITE, ""), (63.5, "lo ha già vissuto", "i", WHITE, ""), (66.1, "senza grandi acrobazie…", "i", GREY, "new")]),
 ("clip", 67.5, 71.6, 2, 7.0, 1.0, [(68.8, "riescono a emozionarti", "i", WHITE, ""), (71.0, "fino ai BRIVIDI", "b", GOLD, "")]),
 ("clip", 71.6, 79.2, 4, 10.5, 0.8, [(71.7, "E altre…", "i", WHITE, ""), (72.4, "tecnicamente impeccabili", "s", WHITE, ""), (75.3, "«WOW, CHE BELLO!»", "b", WHITE, "new"), (77.7, "…e dentro non rimane molto", "i", GREY, "")]),
 ("gfx", 79.2, 83.4, "versus", []),
 ("clip", 83.4, 90.5, 3, 5.8, 0.9, [(83.5, "Smetti di ballare per essere", "i", WHITE, ""), (85.1, "AMMIRATO", "b", RED, "strike"), (86.2, "Balla per", "i", WHITE, "new"), (87.7, "FAR SENTIRE QUALCOSA", "b", GOLD, ""), (89.5, "…e accade una magia", "i", GOLD, "")]),
 ("gfx", 90.5, 96.4, "audience", [(90.6, "Il pubblico, se c'è, se ne accorge.", "i", WHITE, ""), (92.6, "Ma non è più il motivo per cui balli.", "i", GREY, ""), (94.0, "NON BALLARE PER GLI OCCHI", "b", RED, "new"), (95.3, "DI QUALCUNO", "b", RED, "")]),
 ("clip", 96.4, 99.1, 1, 3.3, 1.0, [(96.5, "BALLA PER LASCIARE QUALCOSA", "b", GOLD, ""), (97.6, "dentro la persona che hai tra le braccia", "i", WHITE, "")]),
 ("gfx", 99.1, TOTAL, "logo", [(101.3, "Non imparare soltanto a ballare.", "i", GREY, ""), (102.8, "IMPARA A SENTIRE", "b", GOLD, "")]),
]

FX = {6: None}


def fig(i, x, gy, s=1.0, col="#F4EDE4", face=1):
    h = 300 * s; top = gy - h; sw = 20 * s
    return f'''<g id="{i}" stroke="{col}" stroke-width="{sw:.0f}" stroke-linecap="round" fill="none">
      <circle cx="{x}" cy="{top+28*s:.0f}" r="{26*s:.0f}" fill="{col}" stroke="none"/>
      <line x1="{x}" y1="{top+64*s:.0f}" x2="{x}" y2="{top+170*s:.0f}"/>
      <line x1="{x}" y1="{top+170*s:.0f}" x2="{x-28*s:.0f}" y2="{gy}"/><line x1="{x}" y1="{top+170*s:.0f}" x2="{x+28*s:.0f}" y2="{gy}"/>
      <line x1="{x}" y1="{top+80*s:.0f}" x2="{x+face*95*s:.0f}" y2="{top+120*s:.0f}"/>
      <line x1="{x}" y1="{top+80*s:.0f}" x2="{x-face*40*s:.0f}" y2="{top+150*s:.0f}"/></g>'''


def eye(i, x, y, s=1.0):
    return (f'<g id="{i}"><path d="M{x-46*s} {y} Q {x} {y-40*s} {x+46*s} {y} Q {x} {y+40*s} {x-46*s} {y} Z" fill="#fff" opacity=".9"/>'
            f'<circle cx="{x}" cy="{y}" r="{15*s:.0f}" fill="#111"/></g>')


def heart(i, x, y, s=1.0, col=GOLD):
    return (f'<path id="{i}" d="M{x} {y+40*s} C {x-70*s} {y-5*s}, {x-40*s} {y-60*s}, {x} {y-25*s} C {x+40*s} {y-60*s}, {x+70*s} {y-5*s}, {x} {y+40*s} Z" '
            f'fill="{col}" style="filter:drop-shadow(0 0 18px {col})"/>')


def svg(inner, h=620):
    return f'<svg class="g" width="{W}" height="{h}" viewBox="0 0 {W} {h}">{inner}</svg>'


def gfx(kind, c, o):
    """(html, js) con tempi assoluti: o = inizio scena"""
    A = lambda x: round(o + x, 2)
    if kind == "eyes":
        pos = [(160, 120), (330, 70), (750, 70), (920, 120), (120, 300), (960, 300), (200, 480), (880, 480), (540, 40)]
        inner = f'{fig(c+"a", 440, 560)}{fig(c+"b", 640, 560, face=-1)}<circle id="{c}sp" cx="540" cy="400" r="230" fill="none" stroke="{GOLD}" stroke-width="6" opacity="0"/>'
        js = ""
        for k, (x, y) in enumerate(pos):
            inner += eye(f"{c}e{k}", x, y)
            js += f'tl.fromTo("#{c}e{k}",{{scale:0,opacity:0,transformOrigin:"{x}px {y}px"}},{{scale:1,opacity:1,duration:.25,ease:"back.out(2.5)"}},{A(0.05 + k * 0.08)});'
            js += f'tl.to("#{c}e{k}",{{scale:0,opacity:0,transformOrigin:"{x}px {y}px",duration:.25}},{A(1.05 + k * 0.03)});'
        js += f'tl.fromTo("#{c}sp",{{scale:.3,opacity:0,transformOrigin:"540px 400px"}},{{scale:1,opacity:1,duration:.45,ease:"back.out(1.8)"}},{A(1.2)});'
        return svg(inner), js
    if kind == "less":
        inner, js = "", ""
        for k in range(9):
            x, y = 250 + (k % 3) * 290, 90 + (k // 3) * 150
            inner += (f'<g id="{c}f{k}"><rect x="{x-115}" y="{y-50}" width="230" height="100" rx="22" fill="#1C1C1C" stroke="rgba(255,255,255,.3)" stroke-width="3"/>'
                      f'<text x="{x}" y="{y+12}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="32" fill="#fff">figura {k+1}</text></g>')
            js += f'tl.fromTo("#{c}f{k}",{{y:40,opacity:0}},{{y:0,opacity:1,duration:.25,ease:"back.out(1.8)"}},{A(0.1 + k * 0.12)});'
            js += f'tl.to("#{c}f{k}",{{x:{540-x},y:{240-y},scale:.2,opacity:0,duration:.5,ease:"power3.in"}},{A(2.3 + k * 0.03)});'
        inner += heart(f"{c}h", 540, 250, 2.0)
        js += f'tl.fromTo("#{c}h",{{scale:0,transformOrigin:"540px 250px"}},{{scale:1,duration:.5,ease:"back.out(2.5)"}},{A(2.7)});'
        js += f'tl.to("#{c}h",{{scale:1.12,duration:.45,yoyo:true,repeat:2,ease:"sine.inOut",transformOrigin:"540px 250px"}},{A(3.2)});'
        return svg(inner), js
    if kind == "question":
        inner = (f'<text id="{c}q" x="540" y="470" text-anchor="middle" font-family="Playfair Display" font-style="italic" font-weight="700" font-size="460" fill="{GOLD}" '
                 f'style="filter:drop-shadow(0 0 30px rgba(255,194,59,.5))">?</text>')
        js = (f'tl.fromTo("#{c}q",{{scale:0,rotation:-30,transformOrigin:"540px 330px"}},{{scale:1,rotation:0,duration:.6,ease:"back.out(2)"}},{A(0.1)});'
              f'tl.to("#{c}q",{{rotation:8,duration:.5,yoyo:true,repeat:5,ease:"sine.inOut",transformOrigin:"540px 330px"}},{A(0.8)});')
        return svg(inner), js
    if kind == "bubble":
        inner = (f'<g id="{c}st"><rect x="140" y="470" width="800" height="90" rx="10" fill="#2A1A05" stroke="{GOLD}" stroke-width="4"/>'
                 f'<path d="M260 0 L140 470 L940 470 L820 0 Z" fill="rgba(255,194,59,.12)"/></g>'
                 + "".join(eye(f"{c}e{k}", 130 + k * 205, 600, .7) for k in range(5))
                 + f'{fig(c+"a", 470, 470, .95)}{fig(c+"b", 610, 470, .95, face=-1)}'
                 f'<circle id="{c}bb" cx="540" cy="340" r="230" fill="rgba(255,194,59,.08)" stroke="{GOLD}" stroke-width="5"/>')
        js = (f'tl.fromTo("#{c}st",{{opacity:0}},{{opacity:1,duration:.4}},{A(0.05)});'
              f'tl.fromTo("#{c}a,#{c}b",{{opacity:0}},{{opacity:1,duration:.4}},{A(0.2)});'
              f'tl.to("#{c}st",{{opacity:0,duration:.6}},{A(2.3)});'
              f'tl.fromTo("#{c}bb",{{scale:0,opacity:0,transformOrigin:"540px 340px"}},{{scale:1,opacity:1,duration:.8,ease:"elastic.out(1,.6)"}},{A(2.4)});'
              f'tl.to("#{c}bb",{{scale:1.04,duration:.6,yoyo:true,repeat:4,ease:"sine.inOut",transformOrigin:"540px 340px"}},{A(3.3)});')
        for k in range(5):
            js += (f'tl.fromTo("#{c}e{k}",{{opacity:0}},{{opacity:1,duration:.3}},{A(0.3 + k * .1)});'
                   f'tl.to("#{c}e{k}",{{opacity:.08,duration:.6}},{A(2.4)});')
        return svg(inner), js
    if kind == "intent":
        inner = heart(f"{c}h", 540, 300, 2.4) + "".join(
            f'<circle id="{c}r{k}" cx="540" cy="300" r="90" fill="none" stroke="{GOLD}" stroke-width="5" opacity="0"/>' for k in range(3))
        js = f'tl.fromTo("#{c}h",{{scale:0,transformOrigin:"540px 300px"}},{{scale:1,duration:.6,ease:"back.out(2)"}},{A(0.2)});'
        js += f'tl.to("#{c}h",{{scale:1.1,duration:.35,yoyo:true,repeat:5,ease:"sine.inOut",transformOrigin:"540px 300px"}},{A(0.9)});'
        for k in range(3):
            js += f'tl.fromTo("#{c}r{k}",{{scale:.5,opacity:1,transformOrigin:"540px 300px"}},{{scale:3.5,opacity:0,duration:1.3,ease:"power2.out"}},{A(1.2 + k * .5)});'
        return svg(inner), js
    if kind == "special":
        inner = (f'{fig(c+"a", 380, 560)}{fig(c+"b", 700, 560, face=-1)}'
                 f'<path id="{c}en" d="M 475 380 C 540 330, 560 330, 605 380" stroke="{GOLD}" stroke-width="10" fill="none" stroke-dasharray="200" stroke-dashoffset="200" style="filter:drop-shadow(0 0 12px {GOLD})"/>'
                 f'<circle id="{c}gl" cx="700" cy="380" r="150" fill="rgba(255,194,59,.25)" opacity="0"/>')
        js = (f'tl.fromTo("#{c}a,#{c}b",{{opacity:0}},{{opacity:1,duration:.4}},{A(0.05)});'
              f'tl.to("#{c}en",{{strokeDashoffset:0,duration:.8,ease:"power2.inOut"}},{A(1.8)});'
              f'tl.fromTo("#{c}gl",{{scale:.2,opacity:0,transformOrigin:"700px 380px"}},{{scale:1,opacity:1,duration:.6}},{A(2.6)});')
        for k, (w, t, x, y) in enumerate([("IMPORTANTE", 3.9, 700, 120), ("UNICA", 5.0, 900, 250), ("SPECIALE", 5.6, 880, 520)]):
            inner += f'<text id="{c}w{k}" x="{x}" y="{y}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="54" fill="{GOLD}">{w}</text>'
            js += f'tl.fromTo("#{c}w{k}",{{scale:2.2,opacity:0,transformOrigin:"{x}px {y-20}px"}},{{scale:1,opacity:1,duration:.25,ease:"power4.in"}},{A(t)});'
        return svg(inner), js
    if kind == "versus":
        inner = (f'<g id="{c}l"><rect x="70" y="120" width="440" height="420" rx="34" fill="#1C1C1C" stroke="rgba(255,255,255,.25)" stroke-width="3"/>'
                 f'<text x="290" y="215" text-anchor="middle" font-family="Inter" font-weight="900" font-size="54" fill="#fff">TECNICA</text>'
                 f'<text x="290" y="290" text-anchor="middle" font-family="Inter" font-weight="700" font-size="60" fill="{GREY}">↓</text>'
                 + eye(f"{c}ey", 290, 380, 1.6) +
                 f'<text x="290" y="500" text-anchor="middle" font-family="Playfair Display" font-style="italic" font-size="44" fill="{GREY}">stupisce gli occhi</text></g>'
                 f'<g id="{c}r"><rect x="570" y="120" width="440" height="420" rx="34" fill="#2A1A05" stroke="{GOLD}" stroke-width="5"/>'
                 f'<text x="790" y="215" text-anchor="middle" font-family="Inter" font-weight="900" font-size="54" fill="{GOLD}">INTENZIONE</text>'
                 f'<text x="790" y="290" text-anchor="middle" font-family="Inter" font-weight="700" font-size="60" fill="{GOLD}">↓</text>'
                 + heart(f"{c}hh", 790, 380, 1.2) +
                 f'<text x="790" y="500" text-anchor="middle" font-family="Playfair Display" font-style="italic" font-size="44" fill="#fff">arriva alle persone</text></g>')
        js = (f'tl.fromTo("#{c}l",{{x:-300,opacity:0}},{{x:0,opacity:1,duration:.5,ease:"power3.out"}},{A(0.1)});'
              f'tl.to("#{c}l",{{opacity:.4,duration:.4}},{A(2.0)});'
              f'tl.fromTo("#{c}r",{{x:300,opacity:0}},{{x:0,opacity:1,duration:.5,ease:"power3.out"}},{A(2.0)});'
              f'tl.to("#{c}hh",{{scale:1.15,duration:.35,yoyo:true,repeat:3,transformOrigin:"790px 380px"}},{A(2.6)});')
        return svg(inner), js
    if kind == "audience":
        inner = "".join(eye(f"{c}e{k}", 110 + k * 172, 590, .6) for k in range(6)) + f'{fig(c+"a", 470, 520, .95)}{fig(c+"b", 610, 520, .95, face=-1)}' \
            + heart(f"{c}h", 540, 250, .9)
        js = f'tl.fromTo("#{c}a,#{c}b",{{opacity:0}},{{opacity:1,duration:.4}},{A(0.05)});'
        js += f'tl.fromTo("#{c}h",{{scale:0,transformOrigin:"540px 250px"}},{{scale:1,duration:.5,ease:"back.out(2.5)"}},{A(0.6)});'
        for k in range(6):
            js += f'tl.fromTo("#{c}e{k}",{{opacity:0,y:30}},{{opacity:.9,y:0,duration:.3}},{A(0.2 + k * .08)});'
            js += f'tl.to("#{c}e{k}",{{opacity:.1,duration:.5}},{A(2.0)});'
        return svg(inner), js
    if kind == "logo":
        inner = (f'<circle id="{c}c" cx="540" cy="300" r="200" fill="none" stroke="{GOLD}" stroke-width="6" stroke-dasharray="1260" stroke-dashoffset="1260"/>'
                 f'<text id="{c}t1" x="540" y="290" text-anchor="middle" font-family="Inter" font-weight="900" font-size="74" fill="#fff">SABOR LATINO</text>'
                 f'<text id="{c}t2" x="540" y="360" text-anchor="middle" font-family="Inter" font-weight="700" font-size="40" letter-spacing="6" fill="{GOLD}">DANCE EXPERIENCE</text>'
                 f'<text id="{c}t3" x="540" y="590" text-anchor="middle" font-family="Inter" font-weight="600" font-size="34" fill="{GREY}">saborlatinolivorno.com</text>')
        js = (f'tl.to("#{c}c",{{strokeDashoffset:0,duration:1.2,ease:"power2.inOut"}},{A(0.1)});'
              f'tl.fromTo("#{c}t1,#{c}t2",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,stagger:.15}},{A(0.3)});'
              f'tl.fromTo("#{c}t3",{{opacity:0}},{{opacity:1,duration:.5}},{A(3.0)});')
        return svg(inner), js
    return "", ""


def fx(kind, c, o, d):
    """effetti sopra le clip"""
    A = lambda x: round(o + x, 2)
    if kind == "rec":
        h = (f'<div id="{c}rec" class="rec"><i></i>REC</div>'
             + "".join(f'<b class="cor k{k}"></b>' for k in range(4)))
        return h, f'tl.fromTo("#{c}rec i",{{opacity:1}},{{opacity:.15,duration:.45,yoyo:true,repeat:{int(d/0.9)}}},{A(0)});'
    if kind == "bubble":
        return (f'<div id="{c}bub" class="bub"></div>',
                f'tl.fromTo("#{c}bub",{{scale:.3,opacity:0}},{{scale:1,opacity:1,duration:.8,ease:"elastic.out(1,.6)"}},{A(0.1)});')
    if kind == "spark":
        h = "".join(f'<i id="{c}s{k}" class="spark" style="left:{80 + (k * 137) % 920}px"></i>' for k in range(16))
        js = "".join(f'tl.fromTo("#{c}s{k}",{{y:0,opacity:0}},{{keyframes:{{y:[0,-700,-1300],opacity:[0,1,0]}},duration:{1.5 + k % 4 * .25:.2f},ease:"none"}},{A(d - 2.2 + k * .07)});' for k in range(16))
        return h, js
    return "", ""


FXMAP = {(22.0): "rec", (35.8): "bubble", (83.4): "spark", (96.4): "spark"}


def lines_html(c, lines, y0, js, seg_end):
    out, y, page = "", y0, []
    for k, (t, tx, st, col, flag) in enumerate(lines):
        fs = int(min({"b": 96, "i": 66, "s": 60}[st], 980 / (len(tx) * {"b": .64, "i": .44, "s": .52}[st])))
        if flag == "new" and page:
            for pid in page:
                js.append(f'tl.to("#{pid}",{{opacity:0,y:-50,filter:"blur(12px)",duration:.2}},{t - 0.2:.2f});')
            page, y = [], y0
        lid = f"{c}l{k}"
        fam = "Playfair Display" if st == "i" else "Inter"
        out += (f'<div id="{lid}" class="ln" style="top:{y}px;font-family:{fam};font-size:{fs}px;font-weight:{900 if st == "b" else (600 if st == "i" else 800)};'
                f'font-style:{"italic" if st == "i" else "normal"};color:{col}">{tx}<s id="{lid}x"></s></div>')
        js.append(f'tl.fromTo("#{lid}",{{opacity:0,y:40,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.3,ease:"power3.out"}},{t:.2f});')
        if flag == "strike":
            js.append(f'tl.fromTo("#{lid}x",{{scaleX:0}},{{scaleX:1,duration:.25,ease:"power2.out"}},{t + 0.7:.2f});')
        page.append(lid)
        y += int(fs * 1.3)
    return out


def main():
    body, js = [], []
    for n, sc in enumerate(SCENES):
        c = f"s{n}"
        if sc[0] == "clip":
            _, a, b, clipn, ms, rate, lines = sc
            d = round(b - a, 2)
            body.append(f'<video id="{c}v" class="clip vid" src="assets/clips/clip{clipn}.mp4" muted playsinline data-start="{a}" data-duration="{d}" '
                        f'data-media-start="{ms}" data-playback-rate="{rate}" data-track-index="1"></video>')
            fh, fjs = fx(FXMAP.get(a, ""), c, a, d)
            js.append(fjs)
            body.append(f'<div id="{c}" class="clip ov" data-start="{a}" data-duration="{d}" data-track-index="2"><div class="shade"></div>{fh}'
                        + lines_html(c, lines, 300, js, b) + '</div>')
            js.append(f'tl.fromTo("#{c}v",{{scale:1.0}},{{scale:1.06,duration:{d},ease:"none"}},{a});')
        else:
            _, a, b, kind, lines = sc
            d = round(b - a, 2)
            gh, gjs = gfx(kind, c, a)
            js.append(gjs)
            bg = ["#3A0508", "#2A1A05"][n % 2]
            body.append(f'<div id="{c}" class="clip sc" data-start="{a}" data-duration="{d}" data-track-index="1" '
                        f'style="background:radial-gradient(120% 80% at 50% 38%, {bg} 0%, #000 75%)"><div class="gwrap">{gh}</div>'
                        f'<svg class="conn" width="1080" height="130"><path d="M 540 4 C 680 30, 400 70, 560 96 S 520 120, 540 126" fill="none" '
                        f'stroke="rgba(255,255,255,.55)" stroke-width="6" stroke-dasharray="14 12"/></svg>' + lines_html(c, lines, 1060, js, b) + '</div>')
            js.append(f'tl.fromTo("#{c} .gwrap",{{scale:1.25}},{{scale:1.32,duration:{d},ease:"none"}},{a});')
            js.append(f'tl.fromTo("#{c}",{{opacity:0}},{{opacity:1,duration:.15}},{a});')
    html = f'''<!doctype html><html lang="it"><head><meta charset="UTF-8"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#000}}
#root{{position:relative;width:{W}px;height:{H}px}}
.sc,.ov{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;overflow:hidden}}
.vid{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;object-fit:cover}}
.shade{{position:absolute;inset:0;background:linear-gradient(#000d 0%,#0007 30%,#0000 50%)}}
.gwrap{{position:absolute;left:0;top:300px;width:{W}px;height:620px;transform-origin:50% 60%}}
.conn{{position:absolute;left:0;top:925px}}
.ln{{position:absolute;left:0;width:{W}px;text-align:center;white-space:nowrap;letter-spacing:-.01em;text-shadow:0 4px 24px #000}}
.ln s{{position:absolute;left:12%;right:12%;top:52%;height:9px;background:{RED};border-radius:5px;transform-origin:0 50%;transform:scaleX(0)}}
.rec{{position:absolute;right:70px;top:120px;font:800 40px Inter;color:#fff;display:flex;align-items:center;gap:14px}}
.rec i{{width:28px;height:28px;border-radius:50%;background:{RED};display:inline-block}}
.cor{{position:absolute;width:90px;height:90px;border:6px solid #fff;opacity:.8}}
.cor.k0{{left:50px;top:230px;border-right:0;border-bottom:0}} .cor.k1{{right:50px;top:230px;border-left:0;border-bottom:0}}
.cor.k2{{left:50px;bottom:300px;border-right:0;border-top:0}} .cor.k3{{right:50px;bottom:300px;border-left:0;border-top:0}}
.bub{{position:absolute;left:90px;top:560px;width:900px;height:900px;border-radius:50%;border:6px solid {GOLD};
      background:radial-gradient(circle,rgba(255,194,59,0) 60%,rgba(255,194,59,.18) 100%);box-shadow:0 0 40px rgba(255,194,59,.5)}}
.spark{{position:absolute;top:1880px;width:10px;height:44px;border-radius:6px;background:linear-gradient(#FFC23B00,#FFC23B);box-shadow:0 0 14px #FFC23B}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
{chr(10).join(body)}
<audio id="voce" src="assets/voce.wav" data-start="0" data-duration="{TOTAL}" data-track-index="5" data-volume="1"></audio>
<audio id="musica" src="assets/musica.mp3" data-start="0" data-duration="{TOTAL}" data-track-index="6" data-volume="0.12" data-fade-out="2.5"></audio>
</div>
<script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});
{chr(10).join(j for j in js if j)}
window.__timelines["main"]=tl;</script></body></html>'''
    open("index.html", "w").write(html)
    print("ok", TOTAL)


main()
