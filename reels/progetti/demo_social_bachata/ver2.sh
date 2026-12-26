until grep -q FINITO hq2.log || ! pgrep -f 'bash hq.sh' >/dev/null; do sleep 1; done; cat hq2.log; date
V=HQ2.mp4; ffprobe -v error -show_entries stream=codec_type,width,height,nb_frames,duration,bit_rate,start_time -show_entries format=duration,size -of csv=p=0 $V
ffmpeg -v error -y -threads 1 -t 6.6 -i $V -vf "fps=4,scale=150:266,tile=13x2" -frames:v 1 v0.jpg &
ffmpeg -v error -y -threads 1 -ss 109.3 -i $V -vf "fps=2.7,scale=150:266,tile=13x2" -frames:v 1 v1.jpg &
for t in 110.3 111.9 112.8 114.2; do ffmpeg -v error -y -ss $t -i $V -frames:v 1 -vf scale=540:-1 w$t.png; done
ffmpeg -v error -y -i w110.3.png -i w111.9.png -i w112.8.png -i w114.2.png -filter_complex hstack=4 W.png
ffmpeg -v info -ss 49.996 -i $V -ss 52.896 -i hq.mp4 -lavfi "[0:v]trim=end_frame=60,setpts=N/30/TB[a];[1:v]trim=end_frame=60,setpts=N/30/TB[b];[a][b]ssim" -an -f null - 2>&1 | grep -o 'All:[0-9.]*' &
python3 - <<'P'
import subprocess,numpy as np
def a(f,s,d):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-t',str(d),'-i',f,'-vn','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
def v(f,s):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-threads','1','-ss',f'{s-.004:.4f}','-i',f,'-frames:v','1','-vf','scale=180:320','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout,np.uint8).astype(float)
B=8.43333-5.53333;C=138.76667-110.06667
for n,r,o in(('hook',2,178.73333),('corpo inizio',10,B),('corpo meta',60,B),('corpo fine',108,B),('chiusura',112,C)):
    x=a('HQ2.mp4',r,1.5);y=a('hq.mp4',r+o-.1,1.7);k=np.correlate(y,x,'valid').argmax()/16000-.1
    q=[(np.corrcoef(v('HQ2.mp4',r),v('hq.mp4',r+o+d/30))[0,1],d) for d in(-2,-1,0,1,2)]
    print(n,'audio ms',round(k*1000,1),'video frame',max(q)[1],round(max(q)[0],4))
P
wait; echo VERIFICATO
