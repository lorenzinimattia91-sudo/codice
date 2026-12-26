import cv2,numpy as np
G=lambda a,s:cv2.GaussianBlur(a,(0,0),s*2)
im=cv2.imread('cov/u_gen720.png').astype(np.float32)/255
m=G(cv2.resize(cv2.imread('cov/mask.png',0),(2160,3840),interpolation=cv2.INTER_CUBIC),1.6).astype(np.float32)[...,None]/255
H=np.zeros((3840,2160),np.float32);cv2.fillPoly(H,[2*np.array([(690,560),(700,330),(760,130),(900,20),(1080,20),(1080,640),(960,840),(840,800),(860,640),(800,570)])],1.);H=G(H,40)[...,None]
yy,xx=np.mgrid[0:3840,0:2160].astype(np.float32)/2
im=np.clip(im+.16*(im-cv2.resize(cv2.GaussianBlur(cv2.resize(im,(540,960),interpolation=cv2.INTER_AREA),(0,0),12),(2160,3840))),0,1)   # contrasto locale
lum=im.mean(2,keepdims=True)
bg=np.clip((lum+(im-lum)*.65)*np.array([.82,.95,1.12],np.float32),0,1);bg=G(bg,2.5)**1.3*.55
s=np.clip(im+.45*(im-G(im,1.0)),0,1);s=np.where(s>.62,.62+(s-.62)*.70,s)*np.array([.93,.985,1.04],np.float32)
hair=np.clip(im+.5*(im-G(im,1.4)),0,1);hair=np.where(hair>.55,.55+(hair-.55)*.45,hair)*np.array([.85,.97,1.12],np.float32)
o=bg*(1-H)+(hair*1.0)*H;o=o*(1-m)+s*m
gl=np.exp(-(((xx-640)/500)**2+((yy-470)/480)**2))[...,None]*np.array([.03,.09,.17],np.float32);o=1-(1-np.clip(o,0,1))*(1-gl*(1-m))
S=1.1;M=np.float32([[S,0,1080-S*1180],[0,S,1280-S*1380]]);o=cv2.warpAffine(np.clip(o,0,1).astype(np.float32),M,(2160,3840),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
y=yy[...,None];f=lambda a,b:(lambda t:t*t*(3-2*t))(np.clip((y-a)/(b-a),0,1))
D=np.array([.022,.024,.032],np.float32);k=(1-.80*f(960,1290))*(1-f(1470,1640));o=o*k+D*(1-k)
o*=1-.4*np.clip(np.hypot((xx-560)/760,(yy-700)/1150)-.55,0,1)[...,None]
o+=np.random.default_rng(1).normal(0,.004,o.shape[:2])[...,None]
cv2.imwrite('cov/bg4k.png',(np.clip(o,0,1)*255).round().astype(np.uint8))
