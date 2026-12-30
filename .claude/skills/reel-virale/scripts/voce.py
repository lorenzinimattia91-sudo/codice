"""Voce pronta per il montaggio. Uso (dalla cartella del progetto):
 python3 voce.py grezza.wav [atempo=1.2]   -> assets/voce.wav + assets/voce.wav.json
Toglie da sola l'istruzione di stile che Gemini legge ad alta voce, stringe le pause, velocizza, livella e trascrive.
Confronta la trascrizione stampata col copione: le parole diverse possono essere pronunce sbagliate."""
import sys,subprocess,json,re,numpy as np
from faster_whisper import WhisperModel
raw=sys.argv[1]; at=sys.argv[2] if len(sys.argv)>2 else "1.2"
M=WhisperModel("small",compute_type="int8"); n=lambda s:re.sub(r"\W","",s.lower())
def load(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout,np.float32)
def words(x): return [(w.word.strip(),round(float(w.start),2),round(float(w.end),2)) for s in M.transcribe(x,language="it",word_timestamps=True)[0] for w in s.words]
x=load(raw); W=words(x); C=[n(p) for p in open("copione.txt").read().split() if n(p)][:6]
best=max(range(len(W)),key=lambda i:sum(n(W[i+k][0])==C[k] for k in range(len(C)) if i+k<len(W)))
ok=sum(n(W[best+k][0])==C[k] for k in range(len(C)) if best+k<len(W))
if ok<3: sys.exit("Non trovo l'inizio del copione nella voce: "+" ".join(w[0] for w in W[:60]))
t=W[best][1]; h=160; e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); q=e<e.max()*.03
s=max(t-.05,0); run=0
for j in range(min(int((t+.15)*100),len(q)-1),max(int((t-1)*100),0),-1):
    run=run+1 if q[j] else 0
    if run>=10: s=(j+run)/100-.03; break
subprocess.run(["ffmpeg","-y","-v","error","-ss",str(max(s,0)),"-i",raw,"-af",f"silenceremove=stop_periods=-1:stop_duration=0.24:stop_threshold=-38dB,highpass=f=70,atempo={at},loudnorm=I=-15:TP=-1.5","-ar","48000","assets/voce.wav"],check=True)
x=load("assets/voce.wav"); W=words(x); json.dump(W,open("assets/voce.wav.json","w"),ensure_ascii=False)
print("durata",round(len(x)/16000,1),"s"); print(" ".join(w[0] for w in W))
