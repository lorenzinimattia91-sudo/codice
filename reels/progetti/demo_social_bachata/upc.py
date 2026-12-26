import cv2,numpy as np,openvino as ov,sys,time
from ovm import build
im=cv2.imread('cov/m01.png');k=sys.argv[1];W=2160;Hh=3840
def save(o,n):cv2.imwrite(f'cov/u_{n}.png',cv2.resize(o,(W,Hh),interpolation=cv2.INTER_AREA if o.shape[1]>=W else cv2.INTER_CUBIC));print(n,round(time.time()-t,1),flush=True)
t=time.time()
if k=='gen':
    for w,h in((720,1280),(540,960)):
        c=ov.Core().compile_model(build('gen',h,w),'CPU');x=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA)[:,:,::-1].transpose(2,0,1)[None].astype(np.float32)/255
        save((c(x)[0][0]*255).round().astype(np.uint8).transpose(1,2,0)[:,:,::-1],f'gen{w}')
else:
    import torch;from spandrel import ModelLoader
    torch.set_num_threads(3);m=ModelLoader(device='cpu').load_from_file('dl/RealESRGAN_x2plus.pth').model.eval()
    x=torch.from_numpy(cv2.resize(im,(720,1280),interpolation=cv2.INTER_AREA)[:,:,::-1].copy()).permute(2,0,1)[None].float()/255;o=torch.zeros(1,3,2560,1440);T=320;P=16
    with torch.inference_mode():
        for a in range(0,1280,T):
            for b in range(0,720,T):
                y0,y1,x0,x1=max(a-P,0),min(a+T+P,1280),max(b-P,0),min(b+T+P,720);r=m(x[:,:,y0:y1,x0:x1]);e,f=min(a+T,1280),min(b+T,720)
                o[:,:,a*2:e*2,b*2:f*2]=r[:,:,(a-y0)*2:(e-y0)*2,(b-x0)*2:(f-x0)*2]
    save((o[0].clamp(0,1)*255).round().byte().permute(1,2,0).numpy()[:,:,::-1],'x2')
