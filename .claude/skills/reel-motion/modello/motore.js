// MOTORE reel-motion: easing, motion blur, overlap, squash&stretch, un suono per ogni movimento.
// Prima di questo file la pagina definisce: CAPS (iniettato da prepara.py), TOTAL, KEY, SENZA_SUB.
document.getElementById("root").insertAdjacentHTML("beforeend",'<canvas id="pt" width="1080" height="1920"></canvas>'+(window.WM||"")+'<div id="caps"></div><div id="fr"></div><div id="fl"></div><div id="bar"></div>');
const tl=gsap.timeline({paused:true}),CUES=[],FAST=[],fast=(t,d)=>FAST.push([t,t+d]);
// aggiunge un suono a mano: suono(12.3,"ding",.5). Nomi in scripts/mix_sfx.py
const suono=(t,n,v=.5)=>CUES.push({t:Math.max(0,+t.toFixed(2)),n,v});
// w("parola",2) = secondo in cui la voce dice la 2a "parola": usala SEMPRE al posto dei secondi scritti a mano
const _n=s=>s.toLowerCase().replace(/[^\p{L}\p{N}€%]/gu,""),w=(p,n=1)=>{let k=0;for(const c of CAPS)for(const x of c)if(_n(x[0])===_n(p)&&++k===n)return x[1];throw Error("parola non trovata: "+p+" #"+n)};
let SC=[];const chiara=s=>{let id="";for(const [q,t] of SC)if(s>=t-.12)id=q;return document.getElementById(id).classList.contains("chiara")};
const F=(s,t,a,b)=>tl.fromTo(s,a,b,t);
const pop=(s,t,n="pop")=>{suono(t,n,.5);F(s,t,{scaleX:.2,scaleY:0,opacity:0},{scaleX:1.18,scaleY:.8,opacity:1,duration:.13,ease:"power3.out"});tl.to(s,{scaleX:.94,scaleY:1.08,duration:.1,ease:"sine.inOut"},t+.13);tl.to(s,{scaleX:1,scaleY:1,duration:.22,ease:"back.out(3)"},t+.23);fast(t,.13)};
const drop=(s,t,n="thud")=>{suono(t,"whoosh",.35);suono(t+.26,n,.85);F(s,t,{y:-1300,scaleX:.72,scaleY:1.35,transformOrigin:"50% 80%"},{y:0,duration:.26,ease:"power2.in"});tl.to(s,{scaleX:1.25,scaleY:.72,duration:.07},t+.26);tl.to(s,{scaleX:1,scaleY:1,duration:.5,ease:"elastic.out(1.1,.45)"},t+.33);fast(t,.33);shake(t+.26)};
const slam=(s,t,n="impact")=>{suono(t+.18,n,.65);F(s,t,{scale:2.6,opacity:0},{scale:1,opacity:1,duration:.2,ease:"power3.in"});tl.to(s,{scaleX:1.07,scaleY:.9,duration:.05},t+.2);tl.to(s,{scaleX:1,scaleY:1,duration:.3,ease:"elastic.out(1,.5)"},t+.25);fast(t,.25);shake(t+.2)};
const up=(s,t)=>{suono(t,"pop",.35);fast(t,.15);F(s,t,{y:90,opacity:0},{y:0,opacity:1,duration:.32,ease:"power3.out"})};
const side=(s,t,d)=>{suono(t,"whoosh",.4);F(s,t,{x:d,scaleX:1.25,scaleY:.9},{x:0,scaleX:1,scaleY:1,duration:.4,ease:"back.out(1.25)"});fast(t,.22)},L=(s,t)=>side(s,t,-1080),Rr=(s,t)=>side(s,t,1080);
const line=(s,t)=>(suono(t,"scribble",.45),F(s,t,{scaleX:0},{scaleX:1,duration:.22,ease:"power3.out"}));
const out=(s,t)=>tl.to(s,{opacity:0,scale:.8,duration:.18},t);
const red=t=>(suono(t,"error",.4),tl.fromTo("#fr",{opacity:.55},{opacity:0,duration:.4,immediateRender:false},t));
const shake=t=>{[[14,-10],[-12,8],[7,-5],[0,0]].forEach((v,k)=>tl.set("#root",{x:v[0],y:v[1]},t+k*.04))};
const pulse=(s,t,n=3,d=.25)=>tl.fromTo(s,{scale:1},{scale:1.08,duration:d,yoyo:true,repeat:n*2-1,ease:"sine.inOut",immediateRender:false},t);
const draw=(s,t,d)=>{suono(t,"counter",.4);const l=document.querySelector(s).getTotalLength();document.querySelector(s).style.strokeDasharray=l;F(s,t,{strokeDashoffset:l},{strokeDashoffset:0,duration:d,ease:"power2.inOut"})};
// scene([["A",0],["B",w("guarda")],...]): cambio a spinta, la vecchia esce mentre entra la nuova
function scene(l){SC=l;SC.forEach(([id,s],i)=>{const last=i+1==SC.length,e=last?TOTAL+1:SC[i+1][1],q="#"+id;if(i)tl.set(q,{visibility:"visible"},s-.1);if(!last)tl.set(q,{visibility:"hidden"},e+.3);
 const cam=q+" .cam";tl.fromTo(cam,{scale:i?1.0:1.02},{scale:1.07,duration:e-s,ease:"none"},s);
 if(i){const p="#"+SC[i-1][0],[ax,D]=[["x",1080],["y",1920],["x",-1080],["y",1920]][i%4];
 tl.fromTo(q,{[ax]:D},{[ax]:0,duration:.4,ease:"expo.inOut"},s-.1);tl.to(p,{[ax]:-D,duration:.4,ease:"expo.inOut"},s-.1);fast(s-.1,.4);suono(s-.05,"whoosh",.5)}
 if(document.querySelector(q+" .grid"))tl.fromTo(q+" .grid",{y:0},{y:108*(e-s)/3,duration:e-s,ease:"none"},s);
 if(document.querySelector(q+" .glow"))tl.fromTo(q+" .glow",{scale:.85},{scale:1.2,duration:(e-s)/4,yoyo:true,repeat:3,ease:"sine.inOut"},s)});
}
// da chiamare per ultima
function fine(){
tl.fromTo("#bar",{scaleX:0},{scaleX:1,duration:TOTAL,ease:"none"},0);
const box=document.getElementById("caps");
CAPS.forEach((c,i)=>{const s=c[0][1],e=i+1<CAPS.length?CAPS[i+1][0][1]:TOTAL;if(s<SENZA_SUB)return;const d=document.createElement("div");d.className="cap";const gold=chiara(s);if(gold)d.style.textShadow="none";c.forEach((w,k)=>{const p=document.createElement("span");p.textContent=w[0].replace("…","");p.style.color=gold?(KEY.test(w[0])?"#B00D12":"var(--ink)"):KEY.test(w[0])?"var(--key)":"#fff";p.style.display="inline-block";d.append(p," ");tl.fromTo(p,{opacity:0,x:-22,filter:"blur(14px)"},{opacity:1,x:0,filter:"blur(0px)",duration:.16,ease:"power3.out"},Math.max(s,w[1])-.05)});box.append(d);tl.set(d,{visibility:"visible"},s-.05);tl.set(d,{visibility:"hidden"},e-.05)});
tl.set({}, {}, TOTAL);tl.eventCallback("onUpdate",()=>parts(tl.time()));parts(0);
window.__timelines={main:tl};window.seek=t=>{t+=.0005;tl.time(t);parts(t)};window.PRONTO={TOTAL,CUES,FAST}}
const POLV=getComputedStyle(document.body).getPropertyValue("--a2").trim();
const g=document.getElementById("pt").getContext("2d"),rn=n=>{const x=Math.sin(n*127.1)*43758.5453;return x-Math.floor(x)};
function parts(t){g.clearRect(0,0,1080,1920);for(let i=0;i<46;i++){const v=60+rn(i)*190,y=1960-((rn(i+99)*2000+t*v)%2000),x=rn(i+50)*1080+Math.sin(t*1.3+i)*34,r=2+rn(i+7)*5;g.globalAlpha=.25+.5*Math.abs(Math.sin(t*2+i));g.fillStyle=i%9?POLV:"#FF3B30";g.beginPath();g.arc(x,y,r,0,7);g.fill()}}
