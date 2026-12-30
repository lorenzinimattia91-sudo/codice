"""Tutorial bachata 20 s: python3 build.py <cartella con src.mp4 e profilo.jpg> [test]"""
import cv2,numpy as np,subprocess,sys,os
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv2.setNumThreads(1)
W=sys.argv[1]; R=os.path.dirname(os.path.abspath(__file__))+"/../../"
BEB=R+"assets/fonts/BebasNeue-Regular.ttf"; PLA=R+"progetti/ads_feste/assets/fonts/PlayfairDisplay-Italic.ttf"
FPS=30; GOLD=(255,194,59); RED=(227,38,47); WH=(255,255,255)
# numeri agganciati al MOVIMENTO (indicazioni di Mattia), non alla voce
BEATS=[(0,4),(.85,5),(1.6,6),(2.75,7),(3.75,8), # sospensione 4, bacino andata 5-6, ritorno 7-8 (8 = mano dietro al collo)
 (4.25,1),(4.9,2),(5.6,3),(6.25,4),(6.95,5),(7.55,6),(8.1,7),(8.6,8),   # braccio al collo, cambre, head roll
 (9.1,1),(9.5,2),(9.95,3),(10.3,4),(10.6,5),(11.25,6),(11.9,7),(12.45,8), # giro 1-4, side wave 5-8
 (13.0,1),(13.8,2),(14.65,3),(15.2,4),(15.95,5),(16.5,6),(17.05,7),(17.6,8),(18.3,1)] # caricamento 1-4, doppio giro 5-8, base
LAB=[(1.8,3.55,"DOWN & BOUNCING HIPS","bend the knees, release the hips"),(3.75,5.45,"ARM BEHIND THE NECK","lead the turn, don't pull"),(5.55,6.9,"CAMBRÉ","keep the chest connected"),
 (6.95,9.05,"HEAD ROLL","chest leads, head follows"),(10.6,12.9,"SIDE WAVE","lead it with your body"),
 (13.0,15.85,"CARICAMENTO","1 · 2 · 3 · 4"),(15.95,18.6,"DOUBLE TURN & BASIC","5 · 6 · 7 · 8")]
SLOW=[(2.75,3.35),(3.85,5.4),(8.1,9.1),(15.95,17.4)]
CX=np.array([160,160,160,160,157,165,165,175,170,170,170,170,185,180,175,165,165,160,175,195,175,155,155,170,180,165,165,160,155,160,155,165,150,140,135,117,125,140])*480/270
HAND=[(3.8,368,185),(4.2,378,183),(4.6,363,187),(5.0,333,193),(5.25,325,197)]
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
back=lambda t:1+2.2*(min(1,t)-1)**3+1.2*(min(1,t)-1)**2
def slow(t): return max(ss(a-.25,a,t)*(1-ss(b,b+.25,t)) for a,b in SLOW)
ts=[];t=0
while t<18.7: ts.append(t); s=slow(t); t+=(1.3*(1-s)+.55*s)/FPS
NT=len(ts); CTA=int(4.2*FPS)
_f={}
def F(p,s):
    k=(p,s)
    if k not in _f:_f[k]=ImageFont.truetype(p,s)
    return _f[k]
GREEN=(70,255,95)
def text(im,x,y,s,font,fill,a=1,anchor="mm",glow=0):
    al=int(255*a); w=int(font.getlength(s))+90; h=int(font.size*1.5)+60
    l=Image.new("RGBA",(w,h),(0,0,0,0)); d=ImageDraw.Draw(l); X,Y=w//2,h//2
    d.text((X+3,Y+5),s,font=font,fill=(0,0,0,int(al*.75)),anchor=anchor,stroke_width=5,stroke_fill=(0,0,0,int(al*.45)))
    if glow:
        g=Image.new("RGBA",(w,h),(*fill,0)); ImageDraw.Draw(g).text((X,Y),s,font=font,fill=(*fill,int(al*glow)),anchor=anchor,stroke_width=4,stroke_fill=(*fill,int(al*glow)))
        l=Image.alpha_composite(l,g.filter(ImageFilter.GaussianBlur(12))); d=ImageDraw.Draw(l)
    d.text((X,Y),s,font=font,fill=(*fill,al),anchor=anchor); im.paste(l,(int(x-X),int(y-Y)),l)
def title(p,o):
    m=ss(1.15,1.7,o)
    for k,(st,s,c,yb,xs) in enumerate([(0,"BACHATA SENSUAL",WH,165,(34,1435)),(.18,"TUTORIAL IN 20 SEC",GREEN,325,(34,1490))]):
        e=(o-st+.12)/.4
        if e<=0: continue
        big=(158,152)[k]*(1+.9*(1-min(1,back(e)))); pul=1+.03*np.sin(o*8)*(1-m) if e>1 else 1
        z=int(big*pul*(1-m)+52*m)
        text(p,540*(1-m)+(xs[0]+F(BEB,z).getlength(s)/2)*m,yb*(1-m)+xs[1]*m,s,F(BEB,z),c,min(1,e*2)*(1-.12*m),glow=.75*(1-m)+.35*m if k else 0)
frames=[]
def load():
    c=cv2.VideoCapture(W+"/src.mp4")
    while 1:
        k,f=c.read()
        if not k:break
        frames.append(f)
kern=np.exp(-np.linspace(-2,2,31)**2);kern/=kern.sum()
CXS=np.convolve(np.pad(np.interp(np.arange(0,19,1/30),np.arange(len(CX))*.5,CX),15,'edge'),kern,'valid')
LUT=np.array([np.clip(255*((x/255)**.9+.055*np.sin(2*np.pi*(x/255-.5))),0,255) for x in range(256)],np.uint8)
def getf(t):
    p=t*30;i=min(int(p),len(frames)-1);u=p-i;j=min(i+1,len(frames)-1);a=frames[i];b=frames[j]
    if u<.04 or i==j:return a
    if u>.96:return b
    g=[cv2.cvtColor(x,6) for x in(a,b)]
    D=cv2.DISOpticalFlow_create(1); f=D.calc(g[0],g[1],None); r=D.calc(g[1],g[0],None)
    h,w=g[0].shape; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    A=cv2.remap(a,X-u*f[...,0],Y-u*f[...,1],1,borderMode=1);B=cv2.remap(b,X-(1-u)*r[...,0],Y-(1-u)*r[...,1],1,borderMode=1)
    return cv2.addWeighted(A,1-u,B,u,0)
def dance(n,ov=True):
    t=ts[n]; z=slow(t); o=n/FPS
    ch=700+(790-700)*(1-ss(1.1,1.9,o)); ch+=(640-ch)*z; cw=ch*1080/1920; s=1920/ch
    y0=40-32*ss(12.8,14.2,t); y0-=40*(1-ss(1.1,1.9,o)); cx=CXS[min(int(t*30),len(CXS)-1)]; x0=min(max(cx-cw/2-14,0),480-cw)
    src=cv2.bilateralFilter(getf(t),5,14,3)
    im=cv2.warpAffine(src,np.float32([[s,0,-x0*s],[0,s,-y0*s]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=1)
    im=cv2.addWeighted(im,1.75,cv2.GaussianBlur(im,(0,0),3.2),-.75,0)
    im=cv2.LUT(im,LUT); hsv=cv2.cvtColor(im,40); hsv[...,1]=cv2.convertScaleAbs(hsv[...,1],alpha=1.2); im=cv2.cvtColor(hsv,54)
    global VIG
    if 'VIG' not in globals():
        X,Y=np.meshgrid(np.linspace(-1,1,1080),np.linspace(-1,1,1920)); VIG=(1-.32*np.clip((X**2+Y**2)-.45,0,1))[...,None].astype(np.float32)
    im=(im*VIG).astype(np.uint8)
    p=Image.fromarray(im[:,:,::-1]).convert("RGBA")
    if not ov:return p
    # titolo
    title(p,o)
    # conteggio
    cur=[(b,k) for b,k in BEATS if b<=t][-1:]; a=ss(.1,.4,o)
    if cur:
        b,k=cur[0]; age=(n-next(i for i in range(NT) if ts[i]>=b))/FPS
        l=Image.new("RGBA",p.size,(0,0,0,0)); d=ImageDraw.Draw(l)
        d.rounded_rectangle((34,470,134,1370),50,fill=(0,0,0,115))
        for i in range(1,9):
            y=528+(i-1)*112
            if i==k: continue
            d.text((84,y),str(i),font=F(BEB,62),fill=(255,255,255,235 if i<k else 120),anchor="mm")
        y=528+(k-1)*112; e=max(0,1-age/.25); r=54+22*e
        if age<.45: q=54+90*age/.45; d.ellipse((84-q,y-q,84+q,y+q),outline=(*GOLD,int(200*(1-age/.45))),width=5)
        d.ellipse((84-r,y-r,84+r,y+r),fill=(*GOLD,255)); d.text((84,y+2),str(k),font=F(BEB,int(92+28*e)),fill=(20,8,8,255),anchor="mm")
        p.alpha_composite(l)
    for A,B,x,yy in LAB:
        if A<=t<=B:
            i=next(i for i in range(NT) if ts[i]>=A); j=max(i for i in range(NT) if ts[i]<=B); e=(n-i)/FPS; a=min(1,e/.15)*min(1,(j-n)/5)
            text(p,570,150+int(60*(1-back(e/.35))),x,F(BEB,128),GOLD if "TURN" in x else WH,a); text(p,570,245,yy,F(PLA,58),WH if "TURN" in x else GOLD,a)
    if 3.8<=t<=5.25:
        hx=np.interp(t,[h[0] for h in HAND],[h[1] for h in HAND]);hy=np.interp(t,[h[0] for h in HAND],[h[2] for h in HAND])
        X=(hx-x0)*s;Y=(hy-y0)*s; q=78+8*np.sin(o*9); al=int(255*ss(3.8,3.9,t)*(1-ss(5.1,5.25,t)))
        l=Image.new("RGBA",p.size,(0,0,0,0)); d=ImageDraw.Draw(l); d.ellipse((X-q,Y-q,X+q,Y+q),outline=(*GOLD,al),width=8); p.alpha_composite(l)
    for A,B,C,D0 in ((.55,1.3,405,250),(2.5,3.45,418,244)):
        if A<=t<=B:
            al=ss(A,A+.1,t)*(1-ss(B-.1,B,t)); X=(D0-x0)*s; Y=(C-y0)*s
            l=Image.new("RGBA",p.size,(0,0,0,0)); d=ImageDraw.Draw(l); q=150+10*np.sin(o*10)
            d.arc((X-q,Y-q*.55,X+q,Y+q*.55),o*300,o*300+290,fill=(*GOLD,int(255*al)),width=8)
            for i in range(3):
                yy=Y-60+i*50; g=int(255*al*(.35+.65*max(0,np.sin(o*12-i*1.1)))); d.line([(X-245,yy),(X-210,yy+32),(X-175,yy)],fill=(*GREEN,g),width=12,joint="curve")
            p.alpha_composite(l)
    if z>.3:
        text(p,980,1330,"SLOW",F(BEB,52),WH,min(1,(z-.3)*2)*.9)
    return p
SC=2
def icon(kind):
    S=360; l=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(l)
    if kind=="heart":
        q=np.linspace(0,2*np.pi,200); d.polygon([(S/2+16*np.sin(v)**3*9.5,S/2-10-(13*np.cos(v)-5*np.cos(2*v)-2*np.cos(3*v)-np.cos(4*v))*9.5) for v in q],fill=RED)
    else:
        d.polygon([(30,160),(330,40),(215,320),(160,205)],fill=WH); d.line([(160,205),(330,40)],fill=(58,5,8),width=12)
    return l.resize((S//2,S//2),1)
def cta(n):
    global BG,PIC
    if 'BG' not in globals():
        b=np.array(dance(NT-1,False).convert("RGB")); b=cv2.GaussianBlur(b,(0,0),26).astype(np.float32)
        g=np.linspace(0,1,1920)[:,None,None]; BG=Image.fromarray((b*.28+np.float32([58,5,8])*(.35+.75*g)).clip(0,255).astype(np.uint8)).convert("RGBA")
        q=Image.open(W+"/profilo.jpg").convert("RGB"); PIC=q.crop((415,1675,665,1925)).resize((300,300),1)
    o=n/FPS; p=BG.copy(); d=ImageDraw.Draw(p)
    for i in range(26):
        x=(i*397)%1080; y=1920-((o*(60+i%5*30)+i*271)%1920); r=2+i%4
        l=ImageDraw.Draw(p); l.ellipse((x-r,y-r,x+r,y+r),fill=(150,95,35,255))
    def pill(y,st,ic,s,fill):
        e=(o-st)/.4
        if e<=0:return
        x=int((1-back(e))*(-1100)); l=Image.new("RGBA",p.size,(0,0,0,0)); D=ImageDraw.Draw(l)
        D.rounded_rectangle((150+x,y-110,930+x,y+110),110,fill=(20,4,5,215),outline=(*GOLD,255),width=5)
        k=1+.22*np.exp(-6*max(0,o-st-.4))*abs(np.sin(12*max(0,o-st-.4)))+.05*np.sin(o*6); I=icon(ic); I=I.resize((int(150*k),)*2,1)
        l.alpha_composite(I,(max(0,int(270+x-I.width/2)),int(y-I.height/2))) if 270+x>80 else None
        D.text((610+x,y+6),s,font=F(BEB,135),fill=(*fill,255),anchor="mm"); p.alpha_composite(l)
        if ic=="heart":
            for j in range(7):
                u=(o-st-.4-j*.07)/1.1
                if 0<u<1:
                    h=icon("heart").resize((54,54),1); h.putalpha(h.getchannel("A").point(lambda v:int(v*(1-u)))); p.alpha_composite(h,(int(240+(j-3)*38+20*np.sin(u*6+j)),int(y-60-260*u)))
    pill(440,.1,"heart","METTI LIKE",WH); pill(720,.65,"plane","CONDIVIDI",WH)
    e=(o-1.25)/.45
    if e>0:
        k=max(.05,back(e)); c=(540,1035); r=int(150*k); ang=o*140
        d=ImageDraw.Draw(p); d.arc((c[0]-r-18,c[1]-r-18,c[0]+r+18,c[1]+r+18),ang,ang+290,fill=GOLD,width=9)
        a=PIC.resize((2*r,2*r),1); m=Image.new("L",(4*r,4*r),0); ImageDraw.Draw(m).ellipse((0,0,4*r,4*r),fill=255); p.paste(a,(c[0]-r,c[1]-r),m.resize((2*r,2*r),1))
        q=min(1,e); text(p,540,1255,"Mattia Lorenzini",F(PLA,74),WH,q); text(p,540,1330,"BACHATA SENSUAL",F(BEB,58),GOLD,q)
    if o>1.8:
        e=(o-1.8)/.35; press=o>2.7; k=back(e)*(1-.1*np.exp(-((o-2.7)/.07)**2)); w,h=300*k,64*k
        d=ImageDraw.Draw(p); d.rounded_rectangle((540-w,1445-h,540+w,1445+h),30,fill=RED if not press else GOLD)
        d.text((540,1449),"SEGUIMI" if not press else "SEGUIMI",font=F(BEB,max(8,int(92*k))),fill=WH if not press else (30,8,8),anchor="mm")
        if press and o<3.2:
            u=(o-2.7)/.5; d.rounded_rectangle((540-300-70*u,1381-70*u,840+70*u,1509+70*u),50,outline=GOLD,width=max(1,int(8*(1-u))))
        text(p,540,1570,"per altri contenuti",F(PLA,64),WH,min(1,e))
    if n<8:
        p=Image.blend(p,dance(NT-1).filter(ImageFilter.GaussianBlur(n*3)),1-(n+1)/9)
    return p
def fr(n): return dance(n) if n<NT else cta(n-NT)
def seg(k):
    a,b=k; o=f"{W}/seg{a:04d}.mp4"
    P=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -an -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -threads 1 {o}".split(),stdin=subprocess.PIPE)
    for n in range(a,b): P.stdin.write(fr(n).convert("RGB").tobytes())
    P.stdin.close();P.wait();return o
if __name__=="__main__":
    N=NT+CTA; print("ballo",NT/FPS,"totale",N/FPS)
    if len(sys.argv)>2:
        load(); T=Image.new("RGB",(6*378,2*672)); at=[lambda x:0]
        L=[8,26,44,next(i for i in range(NT) if ts[i]>=3.1)]+[next(i for i in range(NT) if ts[i]>=x) for x in(4.3,6.3,8.6,11.2,15.0,16.6)]+[NT+25,NT+62,NT+110]
        for i,n in enumerate(L):T.paste(fr(n).convert("RGB").resize((378,672)),(i%6*378,i//5*672))
        T.save(W+"/test.jpg");sys.exit()
    load()
    c=list(range(0,N,30))+[N]
    K=list(zip(c,c[1:])); S=[f"{W}/seg{a:04d}.mp4" for a,b in K]
    lab=lambda a,b:any(A<=ts[n]<=B for n in range(a,min(b,NT)) for A,B,_,_ in LAB)
    K=[k for k,f in zip(K,S) if lab(*k) or not os.path.exists(f)]
    with Pool(4) as p: p.map(seg,K,chunksize=1)
    open(W+"/l.txt","w").write("".join(f"file '{s}'\n" for s in S))
