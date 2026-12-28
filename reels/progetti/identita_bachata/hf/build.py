#!/usr/bin/env python3
"""Reel 3 "Identità artistica" — tutto in HyperFrames: clip dell'utente + grafiche animate + voce + musica.
Tempi = assets/voce.wav (voce_final). Rilancia: python3 build.py && npx --yes hyperframes@0.10.17 render -o reel.mp4
"""
W, H = 1080, 1920
GOLD, RED, WHITE, GREY = "#FFC23B", "#E3262F", "#FFFFFF", "#BDBDBD"

# line: (t_assoluto, testo, stile b|i|s, colore, flag) flag: "new" = nuova pagina (le righe prima escono), "strike" = barrata dopo 0.6 s
TOTAL = 82.6
# clip: ("clip", a, b, sorgente cN, inizio sorgente, velocità, zoom, righe)  zoom: in|out|punch|none
SCENES = [
 ("clip", 0.0, 2.3, 4, 37.5, 0.6, "in", [(0.05, "COSA RESTA", "b", WHITE, ""), (0.6, "DEL TUO MODO", "b", WHITE, ""), (1.1, "DI BALLARE?", "b", GOLD, "")]),
 ("gfx", 2.3, 4.7, "refs", [(2.5, "Tutti abbiamo", "i", WHITE, ""), (3.2, "DEI RIFERIMENTI", "b", GOLD, "")]),
 ("clip", 4.7, 8.0, 5, 17.0, 1.0, "out", [(5.1, "Ammirare è naturale", "i", WHITE, ""), (7.0, "lasciarsi ISPIRARE", "b", GOLD, "")]),
 ("gfx", 8.0, 11.6, "copies", [(8.0, "Ma quando l'ammirazione diventa", "i", WHITE, ""), (9.3, "EMULAZIONE", "b", RED, ""), (10.5, "perdiamo l'UNICITÀ", "b", GOLD, "new")]),
 ("clip", 11.6, 14.4, 6, 6.0, 0.6, "in", [(11.9, "L'UNICITÀ", "b", GOLD, ""), (12.9, "racconta l'artista", "i", WHITE, "")]),
 ("gfx", 14.4, 19.0, "transform", [(14.5, "Prendi ciò che ti", "i", WHITE, ""), (14.9, "EMOZIONA", "b", GOLD, ""), (17.4, "trasformalo in qualcosa di NUOVO", "b", WHITE, "new")]),
 ("clip", 19.0, 25.0, 2, 88.0, 1.0, "punch", [(19.2, "Creare non è", "i", WHITE, ""), (20.7, "RIPRODURRE", "b", RED, ""),
   (21.5, "un movimento", "s", WHITE, "newstrike"), (22.4, "una figura", "s", WHITE, "strike"), (23.0, "uno stile", "s", WHITE, "strike"), (23.6, "visto fare a qualcun altro", "i", GREY, "")]),
 ("clip", 25.0, 27.7, 9, 35.0, 1.25, "punch", [(25.1, "SPERIMENTARE", "b", GOLD, ""), (26.3, "CERCARE", "b", WHITE, ""), (27.0, "SBAGLIARE", "b", RED, "")]),
 ("clip", 27.7, 30.4, 14, 20.0, 0.75, "in", [(27.8, "SCOPRIRE", "b", GOLD, ""), (28.7, "un modo di muoverti", "i", WHITE, ""), (29.9, "DAVVERO TUO", "b", GOLD, "")]),
 ("gfx", 30.4, 35.0, "art", [(30.5, "Un quadro rivela il pittore", "i", WHITE, ""), (33.0, "un romanzo lo scrittore", "i", WHITE, "")]),
 ("clip", 35.0, 37.6, 9, 50.5, 0.6, "in", [(35.0, "il tuo modo di ballare", "i", WHITE, ""), (36.4, "RACCONTA TE", "b", GOLD, "")]),
 ("clip", 37.6, 42.4, 1, 56.0, 1.0, "out", [(37.6, "ATTENZIONE", "b", RED, ""), (38.4, "puoi diventare così legato", "i", WHITE, "new"), (39.5, "al tuo riferimento…", "i", WHITE, ""),
   (41.0, "da DIPENDERE dalla sua identità", "b", RED, "")]),
 ("gfx", 42.4, 46.8, "fall", [(42.5, "E quando cambia, cade,", "i", WHITE, ""), (43.8, "passa di moda…", "i", WHITE, ""), (45.0, "COSA RESTA?", "b", GOLD, "new")]),
 ("gfx", 46.8, 50.5, "trend", [(46.8, "Seguire ogni", "i", WHITE, ""), (47.3, "TENDENZA", "b", RED, "")]),
 ("clip", 50.5, 54.0, 10, 34.0, 1.5, "punch", [(50.5, "cambiare per assomigliare", "i", WHITE, ""), (51.6, "significa NON COSTRUIRE", "b", RED, ""), (52.8, "MAI QUALCOSA DI TUO", "b", RED, "")]),
 ("clip", 54.0, 56.6, 8, 40.0, 0.8, "in", [(54.1, "Un'identità artistica", "i", WHITE, ""), (55.4, "può piacere… oppure no", "i", GREY, "")]),
 ("gfx", 56.6, 61.3, "fans", [(57.0, "MILIONI DI FAN", "b", WHITE, ""), (58.3, "o poche decine che", "i", GREY, "new"), (59.8, "SI RICONOSCONO", "b", GOLD, "")]),
 ("clip", 61.3, 64.6, 14, 38.0, 0.7, "punch", [(61.3, "una differenza enorme", "i", WHITE, ""), (62.6, "È TUA.", "b", GOLD, "new"), (63.3, "È VERA.", "b", GOLD, ""), (63.9, "È REALE.", "b", GOLD, "")]),
 ("clip", 64.6, 68.4, 3, 44.0, 0.8, "out", [(64.6, "Chi si innamora della tua danza", "i", WHITE, ""), (66.4, "non lo fa perché sai", "i", WHITE, ""), (67.4, "COPIARE", "b", RED, "strike")]),
 ("gfx", 68.4, 73.3, "finger", [(68.5, "ma perché riconosce", "i", WHITE, ""), (70.8, "qualcosa che appartiene", "i", WHITE, ""), (71.9, "SOLTANTO A TE", "b", GOLD, "")]),
 ("gfx", 73.3, 79.6, "cta", [(73.3, "Se sei d'accordo…", "i", WHITE, "")]),
 ("gfx", 79.6, TOTAL, "logo", [(80.6, "La tua danza.", "i", GREY, ""), (81.4, "LA TUA IDENTITÀ", "b", GOLD, "")]),
]

import json as _json
_ANC = _json.load(open("timemap.json"))
def M(t):
    """tempo sulla voce vecchia -> tempo sulla voce nuova (interpolazione sugli ancoraggi parola per parola)"""
    if t >= _ANC[-1][0]: return round(_ANC[-1][1] + (t - _ANC[-1][0]), 2)
    for (a0, b0), (a1, b1) in zip(_ANC, _ANC[1:]):
        if a0 <= t <= a1: return round(b0 + (t - a0) * (b1 - b0) / (a1 - a0 or 1), 2)
    return t
TOTAL = M(TOTAL)
def _remap(sc):
    if sc[0] == "clip":
        k, a, b, cn, ms, r, z, L = sc; return (k, M(a), M(b), cn, ms, r, z, [(M(t),) + tuple(x) for (t, *x) in L])
    k, a, b, kind, L = sc; return (k, M(a), M(b), kind, [(M(t),) + tuple(x) for (t, *x) in L])
SCENES = [_remap(sc) for sc in SCENES]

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

    if kind == "refs":
        inner = (f'{fig(c+"a", 360, 560, .9)}<g id="{c}id">{fig(c+"b", 720, 520, 1.1, col=GOLD, face=-1)}</g>'
                 f'<rect id="{c}pd" x="610" y="520" width="220" height="40" rx="8" fill="#3a2a10" stroke="{GOLD}" stroke-width="4"/>'
                 + "".join(f'<path id="{c}st{k}" d="M{x} {y-26} L{x+8} {y-8} L{x+27} {y-8} L{x+12} {y+4} L{x+18} {y+24} L{x} {y+12} L{x-18} {y+24} L{x-12} {y+4} L{x-27} {y-8} L{x-8} {y-8} Z" fill="{GOLD}"/>'
                           for k, (x, y) in enumerate([(640, 150), (720, 90), (800, 150)])))
        js = (f'tl.fromTo("#{c}a",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:.4}},{A(0.05)});'
              f'tl.fromTo("#{c}id,#{c}pd",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.45,ease:"back.out(1.8)"}},{A(0.2)});')
        for k in range(3):
            js += f'tl.fromTo("#{c}st{k}",{{scale:0,transformOrigin:"center"}},{{scale:1,duration:.3,ease:"back.out(3)"}},{A(0.7 + k * .15)});'
        return svg(inner), js
    if kind == "copies":
        inner = "".join(f'<g id="{c}k{k}" opacity="0">{fig(c+"f"+str(k), 240 + k * 150, 560, .75, col="#8a8a8a")}</g>' for k in range(5))
        inner += f'<g id="{c}u" opacity="0">{fig(c+"g", 540, 560, 1.15, col=GOLD)}</g>'
        js = ""
        for k in range(5):
            js += f'tl.fromTo("#{c}k{k}",{{opacity:0,x:{540-(240+k*150)}}},{{opacity:1,x:0,duration:.45,ease:"power3.out"}},{A(0.9 + k * .06)});'
            js += f'tl.to("#{c}k{k}",{{opacity:.15,duration:.4}},{A(2.4)});'
        js += f'tl.fromTo("#{c}u",{{opacity:0,scale:.6,transformOrigin:"540px 560px"}},{{opacity:1,scale:1,duration:.5,ease:"back.out(2)"}},{A(2.5)});'
        return svg(inner), js
    if kind == "transform":
        inner = (heart(f"{c}h", 270, 300, 1.3)
                 + f'<path id="{c}p" d="M540 150 L650 430 L430 430 Z" fill="rgba(255,255,255,.08)" stroke="#fff" stroke-width="6"/>'
                 + f'<path id="{c}a1" d="M350 300 L420 300" stroke="{GOLD}" stroke-width="8" stroke-dasharray="80" stroke-dashoffset="80"/>'
                 + f'<path id="{c}a2" d="M660 300 L730 300" stroke="{GOLD}" stroke-width="8" stroke-dasharray="80" stroke-dashoffset="80"/>'
                 + "".join(f'<line id="{c}r{k}" x1="810" y1="300" x2="{810 + 55*__import__("math").cos(k*0.785):.0f}" y2="{300 + 55*__import__("math").sin(k*0.785):.0f}" stroke="{GOLD}" stroke-width="10" stroke-linecap="round"/>' for k in range(8))
                 + f'<circle id="{c}n" cx="810" cy="300" r="34" fill="{GOLD}"/>'
                 + f'<text x="270" y="520" text-anchor="middle" font-family="Inter" font-weight="800" font-size="30" fill="{GREY}">EMOZIONE</text>'
                 + f'<text x="540" y="520" text-anchor="middle" font-family="Inter" font-weight="800" font-size="30" fill="{GREY}">SENSIBILITÀ</text>'
                 + f'<text id="{c}tn" x="810" y="520" text-anchor="middle" font-family="Inter" font-weight="810" font-size="30" fill="{GOLD}">NUOVO</text>')
        js = (f'tl.fromTo("#{c}h",{{scale:0,transformOrigin:"270px 300px"}},{{scale:1,duration:.4,ease:"back.out(2.5)"}},{A(0.4)});'
              f'tl.to("#{c}a1",{{strokeDashoffset:0,duration:.4}},{A(1.3)});'
              f'tl.fromTo("#{c}p",{{opacity:0,rotation:-20,transformOrigin:"540px 330px"}},{{opacity:1,rotation:0,duration:.5}},{A(1.5)});'
              f'tl.to("#{c}p",{{fill:"rgba(255,194,59,.3)",duration:.4}},{A(2.0)});'
              f'tl.to("#{c}a2",{{strokeDashoffset:0,duration:.4}},{A(2.4)});'
              f'tl.fromTo("#{c}n,#{c}tn",{{scale:0,transformOrigin:"810px 300px"}},{{scale:1,duration:.4,ease:"back.out(3)"}},{A(2.8)});')
        for k in range(8):
            js += f'tl.fromTo("#{c}r{k}",{{opacity:0,scale:.2,transformOrigin:"810px 300px"}},{{opacity:1,scale:1,duration:.35}},{A(3.0 + k*.03)});'
        return svg(inner), js
    if kind == "art":
        inner = (f'<g id="{c}q"><rect x="170" y="110" width="320" height="320" rx="6" fill="#1b1208" stroke="{GOLD}" stroke-width="12"/>'
                 f'<path id="{c}b1" d="M210 340 C 280 180, 340 380, 450 170" stroke="{RED}" stroke-width="22" fill="none" stroke-linecap="round" stroke-dasharray="600" stroke-dashoffset="600"/>'
                 f'<path id="{c}b2" d="M210 220 C 300 270, 360 140, 450 320" stroke="{GOLD}" stroke-width="14" fill="none" stroke-linecap="round" stroke-dasharray="600" stroke-dashoffset="600"/></g>'
                 f'<g id="{c}bk"><path d="M600 130 L750 155 L750 410 L600 385 Z" fill="#2b2b2b" stroke="#fff" stroke-width="5"/>'
                 f'<path d="M750 155 L900 130 L900 385 L750 410 Z" fill="#333" stroke="#fff" stroke-width="5"/>'
                 + "".join(f'<line id="{c}w{k}" x1="{620 if k<4 else 770}" y1="{200 + (k%4)*50}" x2="{735 if k<4 else 885}" y2="{205 + (k%4)*50}" stroke="{GOLD}" stroke-width="7" stroke-linecap="round" stroke-dasharray="140" stroke-dashoffset="140"/>' for k in range(8))
                 + '</g>' + f'<text x="330" y="500" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#fff">PITTORE</text>'
                 f'<text x="750" y="500" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#fff">SCRITTORE</text>')
        js = (f'tl.fromTo("#{c}q",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4}},{A(0.05)});'
              f'tl.to("#{c}b1",{{strokeDashoffset:0,duration:.9,ease:"power2.inOut"}},{A(0.6)});'
              f'tl.to("#{c}b2",{{strokeDashoffset:0,duration:.8,ease:"power2.inOut"}},{A(1.3)});'
              f'tl.fromTo("#{c}bk",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4}},{A(2.3)});')
        for k in range(8):
            js += f'tl.to("#{c}w{k}",{{strokeDashoffset:0,duration:.22}},{A(2.7 + k*.17)});'
        return svg(inner), js
    if kind == "fall":
        inner = (f'<g id="{c}id">{fig(c+"b", 700, 420, 1.0, col=GOLD, face=-1)}<rect x="590" y="420" width="220" height="40" rx="8" fill="#3a2a10" stroke="{GOLD}" stroke-width="4"/></g>'
                 f'<g id="{c}fo">{fig(c+"a", 330, 560, .9)}</g>'
                 f'<text id="{c}q" x="330" y="190" text-anchor="middle" font-family="Playfair Display" font-style="italic" font-weight="700" font-size="200" fill="{GOLD}" opacity="0">?</text>')
        js = (f'tl.fromTo("#{c}id,#{c}fo",{{opacity:0}},{{opacity:1,duration:.3}},{A(0.05)});'
              f'tl.to("#{c}id",{{x:-25,duration:.08,yoyo:true,repeat:5}},{A(0.9)});'
              f'tl.to("#{c}id",{{rotation:75,y:180,opacity:0,transformOrigin:"700px 460px",duration:.8,ease:"power3.in"}},{A(1.5)});'
              f'tl.to("#{c}fo",{{opacity:.35,duration:.6}},{A(2.0)});'
              f'tl.fromTo("#{c}q",{{scale:0,opacity:0,transformOrigin:"330px 140px"}},{{scale:1,opacity:1,duration:.5,ease:"back.out(2.5)"}},{A(2.6)});')
        return svg(inner), js
    if kind == "trend":
        tags = ["#TREND", "#VIRALE", "#DIMODA", "#NUOVOSTILE", "#COPIA"]
        cols = ["#E3262F", "#2FA8E3", "#9B4BE3", "#3BE36A", "#E39B2F"]
        inner = "".join(f'<g id="{c}t{k}" opacity="0"><rect x="290" y="80" width="500" height="120" rx="60" fill="{cols[k]}"/>'
                        f'<text x="540" y="160" text-anchor="middle" font-family="Inter" font-weight="900" font-size="60" fill="#fff">{t}</text></g>' for k, t in enumerate(tags))
        inner += f'<g id="{c}f">{fig(c+"a", 540, 590, 1.0)}</g>'
        js = ""
        for k in range(5):
            js += f'tl.set("#{c}t{k}",{{opacity:1}},{A(0.6 + k*.55)});'
            if k < 4: js += f'tl.set("#{c}t{k}",{{opacity:0}},{A(1.15 + k*.55)});'
            js += f'tl.set("#{c}f g",{{stroke:"{cols[k]}"}},{A(0.6 + k*.55)});'
            js += f'tl.fromTo("#{c}f",{{x:{(-1)**k*30}}},{{x:0,duration:.25}},{A(0.6 + k*.55)});'
        return svg(inner), js
    if kind == "fans":
        import random
        random.seed(3)
        inner, js = "", ""
        for k in range(60):
            x, y = 170 + (k % 12) * 67, 70 + (k // 12) * 75
            inner += f'<circle id="{c}m{k}" cx="{x}" cy="{y}" r="22" fill="#fff"/>'
            js += f'tl.fromTo("#{c}m{k}",{{scale:0,transformOrigin:"{x}px {y}px"}},{{scale:1,duration:.2}},{A(0.3 + k*.012)});'
            js += f'tl.to("#{c}m{k}",{{opacity:.06,duration:.4}},{A(1.7)});'
        for k, x in enumerate([380, 460, 540, 620, 700]):
            inner += f'<circle id="{c}g{k}" cx="{x}" cy="520" r="30" fill="{GOLD}" style="filter:drop-shadow(0 0 14px {GOLD})"/>'
            js += f'tl.fromTo("#{c}g{k}",{{scale:0,transformOrigin:"{x}px 520px"}},{{scale:1,duration:.3,ease:"back.out(3)"}},{A(2.0 + k*.12)});'
        inner += heart(f"{c}h", 540, 420, .8)
        js += f'tl.fromTo("#{c}h",{{scale:0,transformOrigin:"540px 420px"}},{{scale:1,duration:.4,ease:"back.out(3)"}},{A(3.2)});'
        return svg(inner), js
    if kind == "finger":
        inner = ""
        js = ""
        for k in range(9):
            r = 40 + k * 26
            L = 2 * 3.1416 * r
            inner += (f'<ellipse id="{c}r{k}" cx="540" cy="320" rx="{r*0.78:.0f}" ry="{r:.0f}" fill="none" stroke="{GOLD}" stroke-width="9" stroke-linecap="round" '
                      f'stroke-dasharray="{L*0.8:.0f} {L*0.2:.0f}" stroke-dashoffset="{L:.0f}" transform="rotate({k*23} 540 320)" opacity=".9"/>')
            js += f'tl.to("#{c}r{k}",{{strokeDashoffset:0,duration:1.0,ease:"power2.out"}},{A(0.2 + k*.12)});'
        js += f'tl.to("#{c} svg.g",{{filter:"drop-shadow(0 0 18px #FFC23B)",duration:.6}},{A(2.5)});'
        return svg(inner), js
    if kind == "cta":
        items = [("↗", "CONDIVIDI", M(74.0)), ("💬", "COMMENTA", M(75.2)), ("＋", "SEGUIMI", M(76.9))]
        inner, js = "", ""
        for k, (ic, tx, t) in enumerate(items):
            y = 90 + k * 180
            inner += (f'<g id="{c}i{k}" opacity="0"><rect x="190" y="{y}" width="700" height="140" rx="70" fill="{GOLD if k == 2 else "#1C1C1C"}" stroke="{GOLD}" stroke-width="5"/>'
                      f'<text x="300" y="{y+95}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="70" fill="{"#000" if k == 2 else GOLD}">{ic}</text>'
                      f'<text x="580" y="{y+92}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="62" fill="{"#000" if k == 2 else "#fff"}">{tx}</text></g>')
            js += f'tl.fromTo("#{c}i{k}",{{opacity:0,x:200}},{{opacity:1,x:0,duration:.4,ease:"back.out(1.8)"}},{t:.2f});'
        js += f'tl.to("#{c}i2",{{scale:1.06,duration:.35,yoyo:true,repeat:5,transformOrigin:"540px 520px"}},{A(4.0)});'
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


FXMAP = {M(11.6): "spark", M(61.3): "spark", M(35.0): "bubble"}


def lines_html(c, lines, y0, js, seg_end):
    out, y, page = "", y0, []
    for k, (t, tx, st, col, flag) in enumerate(lines):
        fs = int(min({"b": 96, "i": 66, "s": 60}[st], 980 / (len(tx) * {"b": .64, "i": .44, "s": .52}[st])))
        if flag.startswith("new") and page:
            for pid in page:
                js.append(f'tl.to("#{pid}",{{opacity:0,y:-50,filter:"blur(12px)",duration:.2}},{t - 0.2:.2f});')
            page, y = [], y0
        lid = f"{c}l{k}"
        fam = "Playfair Display" if st == "i" else "Inter"
        out += (f'<div id="{lid}" class="ln" style="top:{y}px;font-family:{fam};font-size:{fs}px;font-weight:{900 if st == "b" else (600 if st == "i" else 800)};'
                f'font-style:{"italic" if st == "i" else "normal"};color:{col}">{tx}<s id="{lid}x"></s></div>')
        js.append(f'tl.fromTo("#{lid}",{{opacity:0,y:40,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.3,ease:"power3.out"}},{t:.2f});')
        if flag.endswith("strike"):
            js.append(f'tl.fromTo("#{lid}x",{{scaleX:0}},{{scaleX:1,duration:.25,ease:"power2.out"}},{t + 0.7:.2f});')
        page.append(lid)
        y += int(fs * 1.3)
    return out


def main():
    body, js = [], []
    for n, sc in enumerate(SCENES):
        c = f"s{n}"
        if sc[0] == "clip":
            _, a, b, clipn, ms, rate, zoom, lines = sc
            d = round(b - a, 2)
            body.append(f'<video id="{c}v" class="clip vid" src="assets/clips/seg{n}.mp4" muted playsinline data-start="{a}" data-duration="{d}" '
                        f'data-media-start="0" data-playback-rate="{rate}" data-track-index="1"></video>')
            fh, fjs = fx(FXMAP.get(a, ""), c, a, d)
            js.append(fjs)
            body.append(f'<div id="{c}" class="clip ov" data-start="{a}" data-duration="{d}" data-track-index="2"><div class="shade"></div><div class="flash"></div>{fh}'
                        + lines_html(c, lines, 300, js, b) + '</div>')
            if zoom == "in":
                js.append(f'tl.fromTo("#{c}v",{{scale:1.0}},{{scale:1.16,duration:{d},ease:"power1.inOut"}},{a});')
            elif zoom == "out":
                js.append(f'tl.fromTo("#{c}v",{{scale:1.18}},{{scale:1.0,duration:{d},ease:"power2.out"}},{a});')
            elif zoom == "punch":
                js.append(f'tl.set("#{c}v",{{scale:1.04}},{a});')
                for (t, *_r) in lines:
                    js.append(f'tl.fromTo("#{c}v",{{scale:1.16}},{{scale:1.04,duration:.35,ease:"power3.out"}},{t:.2f});')
            # flash di stacco all'ingresso
            js.append(f'tl.fromTo("#{c} .flash",{{opacity:.55}},{{opacity:0,duration:.25}},{a});')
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
.flash{{position:absolute;inset:0;background:#fff;opacity:0}}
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
