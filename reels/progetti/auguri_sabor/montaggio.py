"""Reel auguri Sabor Latino. Uso: montaggio.py CARTELLA_CLIP LOGO.png MUSICA.wav OUT.mp4 [--still f1,f2,..]
Tutto a griglia: 1 beat = 14 fotogrammi. Shot = (clip, beat, src_in, src_out, curva, (x,y,zoom) inizio, fine, transizione)"""
import sys,subprocess,os,math
from multiprocessing import Pool
import numpy as np, cv2
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
SRC,LOGO,MUS,OUT=sys.argv[1:5]
W,H,FPS,BT=1080,1920,30,14
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/fonts/')
R='ramp'; L='lin'      # ramp = entra veloce e rallenta
S=[ # intro: la domanda
('425719',5,.0,1.65,L,(.42,.49,1.12),(.52,.48,1.42),'none'),
('426334',3,.0,.62,L,(.5,.38,1.25),(.5,.30,1.75),'whip'),
# ritornello 1
('425736',3,3.25,4.75,L,(.62,.38,1.1),(.6,.35,1.3),'flash'),
('425768',1,4.0,4.9,L,(.45,.55,1.3),(.5,.5,1.15),'punch'),
('426320',2,.0,1.15,L,(.4,.42,1.15),(.42,.42,1.35),'whip'),
('425735',2,1.0,2.05,L,(.55,.4,1.05),(.5,.38,1.25),'punch'),
('425761',2,2.4,3.35,L,(.5,.42,1.25),(.5,.4,1.05),'whip'),
('425756',2,1.55,2.75,L,(.55,.42,1.15),(.6,.4,1.4),'punch'),
('425764',2,1.45,2.1,L,(.45,.36,1.3),(.4,.33,1.7),'whip'),
('425734',2,4.9,5.75,L,(.4,.3,1.15),(.4,.28,1.5),'punch'),
('425735',2,9.55,10.4,L,(.5,.32,1.1),(.5,.26,1.55),'whip'),
('425738',2,3.0,3.75,L,(.6,.34,1.15),(.68,.28,1.55),'punch'),
('426320',2,8.95,9.75,L,(.6,.36,1.1),(.7,.32,1.4),'whip'),
('426331',3,3.75,4.58,L,(.4,.3,1.3),(.45,.28,1.85),'punch'),
('426323',3,10.35,11.75,L,(.45,.38,1.1),(.42,.33,1.6),'whip'),
('425719',2,6.0,8.4,L,(.5,.42,1.1),(.5,.45,1.2),'whip'),
('426322',1,2.45,3.0,L,(.6,.35,1.35),(.65,.33,1.5),'punch'),
('426319',1,15.95,16.4,L,(.45,.32,1.35),(.45,.3,1.6),'punch'),
# break: rallentatore
('426332',4,3.5,4.6,L,(.5,.36,1.05),(.5,.26,1.5),'fade'),
('425743',4,23.95,25.05,L,(.55,.38,1.0),(.6,.3,1.25),'fade'),
('425734',4,8.55,9.38,L,(.5,.3,1.05),(.45,.24,1.5),'fade'),
('425736',4,5.35,6.05,L,(.4,.3,1.05),(.4,.24,1.4),'fade'),
# drop: SIETE VOI, un volto per beat
('425719',1,6.35,6.7,L,(.62,.5,1.3),(.68,.49,1.45),'flash'),
('426320',1,2.2,2.65,L,(.25,.42,1.4),(.22,.42,1.6),'punch'),
('426322',1,6.6,7.1,L,(.5,.32,1.3),(.5,.32,1.5),'punch'),
('425756',1,1.0,1.4,L,(.68,.34,1.45),(.68,.34,1.7),'punch'),
('426323',1,9.35,9.62,L,(.42,.3,1.3),(.42,.3,1.5),'punch'),
('425738',1,.05,.5,L,(.55,.3,1.25),(.6,.28,1.5),'punch'),
('425735',1,16.0,16.45,L,(.6,.32,1.3),(.7,.28,1.55),'punch'),
('426331',1,2.45,2.8,L,(.45,.3,1.5),(.42,.28,1.8),'punch'),
# grazie
('426332',2,2.95,4.0,L,(.5,.34,1.1),(.5,.3,1.3),'whip'),
('426322',2,5.4,6.45,L,(.5,.4,1.05),(.5,.33,1.35),'punch'),
('425761',2,7.6,8.55,L,(.5,.42,1.05),(.5,.38,1.3),'whip'),
('425764',2,.0,.62,L,(.45,.36,1.1),(.5,.33,1.4),'punch'),
# buone feste
('425719',8,.55,2.55,L,(.46,.60,1.4),(.48,.53,1.06),'flash'),
# Mattia & Tonia
('425728',4,33.7,35.2,L,(.55,.29,1.35),(.52,.27,1.75),'whip'),
('425731',4,15.1,16.9,L,(.55,.5,1.4),(.6,.46,1.8),'punch'),
# finale
('425761',8,.75,1.35,L,(.6,.2,1.1),(.55,.2,1.25),'fade'),
]
assert sum(s[1] for s in S)==96,sum(s[1] for s in S)
ST=np.cumsum([0]+[s[1] for s in S]).tolist()
GOLD=((255,226,150),(214,150,52)); WHITE=((255,255,255),(226,226,232)); RED=((255,70,60),(200,16,30))
BB=FD+'BebasNeue-Regular.ttf'; PF=FD+'PlayfairDisplay-Italic[wght].ttf'
# testi: (beat_in, beat_out, y_centro, testo, font, larghezza_max, corpo_max, colore)
TX=[(0,4.9,1180,'IL REGALO PIÙ BELLO',BB,940,190,WHITE),(1,4.9,1345,"di quest'anno?",PF,820,140,GOLD),
(5,8,1200,'non era sotto',PF,760,130,WHITE),(6,8,1355,"L'ALBERO",BB,900,240,RED),
(8,12,1160,'era',PF,400,150,WHITE),(8,12,1335,'IN PISTA!',BB,960,330,GOLD),
(12,20,1190,'ogni',PF,400,130,WHITE),(12.5,20,1340,'GIRO',BB,900,290,GOLD),
(20,28,1210,'ogni',PF,400,130,WHITE),(20.5,28,1360,'SORRISO',BB,900,290,GOLD),
(28,36,1210,'ogni',PF,400,130,WHITE),(28.5,36,1360,'RISATA',BB,900,290,GOLD),
(40,44,1250,'ogni',PF,400,130,WHITE),(41,44,1400,'ABBRACCIO',BB,900,270,GOLD),
(44,48,1300,'ogni brivido.',PF,820,150,WHITE),
(48,55.8,1210,'Il regalo più bello',PF,900,130,WHITE),(52,55.8,1350,"DI QUEST'ANNO…",BB,900,200,GOLD),
(56,64,1200,'SIETE',BB,700,250,WHITE),(56,64,1430,'VOI',BB,700,380,GOLD),
(64,72,1220,'GRAZIE',BB,860,300,WHITE),(65,72,1390,'per aver ballato con noi',PF,920,110,GOLD),
(72,80,1215,'BUONE',BB,860,290,WHITE),(73,80,1445,'FESTE',BB,860,330,GOLD),
(80,88,1250,'da',PF,300,110,WHITE),(80.5,88,1390,'MATTIA & TONIA',BB,960,240,GOLD),
(89,96,1090,'nel 2027 balla con noi',PF,860,110,WHITE),
(90,96,1235,'TAGGA CHI BALLA CON TE',BB,860,130,GOLD),
(91,96,1355,'saborlatinolivorno.com',PF,640,66,WHITE)]
def mk(text,font,mw,size,col):
    f=ImageFont.truetype(font,size)
    if font==PF: f.set_variation_by_axes([700])
    b=f.getbbox(text)
    if b[2]-b[0]>mw:
        size=int(size*mw/(b[2]-b[0]));f=ImageFont.truetype(font,size)
        if font==PF:f.set_variation_by_axes([700])
        b=f.getbbox(text)
    p=60;w,h=b[2]-b[0]+2*p,b[3]-b[1]+2*p
    m=Image.new('L',(w,h));ImageDraw.Draw(m).text((p-b[0],p-b[1]),text,font=f,fill=255);m=np.asarray(m,np.float32)/255
    t=np.clip((np.arange(h)-p)/(h-2*p),0,1)[:,None,None]
    c=np.array(col[0],np.float32)*(1-t)+np.array(col[1],np.float32)*t;c=np.broadcast_to(c,(h,w,3))
    sh=cv2.GaussianBlur(np.roll(m,(6,3),(0,1)),(0,0),5)*.75+cv2.GaussianBlur(m,(0,0),22)*.55
    sh=np.clip(sh,0,.92);a=m+sh*(1-m)
    return np.dstack([c[:,:,::-1]*m[:,:,None],a])   # BGR premoltiplicato
def blit(fr,im,cx,cy,sc,al,rot=0):
    if al<=0:return
    h,w=im.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),rot,sc)
    nw,nh=int(w*sc)+8,int(h*sc)+8;M[0,2]+=nw/2-w/2;M[1,2]+=nh/2-h/2
    o=cv2.warpAffine(im,M,(nw,nh),flags=cv2.INTER_LINEAR)*al
    x,y=int(cx-nw/2),int(cy-nh/2);x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+nw),min(H,y+nh)
    if x1<=x0 or y1<=y0:return
    o=o[y0-y:y1-y,x0-x:x1-x];fr[y0:y1,x0:x1]=fr[y0:y1,x0:x1]*(1-o[:,:,3:])+o[:,:,:3]
def logo():
    im=Image.open(LOGO).convert('RGBA');a=np.asarray(im,np.float32)
    al=a[:,:,3:]/255 if a[:,:,3].min()<250 else np.clip(a[:,:,:3].max(2,keepdims=True)/90,0,1)
    k=np.dstack([a[:,:,2::-1]*al,al]);ys,xs=np.where(al[:,:,0]>.1);k=k[ys.min():ys.max()+1,xs.min():xs.max()+1]
    s=980/k.shape[1];return cv2.resize(k,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
def load(i):
    c,b,a,z=S[i][:4];slow=(z-a)*30/(b*BT)<.85 
    p=f'{SRC}/{c}.mp4'
    r=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=avg_frame_rate','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip().strip(',').split('/')
    fps=float(r[0])/float(r[1]);mi=slow and fps<45 and i<len(S)-1
    vf=('minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none,' if mi else 'fps=60,')+f'scale={W}:{H}:flags=lanczos,unsharp=5:5:0.7,format=bgr24'
    pre=min(a,.12)
    q=subprocess.run(['ffmpeg','-v','error','-ss',f'{a-pre:.3f}','-t',f'{z-a+pre+.15:.3f}','-threads','1','-i',p,'-an','-vf',vf,'-f','rawvideo','-'],capture_output=True).stdout
    f=np.frombuffer(q,np.uint8).reshape(-1,H,W,3);return f,pre
def ease(x):return 1-(1-min(max(x,0),1))**3
x=np.arange(256)/255.;crv=np.clip(x+.10*np.sin(2*np.pi*(x-.5))*.75+.015,0,1)  # contrasto
LUT=np.dstack([np.clip(crv*g,0,1)*255 for g in(1.0,.985,1.03)]).astype(np.uint8)
LIFT=(np.clip(x**.78*1.04,0,1)*255).astype(np.uint8)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
VIG=(1-.38*np.clip(((xx/W-.5)**2*1.5+(yy/H-.45)**2*1.6),0,1)**1.0)
BOT=1-.42*np.clip((yy/H-.50)/.25,0,1)*np.clip((1.0-yy/H)/.12+.3,0,1)   # leggibilita' testi
MASK=(VIG*BOT)[:,:,None].astype(np.float32)
rg=np.random.default_rng(3);NP=70
P=dict(x=rg.uniform(0,W,NP),y=rg.uniform(0,H,NP),v=rg.uniform(3,9,NP),r=rg.uniform(3,11,NP),ph=rg.uniform(0,6.28,NP))
def particles(fr,f,amt,gold):
    l=np.zeros((H//2,W//2,3),np.uint8);n=int(NP*amt)
    for i in range(n):
        yv=(P['y'][i]+P['v'][i]*f)%(H+60)-30;xv=P['x'][i]+34*math.sin(f/26+P['ph'][i])
        c=(90,190,255) if gold and i%2 else (255,255,255)
        cv2.circle(l,(int(xv/2),int(yv/2)),max(1,int(P['r'][i]/2)),tuple(int(v*(.55+.3*math.sin(f/9+P['ph'][i]))) for v in c),-1,cv2.LINE_AA)
    l=cv2.GaussianBlur(l,(0,0),1.8);l=cv2.resize(l,(W,H)).astype(np.float32);return 255-(255-fr)*(255-l)/255
def rend(src,cx,cy,z,ang=0,dx=0):
    vw,vh=W/z,H/z;px=min(max(cx*W,vw/2),W-vw/2);py=min(max(cy*H,vh/2),H-vh/2)
    M=cv2.getRotationMatrix2D((px,py),ang,z);M[0,2]+=W/2-px+dx;M[1,2]+=H/2-py
    return cv2.warpAffine(src,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def shot(i,only=None):
    c,b,a,z,cv,p0,p1,tr=S[i];src,pre=load(i);f0=ST[i]*BT;n=b*BT;last=i==len(S)-1
    wr=None
    if only is None:
        wr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-threads','1','-pix_fmt','yuv420p',f'{OUT}.{i:02d}.mp4'],stdin=subprocess.PIPE)
    T=[(t,mk(*t[3:])) for t in TX if t[0]*BT<f0+n and t[1]*BT>f0]
    lg=logo() if last else None
    sp=(z-a)/n
    for k in range(n) if only is None else only:
        F=f0+k;u=k/max(1,n-1);t=pre+a*0+k*sp
        j=t*60;w=sp*60
        if w>=2.6:    # fast motion: scia di movimento
            idx=[min(len(src)-1,int(j+q*w/4)) for q in range(4)];base=np.mean([src[q] for q in idx],0,dtype=np.float32).astype(np.uint8)
        else: base=src[min(len(src)-1,int(round(j)))]
        e=u*u*(3-2*u);cx,cy,zm=[p0[q]*(1-e)+p1[q]*e for q in range(3)]
        beat=(F%BT)/BT; pulse=.028*(1-beat)**3 if (8*BT<=F<40*BT or 56*BT<=F<88*BT) else 0
        zm*=1+pulse;ang=dx=0;blur=0
        if tr in('punch','flash'):zm*=1+.30*(1-ease(k/7))
        if tr=='whip':
            q=1-ease(k/6);d=1 if i%2 else -1;dx=d*q*W*.55;ang=-d*q*7;blur=int(q*150)
        if tr=='flash':
            q=max(0,1-k/12);dx+=q*26*math.sin(k*2.3);cy+=q*.012*math.cos(k*2.9)
        nx=S[i+1][7] if not last else None
        if nx=='whip' and k>=n-3: q=(k-n+4)/3;d=1 if (i+1)%2 else -1;dx-=d*q*W*.22;blur=max(blur,int(q*110));zm*=1+.06*q
        im=rend(base,cx,cy,max(zm,1),ang,dx)
        if blur>3: im=cv2.blur(im,(blur|1,1))
        if c in('425728','425731'): im=cv2.LUT(im,LIFT)
        im=cv2.LUT(im,LUT)
        hs=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);hh=hs[:,:,0];s=hs[:,:,1].astype(np.float32)
        red=(hh<9)|(hh>170);grn=(hh>22)&(hh<50)
        hs[:,:,1]=np.clip(s*np.where(grn,.72,np.where(red,1.16,1.06)),0,255);im=cv2.cvtColor(hs,cv2.COLOR_HSV2BGR)
        fr=im.astype(np.float32)*MASK
        if last:
            m=ease(k/10);bl=cv2.resize(cv2.GaussianBlur(cv2.resize(fr,(W//8,H//8)),(0,0),5),(W,H));dk=bl*.20+np.array([10,6,34],np.float32)*.8
            fr=fr*(1-m)+dk*m
        slowp=40*BT<=F<56*BT
        fr=particles(fr,F,1.0 if F>=72*BT or slowp or F<8*BT else .45,F>=56*BT)
        if last:
            q=(F-88*BT-4)/12
            if q>0:blit(fr,lg,W/2,690,(.7+.3*ease(q))*(1+.012*math.sin(F/14)),min(1,q*1.6))
        for (bi,bo,y,txt,*_),img in T:
            ti=F-bi*BT;to=bo*BT-F
            if ti<0 or to<=0:continue
            g=min(ti/8,1);bk=1+2.2*(g-1)**3+1.2*(g-1)**2   # easeOutBack
            slow=40<=bi<56
            if F>=0 and bi==0: sc,al=1+.03*(ti<4),1        # gancio visibile dal primo fotogramma
            elif slow: sc,al=.94+.06*ease(ti/14)+.0008*ti,min(1,ti/12)
            else: sc,al=1.7-.7*bk if g<1 else 1,min(1,ti/4)
            if g>=1 and not slow and F<88*BT: sc*=1+.045*(1-beat)**3
            if to<4 and F<88*BT: al*=to/4;sc*=1+.12*(4-to)/4
            blit(fr,img,W/2,y,sc,al,0)
        if tr=='flash':fr+=(255-fr)*max(0,1-k/7)*.85
        if tr=='fade' and k<8 :fr+=(np.array([120,190,255],np.float32)-fr)*(1-k/8)*.45
        if tr=='punch' and k<3:fr+=(255-fr)*(.28-.09*k)
        if last and k>n-6 : fr*=1
        o=np.clip(fr,0,255).astype(np.uint8)
        if wr:wr.stdin.write(o.tobytes())
        else:cv2.imwrite(f'{OUT}_{F:04d}.jpg',cv2.resize(o,(360,640),interpolation=cv2.INTER_AREA))
    if wr:wr.stdin.close();wr.wait()
    return i
def still(i):return shot(i,[S[i][1]*BT//3,S[i][1]*BT*5//6])
if __name__=='__main__':
    if '--still' in sys.argv:
        with Pool(4) as p:p.map(still,range(len(S)),1)
        sys.exit()
    order=sorted(range(len(S)),key=lambda i:-S[i][1])
    if '--only' in sys.argv: order=[int(v) for v in sys.argv[-1].split(',')]
    with Pool(4) as p:
        for _ in p.imap_unordered(shot,order,1):pass
    open(OUT+'.txt','w').writelines(f"file '{OUT}.{i:02d}.mp4'\n" for i in range(len(S)))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',OUT+'.txt','-i',MUS,'-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','19','-maxrate','11M','-bufsize','20M','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart','-t','44.8',OUT],check=True)
