import cv2,numpy as np,subprocess
from multiprocessing import Pool
def f(a):
    p=subprocess.run(['ffmpeg','-v','error','-threads','1','-ss',str(a),'-t','30.1','-i','in.mp4','-vf','fps=15,scale=144:256','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    v=np.frombuffer(p,np.uint8).reshape(-1,256,144);o=[]
    for i in range(min(450,len(v)-1)):
        g=cv2.calcOpticalFlowFarneback(v[i],v[i+1],None,.5,3,13,2,5,1.1,0)
        g=g-np.median(g.reshape(-1,2),0)           # toglie il movimento di camera
        m=np.hypot(g[...,0],g[...,1])[40:225,15:130];o.append(np.sort(m.ravel())[-len(m.ravel())//5:].mean())
    return o
if __name__=='__main__':
    with Pool(2) as p:e=np.concatenate(p.map(f,[0,30,60,90,120,150]))
    np.save('en.npy',e);W=75;R=[]
    for i in range(130,min(len(e),187*15)-W,3):
        w=e[i:i+W];s=w.reshape(5,15).mean(1);R.append((s.mean()*.5+s.min()*.5,i/15,s))
    R.sort(key=lambda r:-r[0]);S=[]
    for r in R:
        if all(abs(r[1]-q[1])>3.5 for q in S):S.append(r)
        if len(S)==6:break
    for q in S:print(round(q[0],2),round(q[1],2),q[2].round(1))
    print('scartato 124.6',e[1870:1945].reshape(5,15).mean(1).round(1))
    open('top.txt','w').write(' '.join(f'{q[1]:.2f}' for q in S))
