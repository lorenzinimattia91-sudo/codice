import cv2,numpy as np
im=cv2.imread('cv8/08.png').astype(np.float32)/255;k=cv2.erode(cv2.imread('cv8/mask.png',0),np.ones((5,5)))
R=np.zeros_like(k);cv2.fillPoly(R,[np.array([(395,390),(620,390),(660,560),(600,500),(560,474),(500,474),(496,487),(466,487),(460,506),(425,560),(395,560)])],1)
L=cv2.GaussianBlur(im.max(2),(0,0),1.2);bad=cv2.dilate(((L>.30)&(R>0)).astype(np.uint8),np.ones((7,7)))&R
k[bad>0]=0;_,lb,st,_=cv2.connectedComponentsWithStats((k>127).astype(np.uint8));k[(lb!=1+st[1:,4].argmax())]=0
m=cv2.GaussianBlur(k,(0,0),2.2).astype(np.float32)[...,None]/255
yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32)
lum=im.mean(2,keepdims=True)
bg=np.clip((lum+(im-lum)*.75)*np.array([.86,.95,1.10],np.float32),0,1);w=(1-cv2.dilate(m[...,0],np.ones((13,13))))[...,None]+1e-3
bl=lambda s:cv2.GaussianBlur(bg*w,(0,0),s)/cv2.GaussianBlur(np.repeat(w,3,2),(0,0),s)
z=np.zeros((1920,1080),np.float32);cv2.rectangle(z,(270,370),(1080,800),1.,-1);z=cv2.GaussianBlur(z,(0,0),40)[...,None]
b2=bl(38);b2=b2.mean(2,keepdims=True)*np.array([.42,.55,.78],np.float32)
bg=(bl(5)*(1-z)+b2*z)**1.2*.66
sub=im+.4*(im-cv2.GaussianBlur(im,(0,0),1.4));sub=np.clip(sub,0,1);sub=np.where(sub>.75,.75+(sub-.75)*.75,sub)*np.array([.95,.99,1.03],np.float32)
o=bg*(1-m)+sub*m
gl=np.exp(-(((xx-560)/480)**2+((yy-420)/420)**2))[...,None]*np.array([.05,.13,.25],np.float32)
o=1-(1-np.clip(o,0,1))*(1-gl*(1-m))
g=np.clip((yy-820)/420,0,1)[...,None];g=g*g*(3-2*g);o=o*(1-.84*g)+np.array([.018,.02,.026],np.float32)*g
o*=1-.4*np.clip(np.hypot((xx-540)/760,(yy-620)/1150)-.55,0,1)[...,None]
o+=np.random.default_rng(1).normal(0,.004,o.shape[:2])[...,None]
S=1.14;M=np.float32([[S,0,540-S*545],[0,S,130]]) ;o=cv2.warpAffine(np.clip(o,0,1).astype(np.float32),M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
y=np.arange(1920,dtype=np.float32)[:,None,None];t=np.clip((y-150)/260,0,1);t=t*t*(3-2*t);u=1-np.clip((y-1500)/200,0,1);u=u*u*(3-2*u)
D=np.array([.022,.024,.032],np.float32);o=o*(t*u)+D*(1-t*u)
cv2.imwrite('cov/bg.png',(np.clip(o,0,1)*255).astype(np.uint8))
