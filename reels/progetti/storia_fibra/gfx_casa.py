"""Grafiche della storia 'La casa nuova' (fibra). Importate da build.py."""



def _pop(sel, at, ease="back.out(1.8)", y=40):
    return f'tl.fromTo("{sel}",{{y:{y},opacity:0,scale:.85}},{{y:0,opacity:1,scale:1,duration:.4,ease:"{ease}"}},{at});\n'


def g_keys(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <svg id="{sid}-hand" class="khand" viewBox="0 0 400 260" width="400" height="260"><path d="M20 200 C90 150 150 140 230 150 L340 140 C370 138 372 170 342 174 L260 182 C300 190 300 214 270 216 L120 228 C80 232 50 236 20 240 Z" fill="#E8C4A0" stroke="#111" stroke-width="5"/></svg>
    <div id="{sid}-keys" class="kkeys"><svg viewBox="0 0 200 200" width="200" height="200"><circle cx="70" cy="60" r="34" fill="none" stroke="#C99A2E" stroke-width="12"/>
      <path d="M96 82 L170 156 L150 176 L140 166 L130 176 L120 166 L104 150" fill="#E2B33C" stroke="#8A6A1A" stroke-width="4"/>
      <path d="M60 92 L40 170 L62 176 L66 160 L80 162 L84 146" fill="#BFC5CC" stroke="#6E757C" stroke-width="4"/></svg></div>
    <div id="{sid}-wall" class="kwall"><i id="{sid}-paint"></i><div id="{sid}-roll" class="kroll"><b></b><s></s></div></div>
    <div id="{sid}-sofa" class="ksofa"><b></b><i class="a1"></i><i class="a2"></i><s></s></div>
  </div>'''
    js = (f'tl.set("#{sid}-hand",{{opacity:1}},0);\n'
          f'tl.fromTo("#{sid}-keys",{{y:-360,rotation:-40}},{{y:0,rotation:8,duration:.7,ease:"bounce.out"}},0.15);\n'
          f'tl.to(["#{sid}-hand","#{sid}-keys"],{{opacity:0,y:-60,duration:.3,ease:"power2.in"}},{T(L,1,-.35)});\n'
          f'tl.fromTo("#{sid}-wall",{{opacity:0}},{{opacity:1,duration:.25}},{T(L,1,-.2)});\n'
          f'tl.fromTo("#{sid}-roll",{{x:-40}},{{x:560,duration:.9,ease:"power1.inOut"}},{T(L,1)});\n'
          f'tl.fromTo("#{sid}-paint",{{width:0}},{{width:640,duration:.9,ease:"power1.inOut"}},{T(L,1)});\n'
          f'tl.fromTo("#{sid}-sofa",{{y:-500,opacity:0}},{{y:0,opacity:1,duration:.55,ease:"bounce.out"}},{T(L,3,.1)});\n')
    return h, js


def g_dream(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-shop" class="dshop"><b>TELEFONIA</b><span>centro commerciale</span></div>
    <div id="{sid}-cloud" class="dcloud">
      <div class="tv"><div id="{sid}-scr" class="scr"><b>NETFLIX</b><span id="{sid}-play">▶ la vostra serie</span></div></div>
      <div class="dsofa"></div>
      <svg class="dppl" viewBox="0 0 260 150" width="260" height="150"><g fill="#FFC23B"><circle cx="80" cy="40" r="26"/><circle cx="180" cy="40" r="26" fill="#F7A6C4"/></g>
        <path d="M50 150 C50 90 110 90 110 150 Z" fill="#FFC23B"/><path d="M150 150 C150 90 210 90 210 150 Z" fill="#F7A6C4"/></svg>
      <div id="{sid}-heart" class="dheart">♥</div>
    </div>
  </div>'''
    js = (_pop(f"#{sid}-shop", 0.1) +
          f'tl.to("#{sid}-shop",{{opacity:0,scale:.6,y:-80,duration:.35,ease:"power2.in"}},{T(L,3,-.4)});\n'
          f'tl.fromTo("#{sid}-cloud",{{scale:.2,opacity:0}},{{scale:1,opacity:1,duration:.6,ease:"back.out(1.4)"}},{T(L,3,-.2)});\n'
          f'tl.fromTo("#{sid}-scr",{{backgroundColor:"#111"}},{{backgroundColor:"#B00710",duration:.5}},{T(L,5)});\n'
          f'tl.fromTo("#{sid}-play",{{opacity:0}},{{opacity:1,duration:.3}},{T(L,6)});\n'
          f'tl.fromTo("#{sid}-heart",{{scale:0,y:20}},{{scale:1,y:-20,duration:.5,ease:"back.out(2)"}},{T(L,4,.2)});\n')
    return h, js


def g_promise(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-p1" class="pstamp" style="top:350px">ENTRO 2 GIORNI<small>ti chiama il tecnico</small></div>
    <div id="{sid}-p2" class="pstamp" style="top:540px">ENTRO VENERDÌ<small>hai internet</small></div>
    <div id="{sid}-i1" class="picon" style="left:250px">💻<small>smart working</small></div>
    <div id="{sid}-i2" class="picon" style="left:590px">🔔<small>allarme</small></div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-p1",{{scale:2.4,opacity:0,rotation:-14}},{{scale:1,opacity:1,rotation:-4,duration:.26,ease:"power4.in"}},{T(L,2,.3)});\n'
          f'tl.fromTo("#{sid}-p2",{{scale:2.4,opacity:0,rotation:12}},{{scale:1,opacity:1,rotation:3,duration:.26,ease:"power4.in"}},{T(L,3,.2)});\n'
          f'tl.to(["#{sid}-p1","#{sid}-p2"],{{opacity:0,y:-40,duration:.3}},{T(L,4,-.3)});\n'
          + _pop(f"#{sid}-i1", T(L, 5)) + _pop(f"#{sid}-i2", T(L, 6)))
    return h, js


def g_sign(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-doc" class="sdoc"><b>CONTRATTO FIBRA</b><i></i><i></i><i></i><i style="width:60%"></i>
      <div class="sline">Firma</div>
      <svg class="ssig" viewBox="0 0 300 90" width="300" height="90"><path id="{sid}-sig" d="M10 60 C40 10 60 80 90 40 S140 20 150 60 S200 70 220 30 S270 50 290 40" fill="none" stroke="#1A3FBF" stroke-width="6" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg></div>
    <div id="{sid}-tag" class="stag">L'OFFERTA SCADE OGGI</div>
  </div>'''
    js = (_pop(f"#{sid}-doc", 0.1) +
          f'tl.fromTo("#{sid}-tag",{{scale:0,rotation:-20}},{{scale:1,rotation:-8,duration:.3,ease:"back.out(2.5)"}},{T(L,2)});\n'
          f'tl.to("#{sid}-tag",{{opacity:.35,duration:.12,yoyo:true,repeat:5}},{T(L,2,.4)});\n'
          f'tl.to("#{sid}-sig",{{strokeDashoffset:0,duration:.6,ease:"power1.inOut"}},{T(L,4,-.05)});\n')
    return h, js


def g_ring(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-ph" class="rph"><div class="rcall">📞</div><b>Tecnico</b><span>chiamata in arrivo</span></div>
    <div id="{sid}-cal" class="rcal"><div class="rc-top">APPUNTAMENTO</div><b>SABATO</b><span>mattina</span><div id="{sid}-ok" class="rok">✓</div></div>
  </div>'''
    js = (_pop(f"#{sid}-ph", 0.1) +
          f'tl.fromTo("#{sid}-ph",{{rotation:0}},{{keyframes:{{rotation:[0,-6,6,-6,6,-4,4,0]}},duration:.6,repeat:1}},{T(L,1)});\n'
          f'tl.to("#{sid}-ph",{{x:-180,scale:.8,duration:.4,ease:"power2.inOut"}},{T(L,2,-.3)});\n'
          f'tl.fromTo("#{sid}-cal",{{x:300,opacity:0}},{{x:0,opacity:1,duration:.45,ease:"back.out(1.5)"}},{T(L,2,-.2)});\n'
          f'tl.fromTo("#{sid}-ok",{{scale:0}},{{scale:1,duration:.35,ease:"back.out(3)"}},{T(L,4)});\n')
    return h, js


BALC = '''<svg id="{sid}-balc" class="balc" viewBox="0 0 520 460" width="520" height="460">
      <g fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">
        <path class="dr" d="M70 20 L450 20 L450 300 L70 300 Z" pathLength="1"/>
        <path class="dr" d="M260 20 L260 300" pathLength="1"/>
        <path class="dr" d="M215 150 m-34 0 a34 34 0 1 0 68 0 a34 34 0 1 0 -68 0" pathLength="1"/>
        <path class="dr" d="M215 184 L215 268 M215 205 L160 262 M215 205 L270 262" pathLength="1"/>
        <path class="dr" d="M20 262 L500 262 M20 300 L500 300" pathLength="1"/>
        <path class="dr" d="M60 262 L60 380 M120 262 L120 380 M180 262 L180 380 M240 262 L240 380 M300 262 L300 380 M360 262 L360 380 M420 262 L420 380 M480 262 L480 380" pathLength="1"/>
        <path class="dr" d="M10 380 L510 380 L490 420 L30 420 Z" pathLength="1"/>
      </g></svg>
    <svg id="{sid}-pen" class="pen" viewBox="0 0 60 160" width="54" height="144"><path d="M18 0 h24 v120 l-12 36 l-12 -36 z" fill="#FFC23B"/><path d="M18 0 h24 v18 h-24z" fill="#E3262F"/><path d="M24 138 l6 18 l6 -18z" fill="#222"/></svg>'''


def g_wait(sid, L, dark):
    """sabato: l'orologio gira, la penna disegna il balcone con la persona affacciata; passa un furgone che non si ferma; X"""
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-ck" class="ck2"><div class="ck2-f"><i id="{sid}-hh" class="hh"></i><i id="{sid}-mm" class="mm"></i><b></b></div>
      <div class="ck2-t"><small>Il tecnico arriva</small><span id="{sid}-slot">Sabato mattina</span><em id="{sid}-late">nessuno</em></div></div>
    {BALC.format(sid=sid)}
    <div id="{sid}-van" class="van">🚐</div>
    <svg id="{sid}-x" class="xmark2" viewBox="0 0 200 200" width="300" height="300">
      <path id="{sid}-x1" d="M25 25 L175 175" pathLength="1" stroke="{RED}" stroke-width="22" stroke-linecap="round" stroke-dasharray="1" stroke-dashoffset="1"/>
      <path id="{sid}-x2" d="M175 25 L25 175" pathLength="1" stroke="{RED}" stroke-width="22" stroke-linecap="round" stroke-dasharray="1" stroke-dashoffset="1"/></svg>
  </div>'''
    end = T(L, 3, 1.0)
    js = (f'tl.fromTo("#{sid}-ck",{{y:-40,opacity:0}},{{y:0,opacity:1,duration:.35,ease:"power3.out"}},0.05);\n'
          f'tl.fromTo("#{sid}-mm",{{rotation:0}},{{rotation:360*4,duration:{end:.2f},ease:"none"}},0);\n'
          f'tl.fromTo("#{sid}-hh",{{rotation:240}},{{rotation:330,duration:{end:.2f},ease:"none"}},0);\n'
          f'tl.fromTo("#{sid}-late",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.3,ease:"power4.in"}},{T(L,3,.05)});\n')
    t0 = 0.3
    seg = [(70, 20), (260, 20), (215, 116), (215, 184), (20, 262), (60, 262), (10, 380)]
    js += f'tl.fromTo("#{sid}-pen",{{opacity:0}},{{opacity:1,duration:.12}},{t0 - .1:.2f});\n'
    for k, (px, py) in enumerate(seg):
        tt = t0 + k * .17
        js += (f'tl.to("#{sid}-pen",{{x:{px},y:{py},duration:.1,ease:"power2.out"}},{tt - .08:.2f});\n'
               f'tl.fromTo("#{sid}-balc .dr:nth-child({k + 1})",{{strokeDasharray:1,strokeDashoffset:1}},{{strokeDashoffset:0,duration:.18,ease:"power1.inOut"}},{tt:.2f});\n')
    js += (f'tl.to("#{sid}-pen",{{opacity:0,x:520,y:-40,rotation:30,duration:.25,ease:"power2.in"}},{t0 + len(seg) * .17:.2f});\n'
           f'tl.fromTo("#{sid}-van",{{x:-700}},{{x:900,duration:1.3,ease:"none"}},{T(L,2,-.3)});\n'
           f'tl.to("#{sid}-x1",{{strokeDashoffset:0,duration:.15,ease:"power2.out"}},{T(L,3,.05)});\n'
           f'tl.to("#{sid}-x2",{{strokeDashoffset:0,duration:.15,ease:"power2.out"}},{T(L,3,.2)});\n')
    return h, js


def g_timer(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-ph" class="tph"><div class="t-ic">☏</div><small id="{sid}-st">In attesa di un operatore…</small><b id="{sid}-tm">00:00</b>
      <div class="t-eq"><i></i><i></i><i></i><i></i><i></i></div></div>
    <div id="{sid}-drop" class="tdrop">LINEA CADUTA</div>
    <div id="{sid}-new" class="tnew">Nuovo appuntamento<b>+10 giorni</b></div>
  </div>'''

    def count(a, b, to):
        return (f'(function(){{const el=document.querySelector("#{sid}-tm");const o={{v:0}};'
                f'tl.to(o,{{v:{to},duration:{max(b - a, .3):.2f},ease:"power1.in",onUpdate:()=>{{const m=Math.floor(o.v);el.textContent=(m<10?"0":"")+m+":"+((o.v%1)*60<10?"0":"")+Math.floor((o.v%1)*60);}}}},{a});}})();\n')
    js = (_pop(f"#{sid}-ph", 0.1) +
          f'tl.fromTo("#{sid}-ph .t-eq i",{{scaleY:.3}},{{scaleY:1,duration:.25,stagger:.06,yoyo:true,repeat:{int((T(L,6) + 1) / .25)},ease:"sine.inOut"}},0.3);\n' +
          count(T(L, 1), T(L, 2, -.05), 18) +
          f'tl.fromTo("#{sid}-drop",{{scale:2,opacity:0}},{{scale:1,opacity:1,duration:.22,ease:"power4.in"}},{T(L,2,.35)});\n'
          f'tl.to("#{sid}-ph",{{keyframes:{{x:[0,-14,12,-8,0]}},duration:.3}},{T(L,2,.4)});\n'
          f'tl.to("#{sid}-drop",{{opacity:0,duration:.2}},{T(L,3,-.1)});\n'
          f'tl.set("#{sid}-tm",{{textContent:"00:00"}},{T(L,3)});\n' +
          count(T(L, 4), T(L, 5, -.05), 12) +
          f'tl.to("#{sid}-ph",{{opacity:.25,scale:.9,duration:.3}},{T(L,5,-.1)});\n'
          f'tl.fromTo("#{sid}-new",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"back.out(1.6)"}},{T(L,5)});\n'
          f'tl.fromTo("#{sid}-new b",{{scale:.5}},{{scale:1,duration:.35,ease:"back.out(3)"}},{T(L,6)});\n')
    return h, js


def g_modem(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-m" class="modem"><div class="mbody"><i id="{sid}-led" class="led"></i><span>FIBRA</span></div><div class="mant a"></div><div class="mant b"></div></div>
    <div id="{sid}-tag" class="mtag">il giorno dopo</div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-m",{{y:-300,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"bounce.out"}},{T(L,0,.3)});\n'
          f'tl.fromTo("#{sid}-led",{{backgroundColor:"#333"}},{{backgroundColor:"{GREEN}",boxShadow:"0 0 30px {GREEN}",duration:.2}},{T(L,0,.9)});\n'
          f'tl.fromTo("#{sid}-tag",{{x:-400,opacity:0}},{{x:0,opacity:1,duration:.4,ease:"power3.out"}},{T(L,2)});\n'
          f'tl.to("#{sid}-led",{{backgroundColor:"{RED}",boxShadow:"0 0 30px {RED}",duration:.1}},{T(L,3)});\n'
          f'tl.to("#{sid}-led",{{opacity:.2,duration:.15,yoyo:true,repeat:7}},{T(L,3,.15)});\n')
    return h, js


def g_invoice(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-env" class="ienv"><div class="iflap"></div></div>
    <div id="{sid}-inv" class="inv"><b>FATTURA</b><div class="ir"><span>Servizio fibra</span><i></i></div>
      <div id="{sid}-act" class="ir hot"><span>Attivazione</span><em>40,00 €</em></div><div class="ir"><span>Note</span><i style="width:40%"></i></div></div>
    <div id="{sid}-q" class="iq">?!</div>
  </div>'''
    js = (_pop(f"#{sid}-env", 0.1) +
          f'tl.to("#{sid}-env .iflap",{{rotationX:180,duration:.3}},{T(L,0,.5)});\n'
          f'tl.fromTo("#{sid}-inv",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"power3.out"}},{T(L,0,.7)});\n'
          f'tl.to("#{sid}-env",{{opacity:0,y:200,duration:.3}},{T(L,0,.8)});\n'
          f'tl.fromTo("#{sid}-act",{{backgroundColor:"rgba(227,38,47,0)",scale:1}},{{backgroundColor:"rgba(227,38,47,.15)",scale:1.12,duration:.3,ease:"back.out(2)"}},{T(L,1)});\n'
          f'tl.fromTo("#{sid}-q",{{scale:0,rotation:-20}},{{scale:1,rotation:8,duration:.35,ease:"back.out(3)"}},{T(L,3,.2)});\n')
    return h, js


def g_again(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-dc" class="daycard"><div class="dc-top">ATTESA</div><div class="dc-n"><span id="{sid}-num">+0</span></div>
      <div class="dc-l">giorni</div></div>
    <div id="{sid}-ok" class="aok">✓ Linea attiva</div>
  </div>'''
    js = (_pop(f"#{sid}-dc", 0.05) +
          f'(function(){{const el=document.querySelector("#{sid}-num");const o={{v:0}};'
          f'tl.to(o,{{v:15,duration:{max(T(L,1) - .4, .5):.2f},ease:"power1.out",onUpdate:()=>{{el.textContent="+"+Math.round(o.v);}}}},0.25);}})();\n'
          f'tl.fromTo("#{sid}-dc",{{rotationY:0}},{{rotationY:0,keyframes:{{y:[0,-6,0]}},duration:.12,repeat:8}},0.25);\n'
          f'tl.fromTo("#{sid}-ok",{{scale:0}},{{scale:1,duration:.4,ease:"back.out(2.5)"}},{T(L,2)});\n')
    return h, js


def g_contract(sid, L, dark):
    rows = "".join('<i></i>' for _ in range(7))
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-doc" class="cdoc"><b>CONDIZIONI</b>{rows}<div id="{sid}-small" class="csmall">vincolo contrattuale: 48 mesi</div>{rows}</div>
    <div id="{sid}-lens" class="clens"></div>
    <div id="{sid}-big" class="cbig">VINCOLO<b>4 ANNI</b></div>
    <div id="{sid}-sum" class="csum">1 mese<small>per avere la linea</small></div>
  </div>'''
    js = (_pop(f"#{sid}-doc", 0.05) +
          f'tl.fromTo("#{sid}-lens",{{x:-200,y:-120,opacity:0}},{{x:0,y:0,opacity:1,duration:.7,ease:"power2.out"}},{T(L,0,.3)});\n'
          f'tl.fromTo("#{sid}-small",{{color:"#999"}},{{color:"{RED}",duration:.2}},{T(L,1,.2)});\n'
          f'tl.fromTo("#{sid}-big",{{scale:3,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"power4.in"}},{T(L,2)});\n'
          f'tl.to(["#{sid}-doc","#{sid}-lens"],{{opacity:.15,duration:.3}},{T(L,2)});\n'
          f'tl.to("#{sid}-big",{{opacity:0,y:-60,duration:.3}},{T(L,3,-.2)});\n'
          f'tl.fromTo("#{sid}-sum",{{y:50,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"power3.out"}},{T(L,3)});\n'
          f'tl.to("#{sid}-sum",{{opacity:.3,duration:.6}},{T(L,5)});\n')
    return h, js


def g_where(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-shop" class="wshop"><img src="assets/negozio.jpg" alt="Il negozio"></div>
    <div class="wchips">
      <div id="{sid}-c1" class="wchip">✓ Prima sai quanto paghi e per quanto ti leghi</div>
      <div id="{sid}-c2" class="wchip">✓ 6 operatori a confronto, un solo negozio</div>
      <div id="{sid}-c3" class="wchip own"><img src="assets/proprietario.jpg" alt="Il titolare"> Il titolare ti segue fino alla fine</div>
    </div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-shop",{{scale:1.2,opacity:0}},{{scale:1,opacity:1,duration:.8,ease:"power3.out"}},0.05);\n'
          + _pop(f"#{sid}-c1", T(L, 2, .2)) + _pop(f"#{sid}-c2", T(L, 5, .2)) + _pop(f"#{sid}-c3", T(L, 9, .1)))
    return h, js


def g_final(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-logo" class="logocard flogo"><img src="assets/logo.png" alt="Risparmia Facile"></div>
    <div id="{sid}-pin" class="fpin">📍 Via Garibaldi 86 · di fronte a Franza</div>
    <div id="{sid}-send" class="fsend">➤</div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-logo",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"back.out(1.8)"}},0.1);\n'
          + _pop(f"#{sid}-pin", T(L, 1)) +
          f'tl.fromTo("#{sid}-send",{{x:-500,opacity:0,rotation:-20}},{{x:0,opacity:1,rotation:0,duration:.45,ease:"power3.out"}},{T(L,3)});\n'
          f'tl.to("#{sid}-send",{{x:600,opacity:0,duration:.4,ease:"power2.in"}},{T(L,4,.4)});\n')
    return h, js


GFX_CASA = {"keys": g_keys, "dream": g_dream, "promise": g_promise, "sign": g_sign, "ring": g_ring, "wait": g_wait,
            "timer": g_timer, "modem": g_modem, "invoice": g_invoice, "again": g_again, "contract": g_contract,
            "where": g_where, "final": g_final}

CSS_CASA = f'''
    .khand {{ position:absolute; left:{W//2-200}px; top:560px; opacity:0; }}
    .kkeys {{ position:absolute; left:{W//2-60}px; top:420px; }}
    .kwall {{ position:absolute; left:{W//2-320}px; top:350px; width:640px; height:420px; border-radius:24px; background:#C9C3B6; overflow:hidden; opacity:0; }}
    .kwall i {{ position:absolute; left:0; top:0; height:100%; width:0; background:#FFFFFF; }}
    .kroll {{ position:absolute; left:0; top:40px; width:90px; height:340px; }}
    .kroll b {{ display:block; width:90px; height:120px; border-radius:20px; background:#fff; border:6px solid #F07A1A; }}
    .kroll s {{ display:block; margin:0 auto; width:12px; height:200px; background:#555; }}
    .ksofa {{ position:absolute; left:{W//2-260}px; top:610px; width:520px; height:200px; opacity:0; }}
    .ksofa b {{ position:absolute; left:40px; top:0; width:440px; height:110px; border-radius:30px 30px 10px 10px; background:#3E6FD8; }}
    .ksofa s {{ position:absolute; left:20px; top:90px; width:480px; height:80px; border-radius:20px; background:#2F5BBF; }}
    .ksofa i {{ position:absolute; top:50px; width:70px; height:120px; border-radius:24px; background:#284FA6; }} .ksofa .a1 {{ left:0; }} .ksofa .a2 {{ right:0; }}
    .dshop {{ position:absolute; left:{W//2-260}px; top:380px; width:520px; padding:30px; border-radius:26px; background:#fff; color:#111; text-align:center; box-shadow:0 20px 60px rgba(0,0,0,.4); }}
    .dshop b {{ display:block; font:900 64px Inter; color:{RED}; letter-spacing:.06em; }} .dshop span {{ display:block; font:italic 600 36px 'Playfair Display Italic',serif; }}
    .dcloud {{ position:absolute; left:{W//2-330}px; top:340px; width:660px; height:520px; border-radius:260px; background:rgba(255,255,255,.12); border:4px dashed rgba(255,255,255,.5); }}
    .tv {{ position:absolute; left:170px; top:50px; width:320px; height:200px; border-radius:14px; border:10px solid #222; background:#111; }}
    .scr {{ width:100%; height:100%; display:flex; flex-direction:column; align-items:center; justify-content:center; color:#fff; }}
    .scr b {{ font:900 48px Inter; color:#fff; letter-spacing:.04em; }} .scr span {{ font:700 24px Inter; opacity:0; }}
    .dsofa {{ position:absolute; left:150px; top:380px; width:360px; height:90px; border-radius:24px; background:#3E6FD8; }}
    .dppl {{ position:absolute; left:200px; top:268px; }}
    .dheart {{ position:absolute; left:310px; top:270px; font:900 60px Inter; color:#FF5C8A; }}
    .pstamp {{ position:absolute; left:{W//2-330}px; width:660px; padding:18px; text-align:center; border:9px solid {RED}; border-radius:20px; color:{RED}; font:900 66px Inter; letter-spacing:.02em; background:rgba(255,255,255,.9); opacity:0; }}
    .pstamp small {{ display:block; font:700 34px Inter; color:#333; }}
    .picon {{ position:absolute; top:430px; width:240px; height:240px; border-radius:30px; background:#fff; box-shadow:0 20px 50px rgba(0,0,0,.18); text-align:center; font-size:110px; line-height:170px; opacity:0; }}
    .picon small {{ display:block; font:800 30px Inter; line-height:1; color:#333; }}
    .sdoc {{ position:absolute; left:{W//2-260}px; top:340px; width:520px; height:560px; border-radius:16px; background:#fff; padding:40px; color:#111; }}
    .sdoc b {{ display:block; font:900 40px Inter; margin-bottom:30px; }} .sdoc i {{ display:block; height:16px; margin:16px 0; background:#DDD; border-radius:8px; }}
    .sline {{ position:absolute; left:40px; right:40px; bottom:70px; border-top:4px solid #111; font:700 26px Inter; padding-top:6px; }}
    .ssig {{ position:absolute; left:60px; bottom:80px; }}
    .stag {{ position:absolute; left:{W//2+40}px; top:360px; padding:16px 24px; background:{RED}; color:#fff; font:900 40px Inter; border-radius:14px; box-shadow:0 10px 30px rgba(0,0,0,.4); }}
    .rph {{ position:absolute; left:{W//2-190}px; top:340px; width:380px; height:520px; border-radius:56px; border:14px solid #2A2D31; background:#111316; color:#fff; text-align:center; padding-top:90px; }}
    .rph .rcall {{ font-size:120px; }} .rph b {{ display:block; font:900 54px Inter; margin-top:20px; }} .rph span {{ display:block; font:700 30px Inter; color:#7FD8A9; }}
    .rcal {{ position:absolute; left:{W//2+10}px; top:400px; width:380px; height:380px; border-radius:30px; background:#fff; color:#111; text-align:center; overflow:hidden; opacity:0; }}
    .rc-top {{ height:80px; background:{ORANGE}; color:#fff; font:900 34px Inter; letter-spacing:.1em; line-height:80px; }}
    .rcal b {{ display:block; font:900 76px Inter; margin-top:40px; }} .rcal span {{ font:italic 600 44px 'Playfair Display Italic',serif; }}
    .rok {{ position:absolute; right:24px; bottom:20px; width:80px; height:80px; border-radius:50%; background:{GREEN}; color:#fff; font:900 50px/80px Inter; }}
    .van {{ position:absolute; left:{W//2-80}px; top:820px; font-size:140px; transform:scaleX(-1); }}
    .xmark2 {{ position:absolute; left:{W//2-150}px; top:560px; }}
    .tph {{ position:absolute; left:{W//2-230}px; top:340px; width:460px; height:540px; border-radius:56px; border:14px solid #2A2D31; background:#111316; color:#fff; text-align:center; padding-top:60px; }}
    .t-ic {{ font:900 90px Inter; }} .tph small {{ display:block; font:700 30px Inter; color:#9AA; margin-top:10px; }}
    .tph b {{ display:block; font:900 130px Inter; letter-spacing:-.03em; margin-top:10px; }}
    .t-eq {{ display:flex; justify-content:center; gap:14px; margin-top:20px; height:70px; align-items:flex-end; }} .t-eq i {{ width:16px; height:70px; border-radius:8px; background:{ORANGE}; transform-origin:50% 100%; }}
    .tdrop {{ position:absolute; left:{W//2-300}px; top:560px; width:600px; text-align:center; padding:14px; background:{RED}; color:#fff; font:900 64px Inter; border-radius:16px; opacity:0; }}
    .tnew {{ position:absolute; left:{W//2-300}px; top:520px; width:600px; text-align:center; padding:26px; background:#fff; color:#111; font:800 40px Inter; border-radius:24px; opacity:0; }}
    .tnew b {{ display:block; font:900 90px Inter; color:{RED}; }}
    .modem {{ position:absolute; left:{W//2-220}px; top:520px; width:440px; height:200px; }}
    .mbody {{ position:absolute; left:0; bottom:0; width:440px; height:150px; border-radius:24px; background:#F2F2F2; display:flex; align-items:center; gap:30px; padding:0 40px; }}
    .mbody span {{ font:900 44px Inter; color:#555; letter-spacing:.1em; }} .led {{ width:44px; height:44px; border-radius:50%; background:#333; }}
    .mant {{ position:absolute; bottom:140px; width:14px; height:110px; border-radius:7px; background:#DDD; }} .mant.a {{ left:70px; transform:rotate(-12deg); }} .mant.b {{ right:70px; transform:rotate(12deg); }}
    .mtag {{ position:absolute; left:{W//2-200}px; top:380px; width:400px; text-align:center; padding:14px; border-radius:40px; background:{ORANGE}; color:#fff; font:900 44px Inter; opacity:0; }}
    .ienv {{ position:absolute; left:{W//2-260}px; top:620px; width:520px; height:300px; background:#E9DDC4; border-radius:14px; perspective:600px; }}
    .iflap {{ position:absolute; left:0; top:0; width:0; height:0; border-left:260px solid transparent; border-right:260px solid transparent; border-top:170px solid #D8C8A6; transform-origin:50% 0; }}
    .inv {{ position:absolute; left:{W//2-300}px; top:350px; width:600px; padding:40px; border-radius:16px; background:#fff; color:#111; box-shadow:0 30px 80px rgba(0,0,0,.25); opacity:0; }}
    .inv b {{ display:block; font:900 52px Inter; margin-bottom:20px; }}
    .ir {{ display:flex; justify-content:space-between; align-items:center; padding:16px 14px; font:700 38px Inter; border-radius:12px; }}
    .ir i {{ display:block; width:30%; height:18px; background:#DDD; border-radius:9px; }} .ir em {{ font:900 46px Inter; color:{RED}; font-style:normal; }}
    .iq {{ position:absolute; left:{W//2+200}px; top:300px; font:900 120px Inter; color:{RED}; }}
    .aok {{ position:absolute; left:{W//2-260}px; top:800px; width:520px; text-align:center; padding:20px; border-radius:40px; background:{GREEN}; color:#fff; font:900 52px Inter; }}
    .cdoc {{ position:absolute; left:{W//2-300}px; top:340px; width:600px; padding:40px; border-radius:16px; background:#fff; color:#111; }}
    .cdoc b {{ display:block; font:900 40px Inter; margin-bottom:20px; }} .cdoc i {{ display:block; height:12px; margin:12px 0; background:#DDD; border-radius:6px; }}
    .csmall {{ font:600 22px Inter; color:#999; margin:12px 0; }}
    .clens {{ position:absolute; left:{W//2-260}px; top:500px; width:230px; height:230px; border-radius:50%; border:16px solid #333; background:rgba(255,255,255,.15); box-shadow:0 10px 40px rgba(0,0,0,.4); }}
    .cbig {{ position:absolute; left:{W//2-320}px; top:420px; width:640px; text-align:center; font:900 70px Inter; color:#fff; opacity:0; }}
    .cbig b {{ display:block; font:900 190px Inter; color:{RED}; letter-spacing:-.04em; line-height:1; }}
    .csum {{ position:absolute; left:{W//2-320}px; top:440px; width:640px; text-align:center; font:900 160px Inter; color:{GOLD}; opacity:0; line-height:1; }}
    .csum small {{ display:block; font:italic 600 52px 'Playfair Display Italic',serif; color:#fff; margin-top:16px; }}
    .wshop {{ position:absolute; left:{W//2-330}px; top:330px; width:660px; height:330px; border-radius:26px; overflow:hidden; border:6px solid #fff; }}
    .wshop img {{ width:100%; height:100%; object-fit:cover; object-position:50% 30%; }}
    .wchips {{ position:absolute; left:{W//2-380}px; top:690px; width:760px; display:flex; flex-direction:column; gap:14px; }}
    .wchip {{ padding:16px 24px; border-radius:20px; background:rgba(255,255,255,.95); color:#111; font:800 32px Inter; opacity:0; display:flex; align-items:center; gap:16px; }}
    .wchip.own img {{ width:64px; height:64px; border-radius:50%; object-fit:cover; }}
    .flogo {{ top:380px; }}
    .fpin {{ position:absolute; left:{W//2-380}px; top:640px; width:760px; text-align:center; padding:18px; border-radius:40px; background:#fff; color:#111; font:800 38px Inter; opacity:0; }}
    .fsend {{ position:absolute; left:{W//2-70}px; top:760px; width:140px; height:140px; border-radius:50%; background:{GOLD}; color:#111; font:900 80px/140px Inter; text-align:center; opacity:0; }}
'''
