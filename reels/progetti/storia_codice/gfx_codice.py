"""Grafiche della storia 'Il codice' (luce e gas). Eseguito da build.py dopo gfx_casa.py."""


def g_table(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-tab" class="ttab"><div class="tcloth"></div>
      <div id="{sid}-plate" class="tplate"><div class="tlas"></div></div>
      <div id="{sid}-st" class="tsteam"><i></i><i></i><i></i></div>
      <div class="tfork"></div><div class="tknife"></div></div>
    <div id="{sid}-tv" class="ttv"><div class="ttvs"><b>QUIZ</b><span id="{sid}-q">?</span></div></div>
  </div>'''
    js = (f'tl.set("#{sid}-tab",{{opacity:1}},0);\n'
          f'tl.fromTo("#{sid}-st i",{{y:0,opacity:.8}},{{y:-40,opacity:0,duration:1.2,stagger:.3,repeat:3,ease:"sine.out"}},0);\n'
          f'tl.fromTo("#{sid}-tv",{{x:300,opacity:0}},{{x:0,opacity:1,duration:.45,ease:"back.out(1.5)"}},{T(L,3,-.2)});\n'
          f'tl.fromTo("#{sid}-q",{{scale:.6}},{{scale:1.2,duration:.3,yoyo:true,repeat:3}},{T(L,3,.2)});\n')
    return h, js


def g_phone(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-ph" class="lph"><div class="lbase"></div><div id="{sid}-hs" class="lhs"><span>☎</span></div></div>
    <div id="{sid}-rw" class="lrings"><i></i><i></i></div>
  </div>'''
    js = (_pop(f"#{sid}-ph", 0.05) +
          f'tl.fromTo("#{sid}-hs",{{rotation:0}},{{keyframes:{{rotation:[0,-8,8,-8,8,-6,6,0]}},duration:.5,repeat:1}},{T(L,0,.1)});\n'
          f'tl.fromTo("#{sid}-rw i",{{scale:.6,opacity:.8}},{{scale:1.6,opacity:0,duration:.6,stagger:.2,repeat:1}},{T(L,0,.1)});\n'
          f'tl.to("#{sid}-hs",{{y:-120,rotation:-20,duration:.4,ease:"power2.out"}},{T(L,1)});\n')
    return h, js


def g_caller(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-b" class="cbub"><div class="cic">☎</div><div class="cwave"><i></i><i></i><i></i><i></i><i></i><i></i></div><small>Numero sconosciuto</small></div>
    <div id="{sid}-st" class="cstamp">FALLITO?</div>
    <div id="{sid}-bulb" class="cbulb">💡</div>
    <div id="{sid}-dark" class="cdark"></div>
  </div>'''
    js = (_pop(f"#{sid}-b", 0.05) +
          f'tl.fromTo("#{sid}-b .cwave i",{{scaleY:.3}},{{scaleY:1,duration:.2,stagger:.05,yoyo:true,repeat:{int((T(L,5)+1)/.2)},ease:"sine.inOut"}},0.2);\n'
          f'tl.fromTo("#{sid}-st",{{scale:2.6,opacity:0,rotation:-25}},{{scale:1,opacity:1,rotation:-10,duration:.26,ease:"power4.in"}},{T(L,1,.25)});\n'
          f'tl.to("#{sid}-st",{{opacity:0,duration:.25}},{T(L,2,-.2)});\n'
          f'tl.fromTo("#{sid}-bulb",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.3}},{T(L,2)});\n'
          f'tl.to("#{sid}-bulb",{{filter:"grayscale(1) brightness(.35)",duration:.1}},{T(L,3,.6)});\n'
          f'tl.fromTo("#{sid}-dark",{{opacity:0}},{{opacity:.45,duration:.4}},{T(L,4)});\n'
          f'tl.to("#{sid}-b",{{keyframes:{{x:[0,-10,9,-6,0]}},duration:.3}},{T(L,4,.1)});\n')
    return h, js


def g_otp(sid, L, dark):
    digits = "".join(f'<i id="{sid}-d{k}">{d}</i>' for k, d in enumerate("482913"))
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-cell" class="ocell"><div class="osms"><small>Messaggio · adesso</small><span>Il tuo codice è:</span><div class="odig">{digits}</div></div></div>
    <div id="{sid}-ok" class="ook">✓ Fatto!</div>
  </div>'''
    js = (_pop(f"#{sid}-cell", 0.05) +
          f'tl.fromTo("#{sid}-cell .osms",{{y:-80,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"back.out(1.6)"}},{T(L,0,.4)});\n')
    for k in range(6):
        js += f'tl.fromTo("#{sid}-d{k}",{{color:"#555",scale:1}},{{color:"{GOLD}",scale:1.25,duration:.15}},{T(L,3,.15 + k * .17):.2f});\n'
    js += (f'tl.to("#{sid}-cell",{{opacity:.3,scale:.9,duration:.3}},{T(L,5,-.2)});\n'
           f'tl.fromTo("#{sid}-ok",{{scale:0}},{{scale:1,duration:.4,ease:"back.out(2.5)"}},{T(L,6)});\n')
    return h, js


def g_bill2(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-mob" class="bmob"><div id="{sid}-env" class="benv"><b>BOLLETTA GAS</b></div><div id="{sid}-k" class="bkeys">🔑</div></div>
    <div id="{sid}-card" class="bcard"><small>Bolletta del gas</small><s id="{sid}-old">38 €</s><b id="{sid}-new">38 €</b></div>
  </div>'''
    js = (_pop(f"#{sid}-mob", 0.05) +
          f'tl.to("#{sid}-k",{{x:160,y:-30,rotation:30,duration:.4,ease:"power2.out"}},{T(L,2,.1)});\n'
          f'tl.to("#{sid}-mob",{{opacity:0,y:-60,duration:.3}},{T(L,3,-.3)});\n'
          f'tl.fromTo("#{sid}-card",{{y:80,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"power3.out"}},{T(L,3,-.15)});\n'
          f'tl.set("#{sid}-old",{{opacity:0}},0);\n'
          f'tl.to("#{sid}-old",{{opacity:1,duration:.2}},{T(L,5)});\n'
          f'(function(){{const el=document.querySelector("#{sid}-new");const o={{v:38}};el.textContent="38 €";'
          f'tl.to(o,{{v:474,duration:{max(T(L,6) - T(L,5), .5):.2f},ease:"power2.in",onUpdate:()=>{{el.textContent=Math.round(o.v)+" €";}}}},{T(L,5)});}})();\n'
          f'tl.to("#{sid}-new",{{color:"{RED}",scale:1.25,duration:.2,ease:"power4.in"}},{T(L,6)});\n'
          f'tl.to("#{sid}-card",{{keyframes:{{x:[0,-12,10,-6,0]}},duration:.3}},{T(L,6,.2)});\n')
    return h, js


def g_newc(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-lab" class="nlab">Il vecchio fornitore: <b>NON era fallito</b></div>
    <div id="{sid}-doc" class="sdoc ndoc"><b>CONTRATTO NUOVO</b><i></i><i></i><i></i><i style="width:60%"></i>
      <div class="sline">Confermato con codice</div><div id="{sid}-sig" class="nsig">482913</div></div>
    <div id="{sid}-fly" class="nfly">482913</div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-lab",{{y:-40,opacity:0}},{{y:0,opacity:1,duration:.35,ease:"back.out(1.6)"}},{T(L,1)});\n'
          f'tl.fromTo("#{sid}-doc",{{y:80,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"power3.out"}},{T(L,2,-.2)});\n'
          f'tl.fromTo("#{sid}-fly",{{x:-420,y:-200,opacity:0,scale:1.4}},{{x:0,y:0,opacity:1,scale:1,duration:.6,ease:"power2.inOut"}},{T(L,2,.1)});\n'
          f'tl.to("#{sid}-fly",{{opacity:0,duration:.1}},{T(L,3,.2)});\n'
          f'tl.fromTo("#{sid}-sig",{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:.25,ease:"power4.in"}},{T(L,3,.2)});\n'
          f'tl.to("#{sid}-doc",{{keyframes:{{x:[0,-10,8,-5,0]}},duration:.3}},{T(L,4)});\n')
    return h, js


def g_hold(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-ph" class="tph hph2"><div class="t-ic">☏</div><small>Numero verde · in attesa</small><b id="{sid}-tm">00:00</b></div>
    <div id="{sid}-msg" class="hmsg">«Risulta confermato con il codice. <b>È tutto regolare.</b>»</div>
    <div class="htags"><div id="{sid}-t1" class="htag">PENALI</div><div id="{sid}-t2" class="htag">BOLLETTA DA PAGARE</div></div>
  </div>'''
    js = (_pop(f"#{sid}-ph", 0.05) +
          f'(function(){{const el=document.querySelector("#{sid}-tm");const o={{v:0}};'
          f'tl.to(o,{{v:20,duration:{max(T(L,2) - T(L,1), .5):.2f},ease:"power1.in",onUpdate:()=>{{const m=Math.floor(o.v);el.textContent=(m<10?"0":"")+m+":"+((o.v%1)*60<10?"0":"")+Math.floor((o.v%1)*60);}}}},{T(L,1)});}})();\n'
          f'tl.to("#{sid}-ph",{{opacity:0,scale:.85,duration:.3}},{T(L,3,-.3)});\n'
          f'tl.fromTo("#{sid}-msg",{{y:40,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"back.out(1.6)"}},{T(L,3,-.1)});\n'
          f'tl.to("#{sid}-msg",{{opacity:0,y:-40,duration:.3}},{T(L,5,-.3)});\n'
          + _pop(f"#{sid}-t1", T(L, 5, .3)) + _pop(f"#{sid}-t2", T(L, 6, .3)))
    return h, js


def g_sad(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <svg id="{sid}-w" class="swoman" viewBox="0 0 300 360" width="300" height="360"><g fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">
      <path d="M150 40 m-38 0 a38 38 0 1 0 76 0 a38 38 0 1 0 -76 0" fill="rgba(255,255,255,.08)"/>
      <path d="M112 36 C112 -6 188 -6 188 36" stroke="#BBB"/><path id="{sid}-eyes" d="M132 52 q8 6 14 0 M156 52 q8 6 14 0"/>
      <path d="M150 80 L150 210 M150 110 C110 150 120 190 160 200 M150 110 C190 150 180 190 140 200 M150 210 L100 300 L60 300 M150 210 L200 300 L240 300"/>
      <path d="M135 188 h34 v18 h-34z M169 192 q12 4 0 10" fill="#FFC23B" stroke="#FFC23B" stroke-width="3"/></g></svg>
  </div>'''
    js = (f'tl.fromTo("#{sid}-w",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.8,ease:"power2.out"}},0.05);\n'
          f'tl.to("#{sid}-w",{{y:8,duration:2.5,ease:"sine.inOut",yoyo:true,repeat:2}},0.9);\n')
    return h, js


def g_where2(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-shop" class="wshop"><img src="assets/negozio.jpg" alt="Il negozio"></div>
    <div class="wchips">
      <div id="{sid}-c1" class="wchip">✓ Nessuno ti chiama per metterti paura</div>
      <div id="{sid}-c2" class="wchip">✓ Contratti letti riga per riga, in faccia</div>
      <div id="{sid}-c3" class="wchip own"><img src="assets/proprietario.jpg" alt="Il titolare"> Il titolare chiama al posto tuo</div>
    </div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-shop",{{scale:1.2,opacity:0}},{{scale:1,opacity:1,duration:.8,ease:"power3.out"}},0.05);\n'
          + _pop(f"#{sid}-c1", T(L, 1, .2)) + _pop(f"#{sid}-c2", T(L, 4)) + _pop(f"#{sid}-c3", T(L, 8)))
    return h, js


def g_final2(sid, L, dark):
    h = f'''
  <div class="gfx-free">
    <div id="{sid}-logo" class="logocard flogo"><img src="assets/logo.png" alt="Risparmia Facile"></div>
    <div id="{sid}-pin" class="fpin">📍 Via Garibaldi 86 · di fronte a Franza</div>
    <div id="{sid}-send" class="fsend">➤</div>
    <div id="{sid}-ph" class="fph">☎</div>
  </div>'''
    js = (f'tl.fromTo("#{sid}-logo",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"back.out(1.8)"}},0.1);\n'
          + _pop(f"#{sid}-pin", T(L, 1)) +
          f'tl.fromTo("#{sid}-send",{{x:-500,opacity:0,rotation:-20}},{{x:0,opacity:1,rotation:0,duration:.45,ease:"power3.out"}},{T(L,3)});\n'
          f'tl.to("#{sid}-send",{{x:600,opacity:0,duration:.4,ease:"power2.in"}},{T(L,4,-.2)});\n'
          f'tl.fromTo("#{sid}-ph",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.3}},{T(L,4)});\n'
          f'tl.to("#{sid}-ph",{{keyframes:{{rotation:[0,-10,10,-10,10,0]}},duration:.5}},{T(L,4,.4)});\n')
    return h, js


GFX_CASA.update({"table": g_table, "phone": g_phone, "caller": g_caller, "otp": g_otp, "bill2": g_bill2, "newc": g_newc,
                 "hold": g_hold, "sad": g_sad, "where2": g_where2, "final2": g_final2})

CSS_CASA += f'''
    .fsend {{ top:720px !important; }}
    .ttab {{ position:absolute; left:{W//2-300}px; top:340px; width:600px; height:440px; opacity:0; }}
    .tcloth {{ position:absolute; inset:0; border-radius:30px; background:repeating-linear-gradient(0deg,rgba(227,38,47,.85) 0 40px,#fff 40px 80px),#fff;
              background-blend-mode:multiply; -webkit-mask:none; box-shadow:0 20px 60px rgba(0,0,0,.2); }}
    .tcloth::after {{ content:""; position:absolute; inset:0; border-radius:30px; background:repeating-linear-gradient(90deg,rgba(227,38,47,.45) 0 40px,transparent 40px 80px); }}
    .tplate {{ position:absolute; left:170px; top:90px; width:260px; height:260px; border-radius:50%; background:#fff; border:10px solid #EEE; box-shadow:0 8px 20px rgba(0,0,0,.25); }}
    .tlas {{ position:absolute; left:55px; top:65px; width:130px; height:110px; border-radius:12px; background:linear-gradient(#E9A23B 0 20%,#C0392B 20% 40%,#F3E2B3 40% 60%,#C0392B 60% 80%,#E9A23B 80%); }}
    .tsteam {{ position:absolute; left:250px; top:40px; width:100px; height:60px; }} .tsteam i {{ position:absolute; bottom:0; width:10px; height:40px; border-radius:5px; background:rgba(150,150,150,.6); }}
    .tsteam i:nth-child(1) {{ left:10px; }} .tsteam i:nth-child(2) {{ left:45px; }} .tsteam i:nth-child(3) {{ left:80px; }}
    .tfork {{ position:absolute; left:110px; top:120px; width:14px; height:200px; border-radius:7px; background:#AAB; }}
    .tknife {{ position:absolute; right:110px; top:120px; width:16px; height:200px; border-radius:7px; background:#AAB; }}
    .ttv {{ position:absolute; left:{W//2+120}px; top:330px; width:240px; height:170px; border-radius:16px; border:10px solid #222; background:#1B2A6B; opacity:0; }}
    .ttvs {{ width:100%; height:100%; display:flex; align-items:center; justify-content:center; gap:16px; color:#fff; }} .ttvs b {{ font:900 40px Inter; color:{GOLD}; }} .ttvs span {{ font:900 60px Inter; }}
    .lph {{ position:absolute; left:{W//2-200}px; top:420px; width:400px; height:300px; }}
    .lbase {{ position:absolute; left:0; bottom:0; width:400px; height:120px; border-radius:30px; background:#E9E4DA; box-shadow:0 10px 30px rgba(0,0,0,.35); }}
    .lhs {{ position:absolute; left:110px; bottom:70px; width:180px; height:220px; border-radius:40px; background:#F5F1E8; display:flex; align-items:center; justify-content:center; font-size:110px; color:#333; }}
    .lrings {{ position:absolute; left:{W//2-180}px; top:360px; width:360px; height:360px; }} .lrings i {{ position:absolute; inset:0; border-radius:50%; border:8px solid {GOLD}; opacity:0; }}
    .cbub {{ position:absolute; left:{W//2-300}px; top:360px; width:600px; height:300px; border-radius:40px; background:#1C1F2B; border:3px solid rgba(255,255,255,.15); color:#fff; text-align:center; padding-top:30px; }}
    .cic {{ font-size:80px; }} .cwave {{ display:flex; justify-content:center; gap:12px; height:70px; align-items:center; margin-top:10px; }} .cwave i {{ width:14px; height:70px; border-radius:7px; background:{RED}; }}
    .cbub small {{ display:block; font:700 30px Inter; opacity:.7; margin-top:16px; }}
    .cstamp {{ position:absolute; left:{W//2+40}px; top:330px; border:9px solid {RED}; color:{RED}; font:900 64px Inter; padding:4px 20px; border-radius:16px; background:rgba(0,0,0,.6); opacity:0; }}
    .cbulb {{ position:absolute; left:{W//2-70}px; top:690px; font-size:120px; opacity:0; }}
    .cdark {{ position:absolute; left:0; top:300px; width:{W}px; height:700px; background:#000; opacity:0; }}
    .ocell {{ position:absolute; left:{W//2-210}px; top:340px; width:420px; height:480px; border-radius:56px; border:14px solid #2A2D31; background:#0E1013; padding:60px 26px; }}
    .osms {{ border-radius:24px; background:#262A30; color:#fff; padding:22px 24px; opacity:0; }} .osms small {{ display:block; font:700 24px Inter; opacity:.6; }}
    .osms span {{ display:block; font:700 32px Inter; margin-top:8px; }}
    .odig {{ display:flex; gap:8px; margin-top:16px; }} .odig i {{ display:block; font:900 58px Inter; font-style:normal; color:#555; }}
    .ook {{ position:absolute; left:{W//2-200}px; top:620px; width:400px; text-align:center; padding:20px; border-radius:40px; background:{GREEN}; color:#fff; font:900 56px Inter; }}
    .bmob {{ position:absolute; left:{W//2-320}px; top:470px; width:640px; height:260px; border-radius:20px; background:#8A5A33; box-shadow:0 20px 50px rgba(0,0,0,.3); opacity:0; }}
    .benv {{ position:absolute; left:120px; top:-90px; width:400px; height:200px; border-radius:10px; background:#F1E7D2; display:flex; align-items:center; justify-content:center; font:900 34px Inter; color:#555; box-shadow:0 6px 20px rgba(0,0,0,.25); }}
    .bkeys {{ position:absolute; left:250px; top:-120px; font-size:110px; }}
    .bcard {{ position:absolute; left:{W//2-300}px; top:360px; width:600px; height:420px; border-radius:30px; background:#fff; color:#111; text-align:center; padding-top:40px; box-shadow:0 30px 80px rgba(0,0,0,.25); opacity:0; }}
    .bcard small {{ display:block; font:800 40px Inter; color:#666; }} .bcard s {{ display:block; font:800 60px Inter; color:#999; margin-top:10px; }}
    .bcard b {{ display:block; font:900 150px Inter; letter-spacing:-.04em; margin-top:10px; }}
    .nlab {{ position:absolute; left:{W//2-380}px; top:330px; width:760px; text-align:center; padding:16px; border-radius:20px; background:#fff; color:#111; font:800 38px Inter; opacity:0; }} .nlab b {{ color:{RED}; }}
    .ndoc {{ top:420px; height:420px; opacity:0; }}
    .nsig {{ position:absolute; left:60px; bottom:90px; font:900 64px Inter; color:#1A3FBF; letter-spacing:.1em; opacity:0; }}
    .nfly {{ position:absolute; left:{W//2-200}px; top:{420+420-150}px; font:900 64px Inter; color:{GOLD}; letter-spacing:.1em; opacity:0; }}
    .hph2 {{ height:420px; }}
    .hmsg {{ position:absolute; left:{W//2-380}px; top:420px; width:760px; padding:36px; border-radius:30px; background:#24332D; color:#fff; font:600 44px Inter; line-height:1.3; opacity:0; }}
    .hmsg b {{ color:{RED}; }}
    .htags {{ position:absolute; left:{W//2-380}px; top:440px; width:760px; display:flex; flex-direction:column; align-items:center; gap:26px; }}
    .htag {{ padding:16px 30px; border:8px solid {RED}; border-radius:16px; color:{RED}; font:900 58px Inter; background:rgba(0,0,0,.4); opacity:0; }}
    .swoman {{ position:absolute; left:{W//2-150}px; top:360px; opacity:0; }}
    .fph {{ position:absolute; left:{W//2+160}px; top:720px; width:140px; height:140px; border-radius:50%; background:#fff; color:#111; font:900 80px/140px Inter; text-align:center; opacity:0; }}
'''
