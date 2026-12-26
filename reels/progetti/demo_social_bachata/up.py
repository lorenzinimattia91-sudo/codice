"""up.py out.mp4 fade_in fade_out s0:n0,s1:n1,...  (fotogrammi sorgente; piu' segmenti = dissolvenza di 4 f. fra loro)"""
import sys,cv2,subprocess,numpy as np,openvino as ov,threading,time
from ovm import build
out,fi,fo,segs=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),[tuple(map(int,s.split(':'))) for s in sys.argv[4].split(',')]
w,h=324,576;W,H=1080,1920
c=ov.Core().compile_model(build('ani',h,w),'CPU',{'INFERENCE_PRECISION_HINT':'bf16','PERFORMANCE_HINT':'THROUGHPUT'})
q=ov.AsyncInferQueue(c,c.get_property('OPTIMAL_NUMBER_OF_INFER_REQUESTS'));res={};ev=threading.Condition()
def post(o,src):
    a=(o[0]*255).astype(np.uint8).transpose(1,2,0)[:,:,::-1]
    a=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA);b=cv2.resize(src,(W,H),interpolation=cv2.INTER_CUBIC)
    a=cv2.addWeighted(a,.8,b,.2,0);return cv2.addWeighted(a,1.35,cv2.GaussianBlur(a,(0,0),1.6),-.35,0)
def cb(r,u):
    i,src=u;v=post(r.get_output_tensor(0).data,src)
    with ev:res[i]=v;ev.notify_all()
q.set_callback(cb)
X=4;N=sum(n for _,n in segs)
def frames():
    g=0
    for si,(s,n) in enumerate(segs):
        e=X if si<len(segs)-1 else 0     # coda per la dissolvenza
        p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{s/30-.004:.4f}','-i','in.mp4','-frames:v',str(n+e),'-an','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
        for k in range(n+e):yield g+k,si,k,np.frombuffer(p.stdout.read(720*1280*3),np.uint8).reshape(1280,720,3)
        p.stdout.close();p.wait();g+=n+e
tot=N+X*(len(segs)-1)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-maxrate','14M','-bufsize','28M','-bf','2','-g','60','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-video_track_timescale','15360',out],stdin=subprocess.PIPE)
def get(i):
    with ev:
        while i not in res:ev.wait()
        return res.pop(i)
def writer():
    i=0;t=0;tail=[];t0=time.time()
    for si,(s,n) in enumerate(segs):
        e=X if si<len(segs)-1 else 0;nt=[]
        for k in range(n+e):
            f=get(i);i+=1
            if k>=n:nt.append(f);continue
            if k<len(tail):a=(k+1)/(X+1);f=cv2.addWeighted(f,a,tail[k],1-a,0)
            g=1.
            if fi and t<fi:g=(t+1)/fi
            if fo and t>=N-fo:g=min(g,(N-1-t)/fo)
            if g<1:f=cv2.convertScaleAbs(f,alpha=g)
            enc.stdin.write(f.tobytes());t+=1
            if t%150==0:print(t,N,round(t/(time.time()-t0),2),'fps',flush=True)
        tail=nt
th=threading.Thread(target=writer);th.start()
for i,si,k,f in frames():
    while len(res)>40:time.sleep(.02)
    x=cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA)[:,:,::-1].transpose(2,0,1)[None].astype(np.float32)/255
    q.start_async(x,(i,f))
q.wait_all();th.join();enc.stdin.close();enc.wait();print('done')
