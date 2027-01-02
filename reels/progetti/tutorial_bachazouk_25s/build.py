"""Tutorial bachazouk 25 s: hook (giri) + tutorial + chiusura. python3 -B build.py <cartella con src.mp4, sr/, profilo.jpg> [test]
Prima: upscale.py"""
from geo import CXS,Y0S
import cv2,numpy as np,subprocess,sys,os
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv2.setNumThreads(1)
W=sys.argv[1]; R=os.path.dirname(os.path.abspath(__file__))+"/../../"
BEB=R+"assets/fonts/BebasNeue-Regular.ttf"; PLA=R+"progetti/ads_feste/assets/fonts/PlayfairDisplay-Italic.ttf"
FPS=30; GOLD=(255,194,59); RED=(227,38,47); WH=(255,255,255)
# numeri sul movimento; il conteggio parte dal 2
BEATS=[(0,2),(.9,3),(1.6,4),(2.3,5),(2.95,6),(3.65,7),(4.45,8),
 (5.2,1),(5.9,2),(6.65,3),(7.4,4),(8.1,5),(8.95,6),(9.7,7),(10.35,8),
 (11.2,1),(12.05,2),(12.85,3),(13.5,4),(14.25,5),(15.0,6),(15.75,7),(16.5,8),
 (17.3,1),(18.05,2),(18.8,3),(19.5,4),(20.2,5),(21.0,6),(21.7,7),(22.45,8),(23.2,1)]
LAB=[(1.95,5.15,"HEAD ROLL","chest leads, head follows"),(5.25,7.95,"ARM OVER","lift the arm, keep the frame"),
 (8.1,9.9,"WALKING TURN","open the way with your hand"),(10.0,11.9,"LUNGE","share the weight, stay long"),
 (12.05,13.35,"TURN IN","bring her back to you"),(13.4,14.2,"CAMBRÉ","support, never push"),
 (14.25,17.0,"HEAD ROLL","bend the knees, go down together"),(18.0,20.15,"MULTIPLE TURNS","2 · 3 · 4"),
 (20.2,21.55,"CATCH","hand on the back, stop the spin"),(21.62,22.4,"BODY DROP","let the head fall"),(22.44,23.6,"HAIR WHIP","head first, then the body")]
SLOW=[(5.75,6.9),(14.8,15.8),(21.65,22.75)]
HAND=[(5.65,150,203),(6.0,164,196),(6.25,190,184),(6.5,200,183),(6.75,194,192),(7.0,192,196)]
BACK=[(20.1,297,348),(20.25,287,345),(20.5,287,343),(20.75,312,348)]
HOOK=(18.0,20.1)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
back=lambda t:1+2.2*(min(1,t)-1)**3+1.2*(min(1,t)-1)**2
def slow(t): return max(ss(a-.25,a,t)*(1-ss(b,b+.25,t)) for a,b in SLOW)
ts=[HOOK[0]+k/FPS for k in range(int((HOOK[1]-HOOK[0])*FPS))]; HK=len(ts); t=0
while t<23.65: ts.append(t); s=slow(t); t+=(1.1*(1-s)+.55*s)/FPS
NT=len(ts); CTA=int(3.3*FPS)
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
    m=ss(HK/FPS,HK/FPS+.6,o)
    for k,(st,s,c,yb,xs) in enumerate([(0,"BACHAZOUK",WH,165,(34,1435)),(.18,"TUTORIAL IN 25 SEC",GREEN,325,(34,1490))]):
        e=(o-st+.12)/.4
        if e<=0: continue
        big=(215,152)[k]*(1+.9*(1-min(1,back(e)))); pul=1+.03*np.sin(o*8)*(1-m) if e>1 else 1
        z=int(big*pul*(1-m)+52*m)
        text(p,540*(1-m)+(xs[0]+F(BEB,z).getlength(s)/2)*m,yb*(1-m)+xs[1]*m,s,F(BEB,z),c,min(1,e*2)*(1-.12*m),glow=.75*(1-m)+.35*m if k else 0)
frames=[]
def load():
    c=cv2.VideoCapture(W+"/src.mp4")
    while 1:
        k,f=c.read()
        if not k:break
        frames.append(f)
LUT=np.array([np.clip(255*((x/255)**.80+.055*np.sin(2*np.pi*(x/255-.5))),0,255) for x in range(256)],np.uint8)
def sr(i):
    f=f"{W}/sr/{i:04d}.jpg"
    if os.path.exists(f): return cv2.imread(f)
    assert len(sys.argv)>2,"manca "+f   # solo nel test si usa il fotogramma non migliorato
    return cv2.resize(frames[i],(1440,2556),interpolation=cv2.INTER_CUBIC)
def getf(t):   # fotogramma 3x; tra due fotogrammi flusso ottico calcolato sull'originale
    p=t*30;i=min(int(p),len(frames)-1);u=p-i;j=min(i+1,len(frames)-1)
    if u<.06 or i==j:return sr(i)
    if u>.94:return sr(j)
    if not slow(t): return sr(i if u<.5 else j)
    g=[cv2.cvtColor(x,6) for x in(frames[i],frames[j])]
    D=cv2.DISOpticalFlow_create(2); f=D.calc(g[0],g[1],None); q=D.calc(g[1],g[0],None); a,b=sr(i),sr(j); h,w=a.shape[:2]
    f=cv2.resize(f,(w,h))*3; q=cv2.resize(q,(w,h))*3
    X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    A=cv2.remap(a,X-u*f[...,0],Y-u*f[...,1],1,borderMode=1);B=cv2.remap(b,X-(1-u)*q[...,0],Y-(1-u)*q[...,1],1,borderMode=1)
    return cv2.addWeighted(A,1-u,B,u,0)
def dance(n,ov=True):
    t=ts[n]; o=n/FPS; hook=n<HK; z=0 if hook else slow(t); m=n-HK; k=min(int(t*30),len(CXS)-1)
    ch=690-55*z; 
    if hook: ch=690-45*ss(0,HK/FPS,o)
    cw=ch*1080/1920; y0=min(max(Y0S[k]+12*z,0),852-ch); x0=min(max(CXS[k]-cw/2-14,0),480-cw); s=1920/ch; q=s/3
    im=cv2.warpAffine(getf(t),np.float32([[q,0,-x0*s],[0,q,-y0*s]]),(1080,1920),flags=cv2.INTER_LINEAR if q<1 else cv2.INTER_CUBIC,borderMode=1)
    im=cv2.addWeighted(im,1.55,cv2.GaussianBlur(im,(0,0),2.2),-.55,0)
    im=cv2.convertScaleAbs(im*np.float32([1.07,.985,1.0]))   # toglie la dominante giallo-verde
    im=cv2.LUT(im,LUT); hsv=cv2.cvtColor(im,40); hsv[...,1]=cv2.convertScaleAbs(hsv[...,1],alpha=1.17); im=cv2.cvtColor(hsv,54)
    global VIG
    if 'VIG' not in globals():
        X,Y=np.meshgrid(np.linspace(-1,1,1080),np.linspace(-1,1,1920)); VIG=(1-.32*np.clip((X**2+Y**2)-.45,0,1))[...,None].astype(np.float32)
    im=(im*VIG).astype(np.uint8)
    p=Image.fromarray(im[:,:,::-1]).convert("RGBA")
    if not ov:return p
    # titolo
    title(p,o)
    if hook or m<5:
        if m>=0 or n>=HK-2: p=Image.blend(p,Image.new("RGBA",p.size,(255,255,255,255)),max(0,.75-.17*max(0,m)))
        if hook: return p
    # conteggio
    cur=[(b,k) for b,k in BEATS if b<=t][-1:]; a=ss(.1,.4,o)
    if cur:
        b,k=cur[0]; age=(n-next(i for i in range(HK,NT) if ts[i]>=b))/FPS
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
            i=next(i for i in range(HK,NT) if ts[i]>=A); j=max(i for i in range(HK,NT) if ts[i]<=B); e=(n-i)/FPS; a=min(1,e/.15)*min(1,(j-n)/5)
            text(p,570,150+int(60*(1-back(e/.35))),x,F(BEB,128),GOLD if "MULTI" in x else WH,a); text(p,570,245,yy,F(PLA,64),WH if "MULTI" in x else GOLD,a)
    for K in (HAND,BACK):
        A,B=K[0][0],K[-1][0]
        if A<=t<=B:
            T=[h[0] for h in K]; X=(np.interp(t,T,[h[1] for h in K])-x0)*s; Y=(np.interp(t,T,[h[2] for h in K])-y0)*s
            q=92+8*np.sin(o*9); al=int(255*ss(A,A+.1,t)*(1-ss(B-.12,B,t)))
            l=Image.new("RGBA",p.size,(0,0,0,0)); ImageDraw.Draw(l).ellipse((X-q,Y-q,X+q,Y+q),outline=(*GOLD,al),width=8); p.alpha_composite(l)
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
    pill(440,.05,"heart","METTI LIKE",WH); pill(720,.4,"plane","CONDIVIDI",WH)
    e=(o-.8)/.4
    if e>0:
        k=max(.05,back(e)); c=(540,1035); r=int(150*k); ang=o*140
        d=ImageDraw.Draw(p); d.arc((c[0]-r-18,c[1]-r-18,c[0]+r+18,c[1]+r+18),ang,ang+290,fill=GOLD,width=9)
        a=PIC.resize((2*r,2*r),1); m=Image.new("L",(4*r,4*r),0); ImageDraw.Draw(m).ellipse((0,0,4*r,4*r),fill=255); p.paste(a,(c[0]-r,c[1]-r),m.resize((2*r,2*r),1))
        q=min(1,e); text(p,540,1255,"Mattia Lorenzini",F(PLA,74),WH,q); text(p,540,1330,"BACHATA SENSUAL & BACHAZOUK",F(BEB,58),GOLD,q)
    if o>1.2:
        e=(o-1.2)/.35; press=o>2.1; k=back(e)*(1-.1*np.exp(-((o-2.1)/.07)**2)); w,h=300*k,64*k
        d=ImageDraw.Draw(p); d.rounded_rectangle((540-w,1445-h,540+w,1445+h),30,fill=RED if not press else GOLD)
        d.text((540,1449),"SEGUIMI" if not press else "SEGUIMI",font=F(BEB,max(8,int(92*k))),fill=WH if not press else (30,8,8),anchor="mm")
        if press and o<2.6:
            u=(o-2.1)/.5; d.rounded_rectangle((540-300-70*u,1381-70*u,840+70*u,1509+70*u),50,outline=GOLD,width=max(1,int(8*(1-u))))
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
        L=[int(v) if v[0]!="s" else next(i for i in range(HK,NT) if ts[i]>=float(v[1:])) for v in sys.argv[2].split(",")]
        T=Image.new("RGB",(6*378,(len(L)+5)//6*672))
        for i,n in enumerate(L):T.paste(fr(n).convert("RGB").resize((378,672)),(i%6*378,i//6*672))
        T.save(W+"/test.jpg");sys.exit()
    load()
    c=list(range(0,N,30))+[N]
    K=list(zip(c,c[1:])); S=[f"{W}/seg{a:04d}.mp4" for a,b in K]
    lab=lambda a,b:any(A<=ts[n]<=B for n in range(a,min(b,NT)) for A,B,_,_ in LAB)
    K=[k for k,f in zip(K,S) if lab(*k) or not os.path.exists(f)]
    with Pool(4) as p: p.map(seg,K,chunksize=1)
    open(W+"/l.txt","w").write("".join(f"file '{s}'\n" for s in S))
