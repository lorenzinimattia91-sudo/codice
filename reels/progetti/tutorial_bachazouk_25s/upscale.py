"""python3 upscale.py <cartella lavoro> : Real-ESRGAN (realesr-general-x4v3) su src.mp4 -> sr/NNNN.jpg a 3x.
Serve sr.pth (release v0.2.5.0 di xinntao/Real-ESRGAN). ~1 s a fotogramma con CPU AMX. Riprende da dove era rimasto."""
import sys,os,cv2,torch,numpy as np,torch.nn as nn,torch.nn.functional as F
from geo import CXS
W=sys.argv[1]; MIX=.68   # quota AI: il resto e' bicubico, per non avere visi 'di plastica'
class Net(nn.Module):
    def __init__(s,nf=64,nc=32,up=4):
        super().__init__(); L=[nn.Conv2d(3,nf,3,1,1),nn.PReLU(nf)]
        for _ in range(nc): L+=[nn.Conv2d(nf,nf,3,1,1),nn.PReLU(nf)]
        s.body=nn.ModuleList(L+[nn.Conv2d(nf,3*up*up,3,1,1)]); s.up=up
    def forward(s,x):
        o=x
        for l in s.body:o=l(o)
        return F.pixel_shuffle(o,s.up)+F.interpolate(x,scale_factor=s.up,mode='nearest')
if __name__=="__main__":
    n=Net(); d=torch.load(W+"/sr.pth",map_location="cpu",weights_only=True); n.load_state_dict(d.get("params_ema",d.get("params",d)))
    n=n.eval().to(memory_format=torch.channels_last); torch.set_num_threads(4); os.makedirs(W+"/sr",exist_ok=True)
    c=cv2.VideoCapture(W+"/src.mp4"); i=-1
    while 1:
        k,f=c.read(); i+=1
        if not k:break
        o=f"{W}/sr/{i:04d}.jpg"
        if os.path.exists(o):continue
        x0=int(min(max(CXS[i]-14-210,0),480-424)); g=f[0:816,x0:x0+424]
        x=torch.from_numpy(g[:,:,::-1].copy()).permute(2,0,1)[None].float()/255
        with torch.inference_mode(),torch.autocast("cpu",dtype=torch.bfloat16): y=n(x.to(memory_format=torch.channels_last))
        y=(y[0].float().clamp(0,1).permute(1,2,0).numpy()[:,:,::-1]*255).astype(np.uint8)
        b=cv2.resize(f,(1440,2556),interpolation=cv2.INTER_CUBIC); h,w=816*3,424*3
        y=cv2.resize(y,(w,h),interpolation=cv2.INTER_AREA); R=b[0:h,x0*3:x0*3+w]; R[:]=cv2.addWeighted(y,MIX,R,1-MIX,0)
        cv2.imwrite(o+".tmp.jpg",b,[1,95]); os.replace(o+".tmp.jpg",o)
    print("fatto",i)
