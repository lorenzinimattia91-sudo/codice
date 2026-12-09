#!/usr/bin/env python3
"""Reel faceless "Dieci giorni lavorativi" (fibra) (preset faceless-ai) -> index.html + compositions/*.html
Modifica SCENE e rilancia:  python3 build.py
Testo: *parola* = parola chiave colorata col colore della riga.
Stili riga: s = bastoni (Inter 700), i = corsivo con grazie (Playfair Italic), b = bastoni pesante con "slam".
Le grafiche ricevono L = tempi di inizio di ogni riga della scena, per animarsi insieme alle parole.
Se esiste voce.words.json (trascrizione della voce registrata) i tempi delle righe seguono la voce.
"""
import html
import json
import os

W, H = 1080, 1920
RED, GREEN, ORANGE, NEON, VIOLET, GOLD = "#E3262F", "#1FA34A", "#F07A1A", "#39FF14", "#7B3BEA", "#FFC23B"
ORANGE_W = "#C9580A"  # arancio leggibile su fondo bianco
BG = {
    "white": ("#F4F3EF", "#111111", "radial-gradient(120% 80% at 50% 40%, #FFFFFF 0%, #E9E7E1 100%)"),
    "black": ("#000000", "#FFFFFF", "radial-gradient(110% 70% at 50% 42%, #171717 0%, #000000 100%)"),
    "teal": ("#06191B", "#FFFFFF", "radial-gradient(120% 80% at 50% 38%, #0E4A4F 0%, #072427 55%, #050B0D 100%)"),
    "night": ("#0B0716", "#FFFFFF", "radial-gradient(120% 80% at 50% 30%, #2A1458 0%, #120A26 55%, #05030A 100%)"),
    "warm": ("#1A0F05", "#FFFFFF", "radial-gradient(120% 80% at 50% 35%, #6B3A0E 0%, #2A1606 55%, #0A0502 100%)"),
}

SCENE = [
    dict(id="s01", bg="white", gfx="keys", pages=[
        [("La consegna delle chiavi", "s", None), ("*al rogito.*", "i", ORANGE_W)],
        [("Una bella imbiancata…", "i", None), ("e via col *divano nuovo.*", "s", ORANGE_W)]],
         sfx=[(0, .2, "keys", .5), (2, 0, "roller", .45), (3, .45, "thud", .6)]),
    dict(id="s02", bg="night", gfx="dream", pages=[
        [("Passi dal negozio di telefonia", "s", None), ("del centro commerciale,", "s", None), ("per la *fibra.*", "i", GOLD)],
        [("E già ti vedi lì,", "i", None), ("su quel divano, con tua moglie,", "s", None)],
        [("a guardare la vostra", "s", None), ("serie preferita *su Netflix.*", "i", GOLD)]],
         sfx=[(0, 0, "mall", .35), (3, -.2, "dreamup", .4)]),
    dict(id="s03", bg="white", gfx="promise", gh=420, pages=[
        [("Le promesse", "s", None), ("sembrano *certezze.*", "i", ORANGE_W)],
        [("«Oggi è lunedì.", "i", None), ("Entro due giorni ti chiama il tecnico,", "s", None), ("entro venerdì *hai internet.*»", "s", GREEN)],
        [("E mica serve solo per le serie:", "i", None), ("c'è lo smart working,", "s", None), ("c'è l'allarme *da configurare.*", "s", ORANGE_W)]],
         sfx=[(3, .3, "stamp", .55), (4, .3, "stamp", .55), (6, .05, "pop", .4), (7, .05, "pop", .4)]),
    dict(id="s04", bg="black", gfx="sign", gh=620, pages=[
        [("Il negoziante ti rassicura.", "s", None), ("E *spinge:*", "b", RED)],
        [("«Guardi che l'offerta", "i", None), ("*scade oggi.»*", "b", RED), ("*Firmi.*", "b", GOLD)]],
         sfx=[(3, 0, "tick", .45), (4, 0, "scribble", .6)]),
    dict(id="s05", bg="teal", gfx="ring", gh=620, pages=[
        [("Il giorno dopo", "s", None), ("il tecnico *chiama davvero.*", "i", GREEN)],
        [("Appuntamento", "s", None), ("*sabato mattina.*", "b", ORANGE), ("Fila tutto liscio.", "i", None)]],
         sfx=[(1, 0, "ring", .7), (4, .3, "ding", .5)]),
    dict(id="s06", bg="night", gfx="wait", gh=700, pages=[
        [("Sabato alle otto", "s", None), ("sei già in piedi.", "i", None), ("Il tecnico", "s", None), ("*non arriva.*", "b", RED)]],
         sfx=[(0, 0, "clock", .5), (0, .1, "birds", .35), (2, -.3, "van", .45), (3, .05, "hit", .7)]),
    dict(id="s07", bg="night", gfx="timer", gh=580, pages=[
        [("Chiami il call center.", "s", None), ("Diciotto minuti di *attesa…*", "s", ORANGE), ("e *cade la linea.*", "b", RED)],
        [("Richiami.", "i", None), ("Altri *dodici minuti.*", "s", ORANGE)],
        [("Nuovo appuntamento:", "s", None), ("*fra dieci giorni.*", "b", RED)]],
         sfx=[(1, 0, "holdA", .5), (2, .15, "busy", .6), (4, 0, "holdB", .45)]),
    dict(id="s08", bg="black", gfx="modem", gh=560, pages=[
        [("Arriva, monta il modem,", "s", None), ("se ne va.", "i", None)],
        [("Il giorno dopo", "s", None), ("*non funziona più.*", "b", RED)]],
         sfx=[(0, .55, "click", .6), (0, .9, "chirp", .35), (3, 0, "error", .55)]),
    dict(id="s09", bg="white", gfx="invoice", gh=620, pages=[
        [("Intanto arriva la fattura:", "s", None), ("*quaranta euro*", "b", RED), ("di attivazione.", "s", None)],
        [("Al negozio", "i", None), ("nessuno te l'aveva *detto.*", "s", RED)]],
         sfx=[(0, .5, "tear", .55), (1, 0, "impact", .6), (4, .1, "pop", .4)]),
    dict(id="s10", bg="teal", gfx="again", gh=620, pages=[
        [("Altri *quindici giorni.*", "s", ORANGE), ("Torna il tecnico.", "i", None), ("*Adesso va.*", "b", GREEN)]],
         sfx=[(0, .2, "pages", .45), (2, 0, "ping", .45)]),
    dict(id="s11", bg="black", gfx="contract", gh=560, pages=[
        [("Poi rileggi il contratto…", "i", None), ("e c'è pure *un vincolo.*", "s", RED), ("*Di quattro anni.*", "b", RED)],
        [("*Un mese* per avere la linea.", "s", GOLD), ("Ora funziona, d'accordo.", "i", None), ("*Ma* l'amaro in bocca resta.", "s", GOLD)]],
         sfx=[(0, .3, "whoosh", .45), (2, .05, "impact2", .65)]),
    dict(id="s12", bg="warm", gfx="where", gh=650, pages=[
        [("A Livorno c'è un posto", "s", None), ("dove *non ti vendono illusioni.*", "i", GOLD)],
        [("Dove ti dicono prima", "s", None), ("*quanto paghi*", "b", NEON), ("e per quanto tempo *ti leghi.*", "s", GOLD)],
        [("Dove confronti più di sei soluzioni,", "s", None), ("di *sei operatori diversi,*", "s", NEON), ("in un unico negozio.", "i", None)],
        [("E dove, se qualcosa va storto,", "s", None), ("il titolare", "b", GOLD), ("ti segue *fino alla fine.*", "i", NEON)]],
         sfx=[(0, -2.2, "riser", .5), (2, .25, "pop", .5), (6, .05, "pop", .5), (9, .15, "pop", .5)]),
    dict(id="s13", bg="teal", gfx="final", gh=590, pages=[
        [("*Risparmia Facile,*", "b", NEON), ("via Garibaldi ottantasei,", "s", None), ("di fronte a Franza.", "i", None)],
        [("Mandalo a chi deve mettere", "s", None), ("*internet a casa.*", "b", GOLD)]],
         sfx=[(0, .1, "chime", .5), (3, .05, "whoosh", .5)]),
]

CTA_HOLD = 1.3   # secondi di CTA finale (WhatsApp) dopo l'ultima frase
CTA_H = 330
WA_ICON = ('<svg viewBox="0 0 64 64" width="62" height="62"><path d="M32 4C16.5 4 4 16.3 4 31.6c0 5.4 1.6 10.5 4.4 14.8L4 60l14-4.3'
           'c4.1 2.2 8.9 3.5 14 3.5 15.5 0 28-12.3 28-27.6S47.5 4 32 4z" fill="#fff"/><path d="M24.3 18.5c-.6-1.4-1.3-1.4-1.9-1.4h-1.6'
           'c-.6 0-1.5.2-2.2 1-.8.8-2.9 2.8-2.9 6.9s3 8 3.4 8.6c.4.6 5.8 9.2 14.4 12.6 7.1 2.8 8.6 2.2 10.1 2.1 1.6-.1 5-2 5.7-4 .7-2 .7-3.6.5-4'
           '-.2-.4-.8-.6-1.6-1-.9-.4-5-2.5-5.8-2.7-.8-.3-1.3-.4-1.9.4-.6.8-2.2 2.7-2.7 3.3-.5.6-1 .6-1.8.2-.9-.4-3.6-1.3-6.8-4.2-2.5-2.2-4.2-5-4.7-5.8'
           '-.5-.9 0-1.3.4-1.7.4-.4.9-1 1.3-1.5.4-.5.6-.9.9-1.4.3-.6.1-1.1-.1-1.5-.2-.4-1.9-4.6-2.6-6.2z" fill="#25D366"/></svg>')
WPS = 4.2
LINE_GAP = 0.08
PAGE_HOLD = 0.3
SIZES = {"s": 76, "i": 90, "b": 132}
TEXT_CENTER_GFX = 1085
TEXT_CENTER = 780


def esc(s):
    return html.escape(s, quote=True)


def plain(t):
    return t.replace("*", "")


def nwords(t):
    return len(plain(t).split())


def rich(text, kw):
    out, parts = [], text.split("*")
    for k, p in enumerate(parts):
        for w in p.split(" "):
            if not w:
                continue
            on = bool(k % 2 and kw)
            st = ""
            if on:
                glow = {NEON: "57,255,20", GOLD: "255,194,59"}.get(kw)
                st = f' style="color:{kw}' + (f';text-shadow:0 0 26px rgba({glow},.6)' if glow else "") + '"'
            glue = bool(out) and w[0] in "….,:;!?»"
            out.append(("" if glue or not out else " ") + f'<span class="w"{st}>{esc(w)}</span>')
    return "".join(out)


def fit_size(text, style):
    ratio = {"s": 0.55, "i": 0.46, "b": 0.60}[style]
    return int(min(SIZES[style], 700 / max(len(plain(text)) * ratio, 1)))


# ------------------------------------------------------------------ grafiche
# ogni funzione: (sid, L, dark) -> (html, js). L[i] = inizio riga i (secondi, scena).
def T(L, i, d=0.0):
    return round(L[min(i, len(L) - 1)] + d, 2)


def g_mail(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-box" class="mbox"><div class="mslot"></div><div class="mflag"></div><div class="mpost"></div></div>
    <div id="{sid}-env" class="env"><div class="env-flap"></div><span>BOLLETTA</span></div>
    <div id="{sid}-ntf" class="ntf"><div class="ntf-ic">@</div><div><b>Mail · adesso</b><span>Nuova bolletta disponibile</span></div></div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-box",{{y:40,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"power3.out"}},0.05);\n'
          f'tl.fromTo("#{sid}-env",{{y:-520,rotation:-25,opacity:1}},{{y:0,rotation:-6,duration:.75,ease:"bounce.out"}},{T(L,0,.15)});\n'
          f'tl.fromTo("#{sid}-env",{{scale:1}},{{scale:.55,y:60,opacity:0,duration:.35,ease:"power2.in"}},{T(L,1,.2)});\n'
          f'tl.fromTo("#{sid}-ntf",{{y:-260,opacity:0}},{{y:0,opacity:1,duration:.55,ease:"back.out(1.5)"}},{T(L,3,-.1)});\n'
          f'tl.to("#{sid}-box",{{opacity:.15,duration:.4}},{T(L,3,-.1)});\n')
    return h, js


def g_bill(sid, L, dark):
    h = f'''
  <div id="{sid}-card" class="gfx bill dark">
    <div class="bill-head"><span class="dot"></span>LA TUA BOLLETTA</div>
    <div id="{sid}-r1" class="row"><span>Energia elettrica</span><b>139,00 €</b></div>
    <div id="{sid}-r2" class="row"><span>Gas</span><b>185,00 €</b></div>
    <div class="sep"></div>
    <div class="row tot"><span>Totale</span><b id="{sid}-tot">0,00 €</b></div>
    <div id="{sid}-stamp" class="stamp">PAGATO</div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-card",{{y:70,opacity:0,rotation:-4}},{{y:0,opacity:1,rotation:-2,duration:.55,ease:"back.out(1.5)"}},0.1);\n'
          f'tl.fromTo("#{sid}-r1",{{x:-40,opacity:0}},{{x:0,opacity:1,duration:.35,ease:"power3.out"}},{T(L,0,.3)});\n'
          f'tl.fromTo("#{sid}-r2",{{x:-40,opacity:0}},{{x:0,opacity:1,duration:.35,ease:"power3.out"}},{T(L,1,.3)});\n'
          f'(function(){{const el=document.querySelector("#{sid}-tot");const o={{v:0}};el.textContent="0,00 €";'
          f'tl.to(o,{{v:324,duration:1.1,ease:"power2.out",onUpdate:()=>{{el.textContent=Math.round(o.v)+",00 €";}}}},{T(L,2)});}})();\n'
          f'tl.fromTo("#{sid}-stamp",{{scale:2.6,opacity:0,rotation:-30}},{{scale:1,opacity:1,rotation:-14,duration:.28,ease:"power4.in"}},{T(L,5,.15)});\n'
          f'tl.fromTo("#{sid}-card",{{x:0}},{{x:0,keyframes:{{x:[0,-10,8,-5,0]}},duration:.25}},{T(L,5,.43)});\n')
    return h, js


def g_calls(sid, L, dark):
    rows = "".join(f'<div class="qrow"><span>Offerta {n}</span><i style="width:{int(w*3.2)}px"></i><b>{p}</b></div>'
                   for n, w, p in [("A", 70, "-12%"), ("B", 52, "-18%"), ("C", 84, "-21%")])
    calls = "".join(f'''<div id="{sid}-call{i}" class="call" style="top:{y}px;left:{x}px">
        <div class="call-ic">☏</div><div><b>Numero sconosciuto</b><span>Chiamata in arrivo…</span></div>
        <div id="{sid}-bub{i}" class="bub">{txt}</div></div>'''
                    for i, (x, y, txt) in enumerate([(150, 360, "L'offerta migliore!"), (210, 540, "No, la nostra!"),
                                                     (120, 720, "Solo per oggi!")]))
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-web" class="web"><div class="web-bar"><i></i><i></i><i></i><span>confronta-offerte.it</span></div>{rows}</div>
    {calls}
  </div>'''
    js = f'tl.fromTo("#{sid}-web",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"power3.out"}},{T(L,0,.1)});\n'
    js += f'tl.fromTo("#{sid}-web",{{scale:1}},{{scale:.86,opacity:.18,filter:"blur(6px)",duration:.4}},{T(L,2,-.1)});\n'
    for i in range(3):
        js += (f'tl.fromTo("#{sid}-call{i}",{{x:-700,opacity:0}},{{x:0,opacity:1,duration:.45,ease:"back.out(1.4)"}},{T(L,2,.2 + i * .45)});\n'
               f'tl.fromTo("#{sid}-call{i}",{{rotation:0}},{{rotation:0,keyframes:{{rotation:[0,-2,2,-2,2,0]}},duration:.5}},{T(L,3,i * .3)});\n'
               f'tl.fromTo("#{sid}-bub{i}",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"back.out(2.4)"}},{T(L,6,i * .35)});\n')
    return h, js


def g_chat(sid, L, dark):
    h = f'''
  <div id="{sid}-ph" class="gfx chat">
    <div class="chat-head"><div class="av">L</div><div><b>Luca</b><span>online</span></div></div>
    <div id="{sid}-typ" class="msg typ"><i></i><i></i><i></i></div>
    <div id="{sid}-m1" class="msg">Mi hanno fregato col contratto del telefono…</div>
    <div id="{sid}-m2" class="msg">Ora pago il doppio. E nessuno risponde.</div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-ph",{{y:70,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"power3.out"}},0.05);\n'
          f'tl.fromTo("#{sid}-typ i",{{y:0}},{{keyframes:{{y:[0,-10,0]}},duration:.45,stagger:.12,repeat:2}},0.4);\n'
          f'tl.fromTo("#{sid}-typ",{{opacity:1}},{{opacity:0,duration:.15}},{T(L,1,-.1)});\n'
          f'tl.fromTo("#{sid}-m1",{{y:30,opacity:0,scale:.9}},{{y:0,opacity:1,scale:1,duration:.35,ease:"back.out(1.8)"}},{T(L,1,-.05)});\n'
          f'tl.fromTo("#{sid}-m2",{{y:30,opacity:0,scale:.9}},{{y:0,opacity:1,scale:1,duration:.35,ease:"back.out(1.8)"}},{T(L,2,.2)});\n')
    return h, js


def g_neon(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-shop" class="shopf">
      <div id="{sid}-sign" class="sign">MEGA ENERGIA <em>★</em></div>
      <div class="win"><div id="{sid}-tag1" class="tag">OFFERTA<br><b>IMPERDIBILE</b></div><div id="{sid}-tag2" class="tag t2">FIRMA<br><b>SUBITO</b></div></div>
      <div class="door"></div>
    </div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-shop",{{y:80,opacity:0}},{{y:0,opacity:1,duration:.6,ease:"power3.out"}},0.05);\n'
          f'tl.fromTo("#{sid}-sign",{{opacity:.15}},{{keyframes:{{opacity:[.15,1,.3,1,.5,1]}},duration:.9}},{T(L,2,-.2)});\n'
          f'tl.fromTo("#{sid}-tag1",{{scale:0,rotation:-20}},{{scale:1,rotation:-8,duration:.4,ease:"back.out(2.5)"}},{T(L,4)});\n'
          f'tl.fromTo("#{sid}-tag2",{{scale:0,rotation:20}},{{scale:1,rotation:7,duration:.4,ease:"back.out(2.5)"}},{T(L,5)});\n')
    return h, js


def g_target(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <svg id="{sid}-man" class="man" viewBox="0 0 200 220" width="260" height="286">
      <circle cx="100" cy="62" r="44" fill="#1B1B1B"/><path d="M20 215c0-60 36-92 80-92s80 32 80 92z" fill="#1B1B1B"/></svg>
    <div id="{sid}-ring1" class="cross r1"></div><div id="{sid}-ring2" class="cross r2"></div>
    <div id="{sid}-hl" class="hair h"></div><div id="{sid}-vl" class="hair v"></div>
    <div id="{sid}-code" class="code">CLIENTE N° 004.821</div>
    <div id="{sid}-q" class="qtag">OBIETTIVO Q4: +12%</div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-man",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.45,ease:"power3.out"}},0.05);\n'
          f'tl.fromTo("#{sid}-ring1",{{scale:3,opacity:0}},{{scale:1,opacity:1,duration:.55,ease:"power3.out"}},{T(L,0,.1)});\n'
          f'tl.fromTo("#{sid}-ring2",{{scale:3.6,opacity:0}},{{scale:1,opacity:1,duration:.6,ease:"power3.out"}},{T(L,0,.2)});\n'
          f'tl.fromTo("#{sid}-hl",{{scaleX:0}},{{scaleX:1,duration:.4}},{T(L,0,.3)});\n'
          f'tl.fromTo("#{sid}-vl",{{scaleY:0}},{{scaleY:1,duration:.4}},{T(L,0,.3)});\n'
          f'tl.fromTo("#{sid}-man",{{filter:"grayscale(0)"}},{{opacity:.25,duration:.3}},{T(L,1,.1)});\n'
          f'tl.fromTo("#{sid}-code",{{opacity:0,scale:1.4,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:.5,ease:"power3.out"}},{T(L,1,.1)});\n'
          f'tl.fromTo("#{sid}-q",{{scale:2.2,opacity:0,rotation:-20}},{{scale:1,opacity:1,rotation:-9,duration:.3,ease:"power4.in"}},{T(L,2,.1)});\n')
    return h, js


def g_calendar(sid, L, dark):
    days = [8, 9, 10, 11, 12, 13]
    pages = "".join(f'<div id="{sid}-d{i}" class="day" style="z-index:{20 - i}"><span>{d}</span></div>'
                    for i, d in enumerate(days))
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-cal" class="cal"><div class="cal-top">DICEMBRE</div><div class="cal-body">{pages}</div><div class="cal-note">domani… dopodomani… la prossima settimana…</div></div>
  </div>'''
    js = f'tl.fromTo("#{sid}-cal",{{y:60,opacity:0,rotation:3}},{{y:0,opacity:1,rotation:-2,duration:.5,ease:"back.out(1.5)"}},0.05);\n'
    for i in range(len(days) - 1):
        js += f'tl.fromTo("#{sid}-d{i}",{{rotationX:0,opacity:1}},{{rotationX:-95,opacity:0,duration:.22,ease:"power2.in"}},{0.6 + i * 0.32:.2f});\n'
    return h, js


def g_crisis(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-tick" class="tick" data-layout-ignore><b>ULTIM'ORA</b><div class="tick-m"><span id="{sid}-tt">Medio Oriente: prezzi dell'energia alle stelle · Gas e luce in aumento · Famiglie in difficoltà ·</span></div></div>
    <div id="{sid}-rad" class="slot s1"><div class="rad"><i></i><i></i><i></i><i></i><i></i></div><b>3 ore</b><span>al giorno</span></div>
    <div id="{sid}-wash" class="slot s2"><div class="wash"><div class="drum"></div></div><b>03:00</b><span>di notte</span></div>
    <div id="{sid}-same" class="slot s3"><div class="mini">324 €</div><b class="red">=</b><span>sempre uguale</span></div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-tick",{{y:-80,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"power3.out"}},{T(L,0)});\n'
          f'tl.fromTo("#{sid}-tt",{{x:300}},{{x:-1500,duration:12,ease:"none"}},{T(L,0)});\n'
          f'tl.fromTo("#{sid}-rad",{{y:50,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"back.out(1.6)"}},{T(L,2)});\n'
          f'tl.fromTo("#{sid}-wash",{{y:50,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"back.out(1.6)"}},{T(L,4)});\n'
          f'tl.fromTo("#{sid}-wash .drum",{{rotation:0}},{{rotation:720,duration:4,ease:"none"}},{T(L,4)});\n'
          f'tl.fromTo("#{sid}-same",{{y:50,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"back.out(1.6)"}},{T(L,6)});\n'
          f'tl.fromTo("#{sid}-same .mini",{{scale:1}},{{keyframes:{{scale:[1,1.15,1,1.15,1]}},duration:.9}},{T(L,7)});\n')
    return h, js


def g_logo(sid, L, dark):
    """logo Risparmia Facile su card bianca: entra di lato, niente effetti da 'finale'"""
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-logo" class="logocard"><img src="assets/logo.png" alt="Risparmia Facile"></div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-logo",{{x:-700,opacity:0,rotation:-6}},{{x:0,opacity:1,rotation:0,duration:.6,ease:"power3.out"}},0.2);\n'
          f'tl.to("#{sid}-logo",{{scale:1.04,duration:.25,ease:"power2.out",yoyo:true,repeat:1}},{T(L,3,-.05)});\n')
    return h, js


def g_shop(sid, L, dark):
    """foto vera del negozio, con lento zoom"""
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-shop" class="shop"><img id="{sid}-shopimg" src="assets/negozio.jpg" alt="Il negozio Risparmia Facile"></div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-shop",{{y:120,opacity:0,scale:.92}},{{y:0,opacity:1,scale:1,duration:.7,ease:"power3.out"}},0.1);\n'
          f'tl.fromTo("#{sid}-shopimg",{{scale:1.15}},{{scale:1,duration:12,ease:"none"}},0.1);\n')
    return h, js


def g_consult(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-badge" class="badge">
      <img class="ownph" src="assets/proprietario.jpg" alt="Il proprietario">
      <div><b>Mattia</b><span>Fibra, luce, gas, telefonia</span><em id="{sid}-chk">✓ segue la tua pratica</em></div>
    </div>
    <div id="{sid}-nocall" class="nocall nc2"><span>☏</span><i></i></div>
    <div id="{sid}-mini" class="minicta">📍 a Livorno, in via Garibaldi</div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-badge",{{x:500,opacity:0}},{{x:0,opacity:1,duration:.5,ease:"back.out(1.4)"}},{T(L,0,.05)});\n'
          f'tl.fromTo("#{sid}-chk",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.35}},{T(L,1,.2)});\n'
          f'tl.fromTo("#{sid}-mini",{{opacity:0,y:-20}},{{opacity:.85,y:0,duration:.4,ease:"power2.out"}},{T(L,2,.1)});\n'
          f'tl.fromTo("#{sid}-nocall",{{scale:0}},{{scale:1,duration:.4,ease:"back.out(2)"}},{T(L,4,-.05)});\n'
          f'tl.fromTo("#{sid}-nocall i",{{scaleX:0}},{{scaleX:1,duration:.3,ease:"power3.out"}},{T(L,4,.35)});\n')
    return h, js


def g_day(sid, L, dark, n=1, prev=1, note=""):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-dc" class="daycard"><div class="dc-top">GIORNO</div><div class="dc-n"><span id="{sid}-num">{prev}</span></div>
      <div class="dc-bar"><i id="{sid}-bar" style="width:{min(prev,10)*10}%"></i></div><div class="dc-l">10 giorni lavorativi promessi</div></div>
    <div id="{sid}-note" class="dnote">{esc(note)}</div>
  </div>'''
    js = f'tl.fromTo("#{sid}-dc",{{y:70,opacity:0,rotation:-3}},{{y:0,opacity:1,rotation:-1.5,duration:.5,ease:"back.out(1.5)"}},0.02);\n'
    if n != prev:
        js += (f'(function(){{const el=document.querySelector("#{sid}-num");const o={{v:{prev}}};el.textContent="{prev}";'
               f'tl.to(o,{{v:{n},duration:.8,ease:"power2.out",onUpdate:()=>{{el.textContent=Math.round(o.v);}}}},0.25);}})();\n'
               f'tl.to("#{sid}-bar",{{width:"{min(n,10)*10}%",duration:.8,ease:"power2.out"}},0.25);\n')
    js += f'tl.fromTo("#{sid}-note",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"back.out(2)"}},{T(L,1,-.05)});\n'
    return h, js


def g_clock(sid, L, dark):
    """il tecnico: omino che cammina sulla strada che scorre, orologio che gira sopra; X, sparisce;
    una penna disegna il balcone con la persona affacciata che aspetta"""
    dashes = "".join(f'<i style="left:{x}px"></i>' for x in range(0, 3200, 160))
    houses = "".join(f'<div class="hz" style="left:{x}px;height:{h}px;width:{w}px"><span></span><span></span></div>'
                     for x, h, w in [(30, 150, 140), (210, 210, 120), (370, 130, 170), (590, 230, 130), (760, 160, 150),
                                     (950, 200, 120), (1110, 140, 170), (1330, 220, 130), (1500, 150, 150), (1690, 190, 140),
                                     (1880, 130, 160), (2080, 220, 120), (2240, 160, 150), (2430, 200, 140)])
    walk_end = T(L, 3, .05)
    steps = max(int((walk_end - T(L, 1, -.4)) / .36), 1)
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-ck" class="ck2"><div class="ck2-f"><i id="{sid}-hh" class="hh"></i><i id="{sid}-mm" class="mm"></i><b></b></div>
      <div class="ck2-t"><small>Il tecnico arriva</small><span id="{sid}-slot">08:30 – 10:00</span><em id="{sid}-late">ore 10:15</em></div></div>
    <div id="{sid}-world" class="world">
      <div id="{sid}-hs" class="hstrip">{houses}</div>
      <div class="road"><div id="{sid}-dl" class="dl">{dashes}</div></div>
      <svg id="{sid}-man" class="man2" viewBox="0 0 120 200" width="120" height="200">
        <g stroke="#fff" stroke-width="9" stroke-linecap="round" fill="none">
          <circle cx="60" cy="26" r="18" fill="#FFC23B" stroke="none"/>
          <rect x="38" y="4" width="44" height="12" rx="4" fill="#F07A1A" stroke="none"/>
          <line x1="60" y1="46" x2="60" y2="112"/>
          <g id="{sid}-a1"><line x1="60" y1="58" x2="60" y2="104"/></g>
          <g id="{sid}-a2"><line x1="60" y1="58" x2="60" y2="104"/><rect x="52" y="98" width="22" height="16" rx="3" fill="#F07A1A" stroke="none"/></g>
          <g id="{sid}-l1"><line x1="60" y1="112" x2="60" y2="186"/></g>
          <g id="{sid}-l2"><line x1="60" y1="112" x2="60" y2="186"/></g>
        </g></svg>
      <svg id="{sid}-x" class="xmark" viewBox="0 0 200 200" width="230" height="230">
        <path id="{sid}-x1" d="M25 25 L175 175" pathLength="1" stroke="{RED}" stroke-width="22" stroke-linecap="round" stroke-dasharray="1" stroke-dashoffset="1"/>
        <path id="{sid}-x2" d="M175 25 L25 175" pathLength="1" stroke="{RED}" stroke-width="22" stroke-linecap="round" stroke-dasharray="1" stroke-dashoffset="1"/></svg>
    </div>
    <svg id="{sid}-balc" class="balc" viewBox="0 0 520 460" width="520" height="460">
      <g fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">
        <path class="dr" d="M70 20 L450 20 L450 300 L70 300 Z" pathLength="1"/>
        <path class="dr" d="M260 20 L260 300" pathLength="1"/>
        <path class="dr" d="M215 150 m-34 0 a34 34 0 1 0 68 0 a34 34 0 1 0 -68 0" pathLength="1"/>
        <path class="dr" d="M215 184 L215 268 M215 205 L160 262 M215 205 L270 262" pathLength="1"/>
        <path class="dr" d="M20 262 L500 262 M20 300 L500 300" pathLength="1"/>
        <path class="dr" d="M60 262 L60 380 M120 262 L120 380 M180 262 L180 380 M240 262 L240 380 M300 262 L300 380 M360 262 L360 380 M420 262 L420 380 M480 262 L480 380" pathLength="1"/>
        <path class="dr" d="M10 380 L510 380 L490 420 L30 420 Z" pathLength="1"/>
      </g></svg>
    <svg id="{sid}-pen" class="pen" viewBox="0 0 60 160" width="54" height="144"><path d="M18 0 h24 v120 l-12 36 l-12 -36 z" fill="#FFC23B"/><path d="M18 0 h24 v18 h-24z" fill="#E3262F"/><path d="M24 138 l6 18 l6 -18z" fill="#222"/></svg>
  </div>'''
    # orologio sopra: gira per tutta la scena
    js = (f'tl.fromTo("#{sid}-ck",{{y:-40,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"power3.out"}},0.05);\n'
          f'tl.fromTo("#{sid}-mm",{{rotation:180}},{{rotation:180+360*3,duration:6.5,ease:"none"}},0);\n'
          f'tl.fromTo("#{sid}-hh",{{rotation:255}},{{rotation:310,duration:6.5,ease:"none"}},0);\n'
          f'tl.fromTo("#{sid}-late",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.3,ease:"power4.in"}},{T(L,3,.05)});\n'
          f'tl.to("#{sid}-slot",{{opacity:.35,duration:.2}},{T(L,3,.05)});\n'
          # strada e omino
          f'tl.fromTo("#{sid}-world",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.45,ease:"power3.out"}},{T(L,1,-.45)});\n'
          f'tl.fromTo("#{sid}-dl",{{x:0}},{{x:-1440,duration:{walk_end - T(L,1,-.4):.2f},ease:"none"}},{T(L,1,-.4)});\n'
          f'tl.fromTo("#{sid}-hs",{{x:0}},{{x:-700,duration:{walk_end - T(L,1,-.4):.2f},ease:"none"}},{T(L,1,-.4)});\n'
          f'tl.fromTo("#{sid}-man",{{y:0}},{{y:-8,duration:.18,ease:"sine.inOut",yoyo:true,repeat:{steps * 2 - 1}}},{T(L,1,-.4)});\n')
    for part, a0 in ((f"{sid}-l1", 28), (f"{sid}-l2", -28), (f"{sid}-a1", -30), (f"{sid}-a2", 30)):
        oy = 112 if "-l" in part else 58
        js += (f'tl.fromTo("#{part}",{{rotation:{a0},svgOrigin:"60 {oy}"}},{{rotation:{-a0},svgOrigin:"60 {oy}",duration:.36,'
               f'ease:"sine.inOut",yoyo:true,repeat:{steps - 1}}},{T(L,1,-.4)});\n')
    # X sull'omino, sparisce
    js += (f'tl.to("#{sid}-x1",{{strokeDashoffset:0,duration:.16,ease:"power2.out"}},{T(L,3,.05)});\n'
           f'tl.to("#{sid}-x2",{{strokeDashoffset:0,duration:.16,ease:"power2.out"}},{T(L,3,.22)});\n'
           f'tl.to("#{sid}-world",{{opacity:0,scale:.9,filter:"blur(8px)",duration:.3,ease:"power2.in"}},{T(L,3,.55)});\n')
    # la penna disegna balcone e persona affacciata
    t0 = T(L, 3, .7)
    seg = [(0, (70, 20)), (1, (260, 20)), (2, (215, 116)), (3, (215, 184)), (4, (20, 262)), (5, (60, 262)), (6, (10, 380))]
    js += f'tl.fromTo("#{sid}-pen",{{opacity:0}},{{opacity:1,duration:.15}},{t0 - .1:.2f});\n'
    for k, (i, (px, py)) in enumerate(seg):
        tt = t0 + k * .2
        js += (f'tl.to("#{sid}-pen",{{x:{px},y:{py},duration:.12,ease:"power2.out"}},{tt - .1:.2f});\n'
               f'tl.fromTo("#{sid}-balc .dr:nth-child({i + 1})",{{strokeDasharray:1,strokeDashoffset:1}},{{strokeDashoffset:0,duration:.22,ease:"power1.inOut"}},{tt:.2f});\n')
    js += f'tl.to("#{sid}-pen",{{opacity:0,x:520,y:-40,rotation:30,duration:.3,ease:"power2.in"}},{t0 + len(seg) * .2:.2f});\n'
    return h, js


def g_battery(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-ph" class="hph"><div class="hs">((·)) Hotspot attivo</div><div class="bat"><i id="{sid}-lvl"></i></div><b id="{sid}-pc">64%</b></div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-ph",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"power3.out"}},0.05);\n'
          f'(function(){{const el=document.querySelector("#{sid}-pc");const o={{v:64}};el.textContent="64%";'
          f'tl.to(o,{{v:9,duration:{max(T(L,2)-0.4,1):.2f},ease:"power1.in",onUpdate:()=>{{el.textContent=Math.round(o.v)+"%";}}}},0.4);}})();\n'
          f'tl.fromTo("#{sid}-lvl",{{width:"64%",backgroundColor:"{GREEN}"}},{{width:"9%",backgroundColor:"{RED}",duration:{max(T(L,2)-0.4,1):.2f},ease:"power1.in"}},0.4);\n'
          f'tl.to("#{sid}-ph",{{keyframes:{{x:[0,-8,8,-5,0]}},duration:.3}},{T(L,3,.1)});\n')
    return h, js


def g_cc(sid, L, dark):
    h = f'''
  <div id="{sid}-ph" class="gfx chat">
    <div class="chat-head"><div class="av">☏</div><div><b>Servizio clienti</b><span>Pratica n. 4471… in lavorazione</span></div></div>
    <div id="{sid}-typ" class="msg typ typabs"><i></i><i></i><i></i></div>
    <div id="{sid}-m1" class="msg">Ci risulta che lei non voglia più la fibra.</div>
    <div id="{sid}-m2" class="msg me">Ma io la sto aspettando da 24 giorni.</div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-ph",{{y:70,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"power3.out"}},0.05);\n'
          f'tl.fromTo("#{sid}-typ i",{{y:0}},{{keyframes:{{y:[0,-10,0]}},duration:.45,stagger:.12,repeat:2}},0.4);\n'
          f'tl.to("#{sid}-typ",{{opacity:0,duration:.15}},{T(L,2,-.1)});\n'
          f'tl.fromTo("#{sid}-m1",{{y:30,opacity:0,scale:.9}},{{y:0,opacity:1,scale:1,duration:.35,ease:"back.out(1.8)"}},{T(L,2,-.05)});\n'
          f'tl.fromTo("#{sid}-m2",{{y:30,opacity:0,scale:.9}},{{y:0,opacity:1,scale:1,duration:.35,ease:"back.out(1.8)"}},{T(L,2,.9)});\n')
    return h, js


def g_quote(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-q" class="qcard"><div class="qm">“</div><p>Non chiedevamo la luna.<br>Chiedevamo semplicemente una connessione internet.</p><small>— dal blog di chi l'ha vissuto</small></div>
    <div id="{sid}-st" class="vstamp">STORIA VERA</div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-q",{{y:70,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"power3.out"}},0.05);\n'
          f'tl.fromTo("#{sid}-st",{{scale:2.6,opacity:0,rotation:-30}},{{scale:1,opacity:1,rotation:-10,duration:.28,ease:"power4.in"}},{T(L,0,.4)});\n'
          f'tl.fromTo("#{sid}-q",{{x:0}},{{keyframes:{{x:[0,-9,7,-4,0]}},duration:.25}},{T(L,0,.68)});\n')
    return h, js


def g_scale(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div class="pole"></div><div class="base"></div>
    <div id="{sid}-beam" class="beam">
      <div class="pan pl"><span>Compagnia</span></div>
      <div class="pan pr"><span>Cliente</span></div>
    </div>
    <div id="{sid}-heart" class="heart">♥</div>
    <div id="{sid}-say" class="say">Non ti conviene cambiare.</div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-beam",{{rotation:-14,opacity:0}},{{rotation:-12,opacity:1,duration:.5}},0.05);\n'
          f'tl.to("#{sid}-beam",{{rotation:14,duration:.8,ease:"elastic.out(1,.5)"}},{T(L,2)});\n'
          f'tl.fromTo("#{sid}-heart",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"back.out(3)"}},{T(L,3,.2)});\n'
          f'tl.fromTo("#{sid}-say",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"back.out(2.2)"}},{T(L,8,.1)});\n')
    return h, js


def g_stars(sid, L, dark):
    stars = "".join(f'<i id="{sid}-st{i}">★</i>' for i in range(5))
    h = f'''
  <div id="{sid}-rev" class="gfx rev">
    <div class="rev-h">Recensioni Google</div>
    <div class="rev-s"><b>5,0</b><div class="stars">{stars}</div></div>
  </div>
  <div id="{sid}-phone" class="phone"><video id="{sid}-revvid" class="clip" data-start="0.35" data-duration="3.6" data-track-index="3"
       src="assets/recensioni.mp4" muted playsinline></video></div>'''
    js = f'tl.fromTo("#{sid}-rev",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"power3.out"}},0.05);\n'
    js += f'tl.fromTo("#{sid}-phone",{{y:500,opacity:0,rotation:8}},{{y:0,opacity:1,rotation:0,duration:.55,ease:"power3.out"}},0.2);\n'
    for i in range(5):
        js += f'tl.fromTo("#{sid}-st{i}",{{scale:0,color:"#444"}},{{scale:1,color:"{GOLD}",duration:.3,ease:"back.out(3)"}},{T(L,1,.05 + i * .12)});\n'
    return h, js


def g_pin(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-ring" class="ring"></div>
    <svg id="{sid}-pin" class="pin" viewBox="0 0 120 160" width="150" height="200">
      <path d="M60 4C30 4 8 27 8 56c0 38 52 96 52 96s52-58 52-96C112 27 90 4 60 4z" fill="{RED}"/><circle cx="60" cy="56" r="20" fill="#fff"/></svg>
    <div id="{sid}-lab" class="pinlab"><b>RISPARMIA FACILE</b><span>Via Garibaldi 86 · Livorno</span><em>di fronte a Franza · accanto a Credipass</em></div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-pin",{{y:-300,opacity:0}},{{y:0,opacity:1,duration:.75,ease:"bounce.out"}},{T(L,0,.2)});\n'
          f'tl.fromTo("#{sid}-ring",{{scale:.2,opacity:.9}},{{scale:2.6,opacity:0,duration:1.5,ease:"power2.out",repeat:5}},{T(L,0,.9)});\n'
          f'tl.fromTo("#{sid}-lab",{{y:30,opacity:0,filter:"blur(10px)"}},{{y:0,opacity:1,filter:"blur(0px)",duration:.5,ease:"power3.out"}},{T(L,2)});\n')
    return h, js


exec(open("gfx_casa.py").read())

GFX = {"mail": g_mail, "bill": g_bill, "calls": g_calls, "chat": g_chat, "neon": g_neon, "target": g_target,
       "calendar": g_calendar, "crisis": g_crisis, "logo": g_logo, "shop": g_shop, "consult": g_consult, "scale": g_scale,
       "stars": g_stars, "pin": g_pin, "day": g_day, "clock": g_clock, "battery": g_battery, "cc": g_cc, "quote": g_quote, **GFX_CASA}

CSS = f'''
    .line {{ position:absolute; left:0; width:{W}px; text-align:center; line-height:1.1; white-space:nowrap; }}
    .line .in, .line .w {{ display:inline-block; }}
    .gfx-free {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; font-family:Inter,sans-serif; }}
    .gfx {{ position:absolute; left:{(W - 640) // 2}px; top:330px; width:640px; border-radius:34px; padding:38px 44px;
            box-shadow:0 30px 80px rgba(0,0,0,.4); font-family:Inter,sans-serif; background:#fff; color:#111; }}
    .gfx.dark {{ background:#17191B; color:#fff; }}
    /* mail */
    .mbox {{ position:absolute; left:340px; top:470px; width:400px; height:300px; background:#2B2F33; border-radius:150px 150px 26px 26px; box-shadow:0 30px 70px rgba(0,0,0,.3); }}
    .mslot {{ position:absolute; left:80px; top:110px; width:240px; height:26px; border-radius:13px; background:#0C0D0E; }}
    .mflag {{ position:absolute; right:-34px; top:60px; width:20px; height:150px; background:{RED}; border-radius:6px; }}
    .mflag::after {{ content:""; position:absolute; left:0; top:0; width:70px; height:46px; background:{RED}; border-radius:6px; }}
    .mpost {{ position:absolute; left:170px; top:300px; width:60px; height:120px; background:#2B2F33; }}
    .env {{ position:absolute; left:400px; top:340px; width:280px; height:180px; background:#FFF; border-radius:14px; box-shadow:0 20px 50px rgba(0,0,0,.3);
            display:flex; align-items:flex-end; justify-content:center; padding-bottom:26px; font:900 28px Inter; letter-spacing:.2em; color:{RED}; overflow:hidden; }}
    .env-flap {{ position:absolute; left:0; top:-140px; width:280px; height:280px; transform:rotate(45deg) scale(.72); transform-origin:center; background:#F1EFEA; border-radius:18px; }}
    .ntf {{ position:absolute; left:140px; top:360px; width:800px; height:150px; border-radius:36px; background:rgba(255,255,255,.96);
            box-shadow:0 24px 70px rgba(0,0,0,.25); display:flex; align-items:center; gap:28px; padding:0 34px; color:#111; }}
    .ntf-ic {{ width:84px; height:84px; border-radius:22px; background:{ORANGE_W}; color:#fff; font:900 52px Inter; display:flex; align-items:center; justify-content:center; }}
    .ntf b {{ display:block; font-size:30px; color:#555; }} .ntf span {{ display:block; font-size:40px; font-weight:800; }}
    /* bill */
    .bill-head {{ font-weight:900; font-size:28px; letter-spacing:.1em; display:flex; align-items:center; gap:14px; margin-bottom:22px; opacity:.8; }}
    .bill-head .dot {{ width:20px; height:20px; border-radius:50%; background:{RED}; display:inline-block; }}
    .row {{ display:flex; justify-content:space-between; font-size:38px; font-weight:700; padding:12px 0; }}
    .row b {{ font-weight:900; }} .row.tot {{ font-size:50px; }} .row.tot b {{ color:{RED}; }}
    .sep {{ height:3px; background:rgba(255,255,255,.2); margin:14px 0; }}
    .stamp {{ position:absolute; right:30px; top:40px; border:8px solid {RED}; color:{RED}; font:900 64px Inter; letter-spacing:.08em; padding:4px 20px; border-radius:14px; }}
    /* calls */
    .web {{ position:absolute; left:160px; top:340px; width:720px; height:440px; border-radius:26px; background:#fff; color:#111; overflow:hidden; box-shadow:0 30px 80px rgba(0,0,0,.4); }}
    .web-bar {{ height:62px; background:#E7E7E7; display:flex; align-items:center; gap:10px; padding:0 22px; font:700 28px Inter; color:#555; }}
    .web-bar i {{ width:16px; height:16px; border-radius:50%; background:#BDBDBD; display:inline-block; }}
    .web-bar span {{ margin-left:20px; background:#fff; border-radius:16px; padding:4px 18px; }}
    .qrow {{ display:flex; align-items:center; gap:22px; padding:30px 36px 0; font:800 32px Inter; white-space:nowrap; }}
    .qrow i {{ height:22px; border-radius:11px; background:#D6E9E6; flex:none; }} .qrow b {{ margin-left:auto; color:{GREEN}; }}
    .call {{ position:absolute; width:700px; height:140px; border-radius:30px; background:rgba(20,22,24,.94); color:#fff; display:flex; align-items:center; gap:24px; padding:0 30px; box-shadow:0 20px 60px rgba(0,0,0,.5); }}
    .call-ic {{ width:80px; height:80px; border-radius:50%; background:{GREEN}; font:900 46px Inter; display:flex; align-items:center; justify-content:center; }}
    .call b {{ display:block; font-size:34px; }} .call span {{ display:block; font-size:28px; opacity:.75; }}
    .bub {{ position:absolute; right:-30px; top:-46px; background:{ORANGE}; color:#fff; font:900 30px Inter; padding:12px 22px; border-radius:22px 22px 22px 4px; white-space:nowrap; }}
    /* chat */
    .chat {{ background:#0F1A16; color:#fff; padding:0 0 30px; overflow:hidden; }}
    .chat-head {{ display:flex; align-items:center; gap:20px; padding:24px 30px; background:#1D2B26; }}
    .chat-head .av {{ width:70px; height:70px; border-radius:50%; background:#5B7F73; font:900 36px Inter; display:flex; align-items:center; justify-content:center; }}
    .chat-head b {{ display:block; font-size:34px; }} .chat-head span {{ display:block; font-size:28px; color:#7FD8A9; }}
    .msg {{ margin:22px 30px 0; background:#24332D; border-radius:6px 28px 28px 28px; padding:20px 26px; font:600 34px Inter; line-height:1.25; width:fit-content; max-width:520px; }}
    .typ {{ display:flex; gap:10px; }} .typ i {{ width:16px; height:16px; border-radius:50%; background:#9FB5AC; display:inline-block; }}
    /* neon shop */
    .shopf {{ position:absolute; left:160px; top:330px; width:760px; height:540px; background:#17112A; border-radius:24px; box-shadow:0 0 0 6px #2C2150, 0 40px 90px rgba(0,0,0,.6); }}
    .sign {{ position:absolute; left:60px; top:34px; width:640px; height:110px; border-radius:18px; border:5px solid #C9A6FF; color:#F2E8FF; font:900 62px Inter; letter-spacing:.06em;
             display:flex; align-items:center; justify-content:center; gap:16px; text-shadow:0 0 12px #B98CFF, 0 0 34px {VIOLET}; box-shadow:0 0 30px {VIOLET}, inset 0 0 24px {VIOLET}; }}
    .sign em {{ color:{GOLD}; font-style:normal; text-shadow:0 0 18px {GOLD}; }}
    .win {{ position:absolute; left:60px; top:190px; width:420px; height:300px; background:linear-gradient(160deg,#3A2B6E,#1C1438); border-radius:12px; }}
    .door {{ position:absolute; left:520px; top:190px; width:180px; height:350px; background:#0D0918; border-radius:12px 12px 0 0; }}
    .tag {{ position:absolute; left:30px; top:40px; background:{RED}; color:#fff; font:800 28px Inter; padding:16px 22px; border-radius:12px; line-height:1.1; }}
    .tag b {{ font-size:38px; }} .tag.t2 {{ left:200px; top:150px; background:{GOLD}; color:#2A1606; }}
    /* target */
    .man {{ position:absolute; left:{W // 2 - 130}px; top:420px; }}
    .cross {{ position:absolute; border-radius:50%; border:6px solid {RED}; }}
    .cross.r1 {{ left:{W // 2 - 190}px; top:370px; width:380px; height:380px; }}
    .cross.r2 {{ left:{W // 2 - 110}px; top:450px; width:220px; height:220px; border-width:4px; }}
    .hair {{ position:absolute; background:{RED}; }}
    .hair.h {{ left:{W // 2 - 240}px; top:557px; width:480px; height:5px; }} .hair.v {{ left:{W // 2 - 2}px; top:320px; width:5px; height:480px; }}
    .code {{ position:absolute; left:0; width:{W}px; top:800px; text-align:center; font:900 46px 'Space Mono',monospace; color:#111; }}
    .qtag {{ position:absolute; left:640px; top:350px; border:6px solid {RED}; color:{RED}; font:900 34px Inter; padding:8px 16px; border-radius:10px; }}
    /* calendar */
    .cal {{ position:absolute; left:{W // 2 - 240}px; top:340px; width:480px; height:500px; border-radius:30px; background:#fff; box-shadow:0 30px 80px rgba(0,0,0,.25); overflow:hidden; }}
    .cal-top {{ height:110px; background:{RED}; color:#fff; font:900 50px Inter; letter-spacing:.12em; display:flex; align-items:center; justify-content:center; }}
    .cal-body {{ position:relative; height:390px; perspective:900px; }}
    .day {{ position:absolute; inset:0; background:#fff; display:flex; flex-direction:column; align-items:center; justify-content:center; transform-origin:top center; }}
    .cal-note {{ position:absolute; left:0; bottom:26px; width:100%; text-align:center; font:italic 600 30px 'Playfair Display Italic',serif; color:{ORANGE_W}; z-index:40; }}
    .day span {{ font:900 200px Inter; color:#111; line-height:1; letter-spacing:-.05em; }} .day em {{ font:italic 600 34px 'Playfair Display Italic',serif; color:{ORANGE}; }}
    /* crisis */
    .tick {{ position:absolute; left:0; top:330px; width:{W}px; height:84px; background:{RED}; display:flex; align-items:center; overflow:hidden; color:#fff; }}
    .tick b {{ flex:none; background:#fff; color:{RED}; font:900 34px Inter; height:84px; padding:0 22px; display:flex; align-items:center; z-index:2; }}
    .tick-m {{ position:relative; flex:1; height:84px; overflow:hidden; }}
    .tick-m span {{ position:absolute; left:0; top:20px; white-space:nowrap; font:800 36px Inter; }}
    .slot {{ position:absolute; top:480px; width:290px; height:360px; border-radius:28px; background:#16181A; display:flex; flex-direction:column; align-items:center; justify-content:flex-end; padding-bottom:30px; color:#fff; }}
    .slot.s1 {{ left:60px; }} .slot.s2 {{ left:395px; }} .slot.s3 {{ left:730px; }}
    .slot b {{ font:900 56px Inter; margin-top:16px; color:{ORANGE}; }} .slot b.red {{ color:{RED}; }} .slot span {{ font:700 30px Inter; opacity:.85; }}
    .rad {{ display:flex; gap:10px; }} .rad i {{ width:26px; height:140px; border-radius:13px; background:linear-gradient(#7A8A93,#4A565C); display:inline-block; }}
    .wash {{ width:160px; height:170px; border-radius:20px; background:#E9E9E9; display:flex; align-items:center; justify-content:center; }}
    .drum {{ width:110px; height:110px; border-radius:50%; border:12px solid #9AA4AA; background:radial-gradient(circle at 35% 35%,#7FC3E8,#2E6D8E); border-top-color:#5A6970; }}
    .mini {{ width:200px; height:140px; border-radius:16px; background:#fff; color:{RED}; font:900 50px Inter; display:flex; align-items:center; justify-content:center; }}
    /* burst */
    .logocard {{ position:absolute; left:{W // 2 - 440}px; top:470px; width:880px; padding:34px 40px; background:#fff; border-radius:28px; box-shadow:0 20px 60px rgba(0,0,0,.45); }}
    .logocard img {{ display:block; width:100%; }}
    .shop {{ position:absolute; left:{W // 2 - 330}px; top:330px; width:660px; height:860px; border-radius:30px; overflow:hidden; box-shadow:0 24px 70px rgba(0,0,0,.5); border:6px solid #fff; }}
    .shop img {{ width:100%; height:100%; object-fit:cover; object-position:50% 20%; transform-origin:50% 15%; }}
    .minicta {{ position:absolute; left:50%; top:290px; transform:translateX(-50%); padding:12px 26px; border-radius:40px; background:rgba(255,255,255,.08); border:1px solid rgba(255,255,255,.18); color:#E8E8E8; font:600 30px Inter,sans-serif; white-space:nowrap; }}
    .rays {{ position:absolute; left:{W // 2 - 500}px; top:100px; width:1000px; height:1000px; }}
    .rays i {{ position:absolute; left:490px; top:0; width:20px; height:500px; transform-origin:10px 500px; background:linear-gradient(rgba(255,194,59,0),rgba(255,194,59,.35)); display:block; }}
    .shield {{ position:absolute; left:{W // 2 - 85}px; top:520px; filter:drop-shadow(0 0 14px rgba(255,194,59,.3)); }}
    /* consult */
    .nocall {{ position:absolute; left:{W // 2 - 130}px; top:420px; width:260px; height:260px; border-radius:50%; background:#1D1F22; display:flex; align-items:center; justify-content:center; }}
    .nocall span {{ font:900 140px Inter; color:#fff; }}
    .nocall i {{ position:absolute; left:20px; top:122px; width:220px; height:16px; border-radius:8px; background:{RED}; transform:rotate(-40deg); display:block; }}
    .badge {{ position:absolute; left:300px; top:420px; width:700px; height:270px; border-radius:30px; background:#121A14; border:3px solid {NEON};
              box-shadow:0 0 40px rgba(57,255,20,.25); display:flex; align-items:center; gap:30px; padding:0 36px; color:#fff; }}
    .ownph {{ width:170px; height:170px; border-radius:50%; object-fit:cover; border:4px solid {NEON}; flex:none; }}
    .badge b {{ display:block; font:900 46px Inter; }} .badge span {{ display:block; font:700 30px Inter; opacity:.7; }}
    .badge em {{ display:block; font:800 30px Inter; color:{NEON}; font-style:normal; margin-top:12px; }}
    /* scale */
    .pole {{ position:absolute; left:{W // 2 - 8}px; top:420px; width:16px; height:380px; background:#222; border-radius:8px; }}
    .base {{ position:absolute; left:{W // 2 - 120}px; top:790px; width:240px; height:30px; background:#222; border-radius:15px; }}
    .beam {{ position:absolute; left:{W // 2 - 360}px; top:410px; width:720px; height:14px; background:#222; border-radius:7px; transform-origin:center; }}
    .pan {{ position:absolute; top:14px; width:240px; height:170px; }}
    .pan::before {{ content:""; position:absolute; left:118px; top:0; width:4px; height:90px; background:#555; }}
    .pan span {{ position:absolute; left:0; top:90px; width:240px; height:80px; border-radius:0 0 120px 120px; background:#E2E0DA; font:900 34px Inter; color:#333; display:flex; align-items:center; justify-content:center; }}
    .pan.pl {{ left:-100px; }} .pan.pr {{ right:-100px; }} .pan.pr span {{ background:{GREEN}; color:#fff; }}
    .heart {{ position:absolute; left:800px; top:330px; font:900 110px Inter; color:{RED}; }}
    .say {{ position:absolute; left:120px; top:640px; background:#fff; color:{VIOLET}; font:italic 700 40px 'Playfair Display Italic',serif; padding:22px 32px; border-radius:30px 30px 30px 6px; box-shadow:0 20px 50px rgba(0,0,0,.15); }}
    /* stars */
    .rev {{ background:#fff; color:#111; padding:26px 40px; }}
    .cta {{ position:absolute; left:0; width:{W}px; text-align:center; color:#fff; font-family:Inter,sans-serif; }}
    .cta-t {{ font:900 76px Inter; letter-spacing:-.03em; }}
    .cta-o {{ font:italic 600 44px 'Playfair Display Italic',serif; margin-top:10px; opacity:.95; }}
    .wa {{ display:inline-flex; align-items:center; gap:20px; margin-top:34px; padding:22px 44px 22px 30px; border-radius:70px; background:#25D366;
           box-shadow:0 14px 40px rgba(37,211,102,.45); font:900 62px Inter; letter-spacing:-.01em; color:#fff; }}
    .phone {{ position:absolute; left:{W // 2 - 160}px; top:600px; width:320px; height:620px; border-radius:46px; border:12px solid #0E0E10;
              background:#fff; overflow:hidden; box-shadow:0 30px 80px rgba(0,0,0,.6), 0 0 0 2px #333; }}
    .phone video {{ width:100%; height:100%; object-fit:cover; object-position:50% 0; display:block; }}
    .rev-h {{ font:800 30px Inter; color:#555; }} .rev-s {{ display:flex; align-items:center; gap:24px; margin:14px 0 18px; }}
    .rev-s b {{ font:900 96px Inter; letter-spacing:-.04em; }} .stars i {{ font-style:normal; font-size:66px; color:#444; display:inline-block; }}
    .rev-q {{ font:italic 600 30px 'Playfair Display Italic',serif; color:#333; margin-top:14px; line-height:1.25; }}
    /* fibra */
    .daycard {{ position:absolute; left:{W // 2 - 260}px; top:335px; width:520px; height:440px; border-radius:30px; background:#fff; color:#111; box-shadow:0 30px 80px rgba(0,0,0,.3); overflow:hidden; text-align:center; }}
    .dc-top {{ height:90px; background:{ORANGE}; color:#fff; font:900 46px Inter; letter-spacing:.2em; display:flex; align-items:center; justify-content:center; }}
    .dc-n {{ font:900 210px Inter; letter-spacing:-.05em; line-height:1.05; }}
    .dc-bar {{ margin:0 50px; height:22px; border-radius:11px; background:#E6E3DC; overflow:hidden; }} .dc-bar i {{ display:block; height:100%; background:{ORANGE}; border-radius:11px; }}
    .dc-l {{ font:italic 600 28px 'Playfair Display Italic',serif; color:#666; margin-top:12px; }}
    .dnote {{ position:absolute; left:{W // 2 + 80}px; top:780px; background:{RED}; color:#fff; font:800 32px Inter; padding:14px 26px; border-radius:22px; transform-origin:0 0; white-space:nowrap; }}
    .clk {{ position:absolute; left:{W // 2 - 400}px; top:380px; width:800px; height:400px; border-radius:34px; background:#0E2F32; border:3px solid rgba(255,255,255,.15); display:flex; align-items:center; gap:40px; padding:0 46px; color:#fff; }}
    .clk-face {{ position:relative; width:280px; height:280px; border-radius:50%; background:#fff; flex:none; }}
    .clk-face i {{ position:absolute; left:136px; bottom:140px; width:8px; border-radius:4px; background:#111; transform-origin:50% 100%; }}
    .clk-face .hh {{ height:80px; }} .clk-face .mm {{ height:115px; background:{ORANGE}; }}
    .clk-face b {{ position:absolute; left:128px; top:128px; width:24px; height:24px; border-radius:50%; background:#111; }}
    .clk-t small {{ display:block; font:700 30px Inter; opacity:.7; }} .clk-t span {{ display:block; font:900 62px Inter; margin:10px 0; }}
    .clk-t em {{ display:block; font:900 50px Inter; color:{RED}; font-style:normal; }}
    .hph {{ position:absolute; left:{W // 2 - 210}px; top:340px; width:420px; height:520px; border-radius:56px; border:14px solid #2A2D31; background:#111316; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:34px; color:#fff; }}
    .hs {{ font:800 30px Inter; color:#7FD8A9; }}
    .bat {{ position:relative; width:250px; height:110px; border:8px solid #fff; border-radius:20px; padding:8px; }}
    .bat::after {{ content:""; position:absolute; right:-24px; top:30px; width:14px; height:34px; background:#fff; border-radius:0 6px 6px 0; }}
    .bat i {{ display:block; height:100%; border-radius:8px; }}
    .hph b {{ font:900 96px Inter; }}
    .chat .msg.me {{ margin-left:auto; margin-right:30px; background:#2F6B4F; border-radius:28px 6px 28px 28px; }}
    .qcard {{ position:absolute; left:{W // 2 - 380}px; top:360px; width:760px; padding:40px 50px 36px; border-radius:30px; background:#fff; color:#111; box-shadow:0 30px 80px rgba(0,0,0,.2); }}
    .qm {{ font:900 150px 'Playfair Display Italic',serif; color:{ORANGE_W}; line-height:.6; height:70px; }}
    .qcard p {{ font:italic 600 46px 'Playfair Display Italic',serif; line-height:1.25; }}
    .qcard small {{ display:block; margin-top:20px; font:700 30px Inter; color:#777; }}
    .vstamp {{ position:absolute; left:540px; top:330px; border:8px solid {RED}; color:{RED}; font:900 52px Inter; letter-spacing:.08em; padding:4px 18px; border-radius:14px; background:rgba(255,255,255,.85); }}
    .ck2 {{ position:absolute; left:{W // 2 - 300}px; top:335px; width:600px; height:170px; border-radius:30px; background:rgba(0,0,0,.35); border:2px solid rgba(255,255,255,.15); display:flex; align-items:center; gap:30px; padding:0 30px; color:#fff; }}
    .ck2-f {{ position:relative; width:130px; height:130px; border-radius:50%; background:#fff; flex:none; }}
    .ck2-f i {{ position:absolute; left:62px; bottom:65px; width:6px; border-radius:3px; background:#111; transform-origin:50% 100%; }}
    .ck2-f .hh {{ height:36px; }} .ck2-f .mm {{ height:54px; background:{ORANGE}; }}
    .ck2-f b {{ position:absolute; left:57px; top:57px; width:16px; height:16px; border-radius:50%; background:#111; }}
    .ck2-t small {{ display:block; font:700 28px Inter; opacity:.75; }} .ck2-t span {{ display:block; font:900 52px Inter; }}
    .ck2-t em {{ display:block; font:900 40px Inter; color:{RED}; font-style:normal; }}
    .world {{ position:absolute; left:0; top:540px; width:{W}px; height:430px; overflow:hidden; transform-origin:50% 70%; }}
    .hstrip {{ position:absolute; left:0; bottom:110px; width:3200px; height:240px; }}
    .hz {{ position:absolute; bottom:0; background:rgba(255,255,255,.10); border-radius:8px 8px 0 0; }}
    .hz span {{ position:absolute; top:26px; width:26px; height:30px; background:rgba(255,194,59,.35); border-radius:4px; }}
    .hz span:first-child {{ left:22px; }} .hz span:last-child {{ right:22px; }}
    .road {{ position:absolute; left:0; bottom:0; width:{W}px; height:110px; background:#1B2224; border-top:5px solid rgba(255,255,255,.25); overflow:hidden; }}
    .dl {{ position:absolute; left:0; top:50px; width:3200px; height:12px; }}
    .dl i {{ position:absolute; top:0; width:80px; height:12px; border-radius:6px; background:#FFC23B; display:block; }}
    .man2 {{ position:absolute; left:{W // 2 - 60}px; bottom:96px; }}
    .xmark {{ position:absolute; left:{W // 2 - 115}px; bottom:80px; }}
    .balc {{ position:absolute; left:{W // 2 - 260}px; top:540px; }}
    .balc .dr {{ stroke-dasharray:1; stroke-dashoffset:1; }}
    .pen {{ position:absolute; left:{W // 2 - 260 - 27}px; top:{540 - 144}px; opacity:0; transform-origin:27px 144px; }}
    .nc2 {{ left:{W // 2 - 90}px; top:720px; width:180px; height:180px; }} .nc2 span {{ font-size:96px; }} .nc2 i {{ left:15px; top:82px; width:150px; height:14px; }}
    .typabs {{ position:absolute; left:0; top:120px; }}
    /* pin */
    .pin {{ position:absolute; left:{W // 2 - 75}px; top:330px; }}
    .ring {{ position:absolute; left:{W // 2 - 60}px; top:512px; width:120px; height:40px; border-radius:50%; border:5px solid {RED}; }}
    .pinlab {{ position:absolute; left:{W // 2 - 400}px; top:580px; width:800px; text-align:center; color:#fff; }}
    .pinlab b {{ display:block; font:900 62px Inter; letter-spacing:-.01em; color:#fff; }}
    .pinlab span {{ display:block; font:800 40px Inter; margin-top:8px; }}
    .pinlab em {{ display:block; font:italic 600 34px 'Playfair Display Italic',serif; opacity:.85; margin-top:8px; }}
'''
CSS += CSS_CASA


def load_voice_times():
    """Se esiste voce.words.json, ritorna la lista delle parole con tempi (s, e) per allineare le righe."""
    p = "voce.words.json"
    return json.load(open(p)) if os.path.exists(p) else None


GH = 570          # altezza del box grafica nello stack
GFX_SHIFT = 320   # le grafiche sono disegnate con top ~330: le riportiamo a ~10 nel box
CONN = 150        # linea tratteggiata tra grafica e testo
CENTER = 800      # il contenuto visibile resta centrato qui (dentro la safe zone)


def letters(text, kw):
    """parole -> lettere separate (per l'entrata ad arco), parole chiave colorate"""
    out, parts = [], text.split("*")
    for k, p in enumerate(parts):
        for w in p.split(" "):
            if not w:
                continue
            on = bool(k % 2 and kw)
            st = ""
            if on:
                glow = {NEON: "57,255,20", GOLD: "255,194,59"}.get(kw)
                st = f' style="color:{kw}' + (f';text-shadow:0 0 26px rgba({glow},.6)' if glow else "") + '"'
            glue = bool(out) and w[0] in "….,:;!?»"
            chars = "".join(f'<span class="ch">{esc(c)}</span>' for c in w)
            out.append(("" if glue or not out else " ") + f'<span class="w"{st}>{chars}</span>')
    return "".join(out)


def build_scene(sc, scene_t0, voice, vi):
    sid = sc["id"]
    ground, ink, grad = BG[sc["bg"]]
    dark = sc["bg"] != "white"
    first = sc is SCENE[0]
    last = sc is SCENE[-1]
    has_g = bool(sc.get("gfx"))
    idx = SCENE.index(sc)
    side = sc.get("travel", "x" if idx % 3 == 1 else "y")   # x = panoramica laterale, y = la camera scende
    prev_side = "y" if first else SCENE[idx - 1].get("travel", "x" if (idx - 1) % 3 == 1 else "y")
    t = 0.0 if first else (0.45 if has_g else 0.25)
    layout, L = [], []
    gh_s = sc.get("gh", GH)
    y_text0 = (gh_s + CONN) if has_g else 0
    for p_i, page in enumerate(sc["pages"]):
        sizes = [fit_size(tx, st) for tx, st, _ in page]
        heights = [int(s * (1.12 if st == "b" else 1.2)) for s, (_, st, _) in zip(sizes, page)]
        y = y_text0
        rows = []
        for (tx, st, kw), s, hh in zip(page, sizes, heights):
            if voice is not None and vi[0] < len(voice):
                t = max(t, voice[vi[0]]["s"] - scene_t0 - 0.05)
            rows.append([t, tx, st, kw, s, y, hh])
            L.append(t)
            y += hh
            n = nwords(tx)
            if voice is not None and vi[0] + n - 1 < len(voice):
                t = voice[vi[0] + n - 1]["e"] - scene_t0 + LINE_GAP
            else:
                t += 0.15 + n / WPS + LINE_GAP
            vi[0] += n
        layout.append((rows, t + PAGE_HOLD))
        t = t + PAGE_HOLD + 0.1
    cta_t = t
    dur = round(t + 0.05 + (CTA_HOLD if last else 0), 2)
    gh, gjs = GFX[sc["gfx"]](sid, L, dark, **sc.get("ga", {})) if has_g else ("", "")
    lines_html, js, li = [], [], 0
    # --- stack: il contenuto si allunga verso il basso e scorre su per tenere al centro l'ultimo arrivato
    def stack_y(content_h):
        return round(CENTER - content_h / 2)
    base_h = (gh_s + CONN) if has_g else 0
    js.append(f'tl.fromTo("#{sid}-stack",{{y:{stack_y(base_h + (layout[0][0][0][6] if not has_g else 0))}}},'
              f'{{y:{stack_y(base_h + (layout[0][0][0][6] if not has_g else 0))},duration:.01}},0);')
    for p_i, (rows, p_end) in enumerate(layout):
        if has_g:  # linea tratteggiata che porta l'occhio dalla grafica al testo, ridisegnata a ogni pagina
            ps = rows[0][0]
            if p_i == 0:
                js.append(f'tl.fromTo("#{sid}-conn path",{{strokeDashoffset:360}},{{strokeDashoffset:0,duration:.5,ease:"power2.out"}},{max(ps - .35, 0):.2f});')
            else:
                js.append(f'tl.set("#{sid}-conn path",{{strokeDashoffset:360}},{max(ps - .36, 0):.2f});')
                js.append(f'tl.to("#{sid}-conn path",{{strokeDashoffset:0,duration:.5,ease:"power2.out"}},{max(ps - .35, 0):.2f});')
        for r_i, (ls, tx, st, kw, s, yy, hh) in enumerate(rows):
            lid = f"{sid}-l{li}"
            li += 1
            fam = "'Playfair Display Italic', serif" if st == "i" else "Inter, sans-serif"
            weight = {"s": 700, "i": 600, "b": 900}[st]
            end_at = dur if p_i == len(layout) - 1 else p_end
            lines_html.append(
                f'  <div id="{lid}" class="clip line" data-start="{ls:.2f}" data-duration="{end_at - ls:.2f}" data-track-index="2" '
                f'style="top:{yy}px;font-size:{s}px;font-family:{fam};font-weight:{weight};font-style:{"italic" if st == "i" else "normal"};'
                f'letter-spacing:{"-0.01em" if st == "i" else "-0.035em"};color:{ink}"><div class="in">{letters(tx, kw)}</div></div>')
            # scroll dello stack: centra il contenuto visibile fino a questa riga
            content = base_h + sum(r[6] for r in rows[:r_i + 1])
            if not (first and li == 1):
                js.append(f'tl.to("#{sid}-stack",{{y:{stack_y(content)},duration:.4,ease:"power3.out"}},{max(ls - .05, 0):.2f});')
            nch = len(plain(tx))
            stg = min(0.035, max(0.012, (0.2 + nwords(tx) / WPS * .6) / max(nch, 1)))
            if first and li == 1:
                pass  # frame 0 = miniatura: la prima riga è già a schermo
            elif st == "b":
                js.append(f'tl.fromTo("#{lid} .ch",{{opacity:0,scale:2.2,filter:"blur(16px)"}},{{opacity:1,scale:1,filter:"blur(0px)",'
                          f'duration:.2,ease:"power4.in",stagger:.03}},{ls:.2f});')
            else:  # lettere che arrivano ad arco (dal basso a destra, ruotando) come nei reference
                js.append(f'tl.fromTo("#{lid} .ch",{{opacity:0,x:46,y:58,rotation:38,filter:"blur(6px)"}},{{opacity:1,x:0,y:0,rotation:0,filter:"blur(0px)",'
                          f'duration:.34,ease:"back.out(1.6)",stagger:{stg:.3f}}},{ls:.2f});')
            if p_i < len(layout) - 1:
                if side == "x":
                    js.append(f'tl.to("#{lid} .in",{{opacity:0,x:-420,filter:"blur(12px)",duration:.25,ease:"power2.in"}},{p_end - 0.22:.2f});')
                else:
                    js.append(f'tl.to("#{lid} .in",{{opacity:0,y:-70,scaleY:1.6,filter:"blur(14px)",duration:.2,ease:"power2.in"}},{p_end - 0.2:.2f});')
    if last:  # CTA finale: la camera scende sotto l'indirizzo
        rows_last = layout[-1][0]
        y_cta = rows_last[-1][5] + rows_last[-1][6] + 50
        lines_html.append(f'''  <div id="{sid}-cta" class="cta" style="top:{y_cta}px">
    <div class="cta-t">Passa a trovarci</div>
    <div class="cta-o">oppure scrivici su WhatsApp</div>
    <div id="{sid}-wa" class="wa">{WA_ICON}<span>329 418 8563</span></div>
  </div>''')
        content = base_h + sum(r[6] for r in rows_last) + 50 + CTA_H
        js.append(f'tl.to("#{sid}-stack",{{y:{stack_y(content)},duration:.6,ease:"power3.inOut"}},{cta_t:.2f});')
        js.append(f'tl.fromTo("#{sid}-cta",{{opacity:0,y:80}},{{opacity:1,y:0,duration:.5,ease:"power3.out"}},{cta_t + .25:.2f});')
        js.append(f'tl.fromTo("#{sid}-wa",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"back.out(2.2)"}},{cta_t + .6:.2f});')
        js.append(f'tl.to("#{sid}-wa",{{scale:1.06,duration:.35,ease:"sine.inOut",yoyo:true,repeat:3}},{cta_t + 1.2:.2f});')
    gbox = ""
    if has_g:
        gbox = f'''  <div class="gbox" style="height:{gh_s}px"><div class="ginner">{gh}</div></div>
  <svg id="{sid}-conn" class="conn" style="top:{gh_s}px" width="{W}" height="{CONN}" viewBox="0 0 {W} {CONN}"><path d="M 540 4 C 700 30, 380 70, 560 100 S 520 {CONN - 20}, 540 {CONN - 4}"
       fill="none" stroke="{"rgba(255,255,255,.6)" if dark else "rgba(0,0,0,.45)"}" stroke-width="6" stroke-dasharray="14 12 14 12 14 12 14 12 14 12 14 12 14 12 400" stroke-dashoffset="360"/></svg>'''
    # viaggio di camera: il contenuto della scena precedente esce trascinato, questo arriva dal lato opposto
    TRV = {"y": ("y", 900), "x": ("x", 1000)}
    travel_js = ""
    if not first:
        ax, d = TRV[prev_side]
        travel_js += (f'    tl.fromTo("#{sid}-travel",{{{ax}:{d},filter:"blur(10px)"}},{{{ax}:0,filter:"blur(0px)",'
                      f'duration:.42,ease:"power3.out"}},0);\n')
    if not last:
        ax, d = TRV[side]
        travel_js += (f'    tl.to("#{sid}-travel",{{{ax}:{-d},filter:"blur(10px)",duration:.3,ease:"power3.in"}},{dur - 0.3:.2f});\n')
    src = f'''<template>
  <style>
    #root {{ position:absolute; inset:0; overflow:hidden; background:{ground}; }}
    #{sid}-bg {{ position:absolute; inset:-6%; background:{grad}; }}
    #{sid}-blob {{ position:absolute; left:-200px; top:1100px; width:900px; height:900px; border-radius:50%;
                  background:radial-gradient(circle, {"rgba(255,255,255,.06)" if dark else "rgba(0,0,0,.035)"} 0%, rgba(0,0,0,0) 70%); }}
    #{sid}-flash {{ position:absolute; inset:0; background:#FFF3D6; pointer-events:none; }}
    .cam {{ position:absolute; inset:0; transform-origin:50% 45%; }}
    .stack {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; }}
    .gbox {{ position:absolute; left:0; top:0; width:{W}px; height:{GH}px; }}
    .ginner {{ position:absolute; left:0; top:-{GFX_SHIFT}px; width:{W}px; height:{H}px; }}
    .conn {{ position:absolute; left:0; top:{GH}px; }}
    .line .ch {{ display:inline-block; transform-origin:50% 80%; }}
    {CSS}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
  <div id="{sid}-bg"></div><div id="{sid}-blob"></div>
  <div id="{sid}-travel" class="cam"><div id="{sid}-cam" class="cam"><div id="{sid}-stack" class="stack">
{gbox}
{chr(10).join(lines_html)}
  </div></div></div>
  <div id="{sid}-flash"></div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#{sid}-flash",{{opacity:{0 if first else .12}}},{{opacity:0,duration:.2,ease:"power2.out"}},0);
{travel_js}
    tl.fromTo("#{sid}-bg",{{scale:1.08}},{{scale:1,duration:{dur},ease:"none"}},0);
    tl.fromTo("#{sid}-blob",{{x:0,y:0}},{{x:500,y:-300,duration:{dur},ease:"sine.inOut"}},0);
    tl.fromTo("#{sid}-cam",{{scale:1,rotation:{-0.6 if SCENE.index(sc) % 2 else 0.6}}},{{scale:1.05,rotation:0,duration:{dur},ease:"none"}},0);
{gjs}
{chr(10).join(js)}
    window.__timelines["{sid}"] = tl;
  </script>
</template>
'''
    return dur, src, L


def main():
    os.makedirs("compositions", exist_ok=True)
    voice = load_voice_times()
    vi = [0]
    hosts, t, timing, sfx_cues = [], 0.0, [], []
    for sc in SCENE:
        dur, src, L = build_scene(sc, t, voice, vi)
        open(f"compositions/{sc['id']}.html", "w").write(src)
        hosts.append(f'      <div id="{sc["id"]}" data-composition-id="{sc["id"]}" data-composition-src="compositions/{sc["id"]}.html" '
                     f'data-start="{t:.2f}" data-duration="{dur:.2f}" data-track-index="1" data-track-kind="graphics" '
                     f'data-width="{W}" data-height="{H}"></div>')
        sfx_cues.extend([dict(t=round(t + L[min(i, len(L) - 1)] + off, 2), n=n, v=v) for i, off, n, v in sc.get("sfx", [])])
        timing.append({"scene": sc["id"], "start": round(t, 2), "dur": dur, "L": [round(t + x, 2) for x in L],
                       "righe": [plain(l[0]) for p in sc["pages"] for l in p]})
        t += dur
    total = round(t, 2)
    # logo piccolo e discreto in alto (non nelle scene con ticker, logo grande o foto del negozio)
    st = {x["scene"]: (x["start"], x["start"] + x["dur"]) for x in timing}
    wm_html, wm_js = [], []
    for k, (a, b) in enumerate([(st["s02"][0], st["s05"][1]), (st["s07"][0], st["s11"][1])]):
        wm_html.append(f'      <div id="wm{k}" class="clip wm" data-start="{a:.2f}" data-duration="{b - a:.2f}" data-track-index="5">'
                       f'<img src="assets/logo.png" alt="Risparmia Facile"></div>')
        wm_js.append(f'tl.fromTo("#wm{k}",{{opacity:0,y:-20}},{{opacity:.92,y:0,duration:.5,ease:"power2.out"}},{a + .3:.2f});')
        wm_js.append(f'tl.to("#wm{k}",{{opacity:0,duration:.2}},{b - .2:.2f});')
    audio = ""
    if os.path.exists("assets/voce.wav"):
        audio = f'      <audio id="voce" src="assets/voce.wav" data-start="0" data-duration="{total}" data-track-index="3" data-volume="1"></audio>\n'
    json.dump(dict(total=total, cues=sfx_cues, svolta=st["s12"][0]), open("sfx.json", "w"), indent=1)
    if os.path.exists("assets/sfx.wav"):  # effetti + musica (mixati da mix_sfx.py)
        audio += f'      <audio id="sfx" src="assets/sfx.wav" data-start="0" data-duration="{total}" data-track-index="4" data-volume="1"></audio>\n'
    if False and os.path.exists("assets/voce_cta.wav"):  # la voce legge la CTA finale quando la camera ci arriva
        cta_at = timing[-1]["start"] + timing[-1]["dur"] - CTA_HOLD - 0.05 + 0.03
        audio += f'      <audio id="voce-cta" src="assets/voce_cta.wav" data-start="{cta_at:.2f}" data-duration="{total - cta_at:.2f}" data-track-index="6" data-volume="1"></audio>\n'
    if not os.path.exists("assets/sfx.wav") and os.path.exists("assets/musica.mp3"):
        audio += f'      <audio id="musica" src="assets/musica.mp3" data-start="0" data-duration="{total}" data-track-index="4" data-volume="0.12" data-fade-out="2"></audio>\n'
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
      #root {{ width:100%; height:100%; position:relative; }}
      .wm {{ position:absolute; left:50%; top:180px; width:280px; margin-left:-140px; padding:9px 14px; background:#fff;
             border-radius:14px; box-shadow:0 6px 20px rgba(0,0,0,.25); z-index:10; opacity:0; }}
      .wm img {{ display:block; width:100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}">
{chr(10).join(hosts)}
{chr(10).join(wm_html)}
{audio}    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join(wm_js)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
    open("index.html", "w").write(idx)
    json.dump(timing, open("timing.json", "w"), ensure_ascii=False, indent=1)
    print("durata totale", total, "s")


if __name__ == "__main__":
    main()
