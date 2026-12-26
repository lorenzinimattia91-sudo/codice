import cv2,numpy as np
im=cv2.imread('cov/m01.png').astype(np.float32)/255;m=cv2.GaussianBlur(cv2.imread('cov/mask.png',0),(0,0),2).astype(np.float32)[...,None]/255
H=np.zeros((1920,1080),np.float32);cv2.fillPoly(H,[np.array([(690,560),(700,330),(760,130),(900,20),(1080,20),(1080,640),(960,840),(840,800),(860,640),(800,570)])],1.);H=cv2.GaussianBlur(H,(0,0),40)[...,None]
yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32);lum=im.mean(2,keepdims=True)
bg=np.clip((lum+(im-lum)*.65)*np.array([.82,.95,1.12],np.float32),0,1);bg=cv2.GaussianBlur(bg,(0,0),2.5)**1.3*.55
s=im+.55*(im-cv2.GaussianBlur(im,(0,0),1.6));s=np.clip(s,0,1)
s=np.where(s>.62,.62+(s-.62)*.70,s)*np.array([.93,.985,1.04],np.float32)     # recupera le luci sulla pelle
hair=np.where(im>.55,.55+(im-.55)*.45,im)*np.array([.85,.97,1.12],np.float32)
o=bg*(1-H)+(hair*.95)*H;o=o*(1-m)+s*m
gl=np.exp(-(((xx-640)/500)**2+((yy-470)/480)**2))[...,None]*np.array([.04,.11,.21],np.float32);o=1-(1-np.clip(o,0,1))*(1-gl*(1-m))
S=1.1;M=np.float32([[S,0,540-S*590],[0,S,640-S*690]]);o=cv2.warpAffine(np.clip(o,0,1).astype(np.float32),M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
y=yy[...,None];f=lambda a,b:(lambda t:t*t*(3-2*t))(np.clip((y-a)/(b-a),0,1))
D=np.array([.022,.024,.032],np.float32);k=(1-.80*f(960,1290))*(1-f(1470,1640));o=o*k+D*(1-k)
o*=1-.4*np.clip(np.hypot((xx-560)/760,(yy-700)/1150)-.55,0,1)[...,None]
o+=np.random.default_rng(1).normal(0,.004,o.shape[:2])[...,None]
cv2.imwrite('cov/bg.png',(np.clip(o,0,1)*255).astype(np.uint8))
