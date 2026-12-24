"""Jingle Bells (pubblico dominio) in bachata: MIDI -> fluidsynth + guira/effetti sintetici.
BPM 128.571 -> 1 beat = 14 fotogrammi a 30fps. 24 battute = 44.8 s. Uso: musica.py CARTELLA_OUT"""
import sys,subprocess,random,wave
import numpy as np, mido
out=sys.argv[1]; random.seed(4); rng=np.random.default_rng(4)
SR=48000; B=14/30; T=480; BPM=60/B
SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'; K=2  # Re maggiore
PROG={'lead':25,'lead2':24,'arp':24,'bass':33,'bell':9,'pad':48}
ev={k:[] for k in list(PROG)+['perc']}
def n(tr,beat,p,dur,v,h=.012):
    b=max(0,beat+random.gauss(0,h) if h else beat); ev[tr].append((b,p if tr=='perc' else p+K,dur,int(max(1,min(127,v+random.gauss(0,4))))))
C=[60,64,67];F=[60,65,69];G=[59,62,67];Am=[57,60,64];D7=[60,62,66]
root={0:48,1:41,2:43,3:45,4:38}
ch=[C,F,G,Am,D7]
def arp(b0,c,v=74):            # segunda/requinto: arpeggio di bachata in ottavi
    a,b,d=ch[c]
    for i,p in enumerate([a,b,d,a+12,d,b,d,b]): n('arp',b0+i*.5,p,.6,v+(10 if i in(0,3,6) else 0))
def bass(b0,c,v=100):
    r=root[c]-12+ (12 if root[c]<40 else 0)
    n('bass',b0,r,1.3,v);n('bass',b0+1.5,r+7,.45,v-14);n('bass',b0+2,r,.9,v-4);n('bass',b0+3,r+7,.9,v)
def drums(b0,full=True,fill=False):
    for i in range(8):          # martillo bongo + colpo grave sul 4
        if i==6: n('perc',b0+3,61,.3,118)
        else: n('perc',b0+i*.5,60,.2,92 if i%2==0 else 58)
    n('perc',b0+3.5,61,.2,80)
    if full:
        n('perc',b0,36,.3,98,0);n('perc',b0+2,36,.3,84,0);n('perc',b0+3,39,.2,66,0)
    if fill:
        for i in range(8): n('perc',b0+2+i*.25,60 if i%2 else 61,.2,80+i*5)
def mel(b0,notes,orn=True):
    t=b0
    for p,d in notes:
        if p:
            n('lead',t,p,d*.95,112); th={60:55,62:57,64:60,65:62,67:64}[p]
            n('lead2',t,th,d*.9,82); n('bell',t,p+12,d,70)
            if orn and d>=2:     # rispostina tipica del requinto
                for i,q in enumerate([p+0,p+3 if p in(64,) else p+2,p]): n('lead',t+d-1+i*.25,q+12 if p==60 else q,.3,84)
        t+=d
E,FF,GG,CC,DD=64,65,67,60,62
A1=[(E,1),(E,1),(E,2),(E,1),(E,1),(E,2),(E,1),(GG,1),(CC,1.5),(DD,.5),(E,4),
    (FF,1),(FF,1),(FF,1.5),(FF,.5),(FF,1),(E,1),(E,1.5),(E,.5)]
half=A1+[(E,1),(DD,1),(DD,1),(E,1),(DD,2),(GG,2)]; full=A1+[(GG,1),(GG,1),(FF,1),(DD,1),(CC,4)]
hc=[0,0,0,0,1,0,4,2]; fc=[0,0,0,0,1,0,2,0]
# intro 2 battute: carillon + chitarra, domanda
for i,p in enumerate([E,E,E,None,E,E,E,None]):
    if p: n('bell',i,p+12,1.5,100,0); n('lead',i,p,.9,80)
arp(0,3,70);arp(4,1,72);n('bass',0,45-12,3.8,85);n('bass',4,41-12,3.5,85)
def chorus(b0,m,cs):
    mel(b0,m)
    for i,c in enumerate(cs):
        arp(b0+4*i,c);bass(b0+4*i,c);drums(b0+4*i,True,i in(3,7))
        for p in ch[c]: n('pad',b0+4*i,p,4,48,0)
chorus(8,half,hc)
# break 4 battute: solo chitarra emotiva, rallentatore
for i,(c,line) in enumerate([(3,[(69,1.5),(67,.5),(64,2)]),(1,[(65,1.5),(64,.5),(60,2)]),(0,[(64,1.5),(62,.5),(60,1),(64,1)]),(2,[(62,1),(64,1),(65,1),(67,1)])]):
    b=40+4*i; arp(b,c,70); n('bass',b,root[c]-(12 if root[c]>40 else 0),3.8,88)
    for p in ch[c]: n('pad',b,p,4,66,0)
    t=b
    for p,d in line: n('lead',t,p,d,96); n('bell',t,p+12,d,48); t+=d
    if i>=2:
        for j in range(8): n('perc',b+j*.5,60,.2,50+j*3+(i-2)*22)
for j in range(8): n('perc',54+j*.25,61 if j%2==0 else 60,.2,80+j*5)
chorus(56,full,fc)
arp(88,2,70);drums(88,True,True);bass(88,2,96)
for i,p in enumerate([67,67,69,71]): n('lead',88+i,p,.9,104);n('bell',88+i,p+12,1,72)
for p in [48,55,60,64,67,72]: n('arp',92+(p-48)*.006,p,4,100,0);n('pad',92,p,3,56,0)
n('bass',92,36,4,105,0);n('bell',92,84,4,95,0);n('perc',92,36,.4,115,0);n('lead',92,72,4,110,0)
def render(name,keys):
    m=mido.MidiFile(ticks_per_beat=T)
    for i,k in enumerate(keys):
        c=9 if k=='perc' else i; t=mido.MidiTrack();m.tracks.append(t)
        if i==0:t.append(mido.MetaMessage('set_tempo',tempo=int(round(B*1e6))))
        if k!='perc':t.append(mido.Message('program_change',channel=c,program=PROG[k]))
        L=[]
        for b,p,d,v in ev[k]: L+= [(int(b*T),1,p,v),(int((b+d)*T),0,p,0)]
        L.sort();last=0
        for a,on,p,v in L: t.append(mido.Message('note_on' if on else 'note_off',channel=c,note=p,velocity=v,time=a-last));last=a
    m.save(f'{out}/{name}.mid')
    subprocess.run(['fluidsynth','-ni','-g','0.7','-r',str(SR),'-R','1','-C','0','-F',f'{out}/{name}.wav',SF,f'{out}/{name}.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    w=wave.open(f'{out}/{name}.wav');x=np.frombuffer(w.readframes(-1),np.int16).reshape(-1,2)/32768.
    y=np.zeros((N,2));k=min(N,len(x));y[:k]=x[:k];r=np.sqrt((y[abs(y).max(1)>.005]**2).mean());return y/r*.1
N=int(96*B*SR)
def noise(d):return rng.standard_normal(int(d*SR))
def filt(x,lo,hi):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);g=1/(1+(lo/np.maximum(f,1))**6)/(1+(f/hi)**6);return np.fft.irfft(X*g,len(x))
fx=np.zeros((N,2))
def add(x,t,g,pan=0):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    k=min(len(x),N-i)
    if k>0: fx[i:i+k,0]+=x[:k]*g*(1-pan*.5);fx[i:i+k,1]+=x[:k]*g*(1+pan*.5)
def gu(d,a):t=np.arange(int(d*SR))/SR;return filt(noise(d),5200,13000)*np.exp(-t/(d*.35))*np.minimum(1,t/.004)*a
for b in list(range(8,40))+list(range(56,92)):   # guira: chh-cha-cha
    add(gu(.16,1),b*B,.10,.4);add(gu(.05,1),(b+.5)*B,.06,.4);add(gu(.05,1),(b+.75)*B,.05,.4)
def sleigh():
    t=np.arange(int(.25*SR))/SR;return sum(np.sin(2*np.pi*f*t+rng.random()*6)*np.exp(-t/(.05+.03*rng.random())) for f in rng.uniform(5200,10500,14))/14
for b in range(0,92): add(sleigh(),b*B,.10 if b<8 or b%2 else .06,-.4)
def boom():t=np.arange(int(1.3*SR))/SR;return np.sin(2*np.pi*(42*t+9*(1-np.exp(-t*14))))*np.exp(-t*3.2)+filt(noise(1.3),60,3500)*np.exp(-t*9)*.35
for b in (8,56,72): add(boom(),b*B,.42)
def whoosh(d):t=np.linspace(0,1,int(d*SR));return filt(noise(d),700,7000)*np.sin(np.pi*t**1.6)**2
for b in (5,12,20,28,36,64,80,88): add(whoosh(.45),b*B-.3,.09,rng.choice([-.6,.6]))
def riser(d):t=np.linspace(0,1,int(d*SR));return filt(noise(d),1500,9000)*t**2.5
add(riser(3*B),5*B,.10);add(riser(4*B),52*B,.13)
mix=render('gtr',['lead','lead2'])*1.0+render('arp',['arp'])*.55+render('bass',['bass'])*.8+render('perc',['perc'])*.62+render('bell',['bell'])*.3+render('pad',['pad'])*.28+fx*.9
mix=np.tanh(mix*1.6); mix/=abs(mix).max()/.9
f=int(.5*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]
w=wave.open(f'{out}/musica_raw.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{out}/musica_raw.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000',f'{out}/musica.wav'],check=True)
