"""python3 -B copertina.py <cartella lavoro con sr/ e dl.pth> <secondo> <out.jpg> [TITOLO] [sec] [sequenza] [x0 y0 larghezza in px originali]
Stile della serie: luce calda e scura, script + titolo oro in alto, TUTORIAL / IN N SEC in basso, pillola oro. Tutto dentro il 3:4 (y 240-1680)."""
import sys,os,cv2,numpy as np,torch,torchvision
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,T,O=sys.argv[1:4]; a=sys.argv[4:]; TIT,SEC,SEQ=(a+["BACHAZOUK","25","02"][len(a):])[:3]; x0,y0,w=[float(v) for v in (a[3:6] or (118,28,310))]
F=os.path.dirname(os.path.abspath(__file__))+"/../../assets/fonts/"
if T.endswith(".png"):   # foto gia' pronta (Gemini): solo una sfumatura scura sotto le scritte
    im=Image.open(T).convert("RGB").resize((1080,1920),1); im=np.asarray(im).astype(np.float32); Y=np.linspace(0,1,1920)[:,None,None]
    im*=1-.55*np.clip((Y-.58)/.25,0,1)-.35*np.clip((.26-Y)/.12,0,1); im=Image.fromarray(im.clip(0,255).astype(np.uint8)).convert("RGBA")
else:
    f=cv2.imread(f"{W}/sr/{round(float(T)*30):04d}.jpg")
    s=1080/(w*3); M=np.float32([[s,0,-x0*3*s],[0,s,-y0*3*s]]); im=cv2.warpAffine(f,M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=1)
    # maschera della coppia: persone di DeepLab, solo quelle dentro l'area centrale
    m=torchvision.models.segmentation.deeplabv3_mobilenet_v3_large(weights=None,weights_backbone=None,aux_loss=True); m.load_state_dict(torch.load(W+"/dl.pth",weights_only=True)); m.eval()
    r=cv2.cvtColor(cv2.resize(im,(540,960)),4).astype(np.float32)/255; x=torch.from_numpy((r-[.485,.456,.406])/[.229,.224,.225]).permute(2,0,1)[None].float()
    with torch.no_grad(): p=m(x)["out"].softmax(1)[0,15].numpy()
    b=(p>.5).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(b); k=1+np.argmax(st[1:,4]); p=p*(cv2.dilate((l==k).astype(np.uint8),np.ones((15,15)))>0)
    p=cv2.dilate(p,np.ones((7,7)))
    p=cv2.GaussianBlur(cv2.resize(p,(1080,1920)),(0,0),16)[...,None]
    im=im.astype(np.float32)/255
    g=im.mean(2,keepdims=True)
    bg=cv2.GaussianBlur(im,(0,0),3.5); gb=bg.mean(2,keepdims=True); bg=(gb+(bg-gb)*.5)**1.2*np.float32([.38,.56,.74])      # sfondo scuro ambrato
    fg=(g+(im-g)*.95)**1.08*np.float32([.70,.86,1.0])                                                                     # coppia calda
    im=fg*p+bg*(1-p)
    Y=np.linspace(0,1,1920)[:,None,None]; im*=1-.62*np.clip((Y-.56)/.3,0,1)-.5*np.clip((.235-Y)/.12,0,1)
    im=Image.fromarray((im.clip(0,1)[:,:,::-1]*255).astype(np.uint8)).convert("RGBA")
def put(t,cy,font,gold,sw=0,x=540,anchor="mm"):
    L=Image.new("L",im.size,0); d=ImageDraw.Draw(L); d.text((x,cy),t,font=font,fill=255,anchor=anchor,stroke_width=sw); bb=L.getbbox()
    sh=Image.new("RGBA",im.size,(0,0,0,0)); sh.putalpha(L.filter(ImageFilter.GaussianBlur(12)).point(lambda v:min(255,int(v*1.5)))); im.alpha_composite(sh,(0,6)); im.alpha_composite(sh)
    if gold:
        y=np.clip((np.arange(1920)-bb[1])/(bb[3]-bb[1]),0,1); c=np.stack([np.interp(y,[0,.35,.55,1],v) for v in ([250,236,214,176],[224,194,160,120],[150,110,74,44])],1)
        G=Image.fromarray(np.repeat(c[:,None].astype(np.uint8),1080,1)).convert("RGBA")
    else: G=Image.new("RGBA",im.size,(252,249,242,255))
    G.putalpha(L); im.alpha_composite(G); return bb
B=lambda z:ImageFont.truetype(F+"BebasNeue-Regular.ttf",z)
def fit(t,wd,mx):
    z=60
    while z<mx and B(z+2).getlength(t)<wd:z+=2
    return B(z)
put("Mattia y Tonia",322,ImageFont.truetype(F+"GreatVibes-Regular.ttf",138),True,1)
put(TIT,452,fit(TIT,900,188),True,3)
put("TUTORIAL",1310,B(192),False,3)
t1,t2=B(192).getlength("IN "),B(192).getlength(f"{SEC} SEC"); xx=540-(t1+t2)/2
put("IN",1468,B(192),False,3,xx,"lm"); put(f"{SEC} SEC",1468,B(192),True,3,xx+t1,"lm")
# pillola
L=Image.new("L",im.size,0); d=ImageDraw.Draw(L); d.rounded_rectangle((335,1568,745,1656),44,fill=255); d.rectangle((130,1610,335,1613),fill=150); d.rectangle((745,1610,950,1613),fill=150)
y=np.clip((np.arange(1920)-1568)/88,0,1); c=np.stack([np.interp(y,[0,.5,1],v) for v in ([240,214,170],[206,164,116],[126,78,42])],1)
G=Image.fromarray(np.repeat(c[:,None].astype(np.uint8),1080,1)).convert("RGBA"); G.putalpha(L); im.alpha_composite(G)
ImageDraw.Draw(im).text((540,1615),f"SEQUENZA {SEQ}",font=B(70),fill=(38,22,8),anchor="mm")
im.convert("RGB").save(O,quality=95)
