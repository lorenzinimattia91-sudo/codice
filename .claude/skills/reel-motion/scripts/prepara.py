"""Allinea copione_schermo.txt (testo dei sottotitoli, numeri in cifre) alla voce e crea index.html da scene.html.
Uso (dalla cartella del progetto): python3 prepara.py   — [coda in secondi dopo la voce, default 1.0]"""
import json,difflib,re,sys,subprocess
CODA=float(sys.argv[1]) if len(sys.argv)>1 else 1.0
W=json.load(open("assets/voce.wav.json"))
dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","assets/voce.wav"],capture_output=True,text=True).stdout)
key=lambda s:"€" if "€" in s or s.lower().startswith("euro") else re.sub(r"\W","",s.lower())
S=open("copione_schermo.txt").read().split(); T=[None]*len(S)
for a,b,n in difflib.SequenceMatcher(None,[key(x) for x in S],[key(w[0]) for w in W],autojunk=False).get_matching_blocks():
    for i in range(n): T[a+i]=W[b+i][1:]
print("da controllare (tempo stimato):",[S[i] for i in range(len(S)) if T[i] is None])
i=0
while i<len(S):
    if T[i] is None:
        j=i
        while j<len(S) and T[j] is None: j+=1
        a=T[i-1][1] if i else .05; b=max(T[j][0] if j<len(S) else dur,a)
        for k in range(i,j): T[k]=[a+(b-a)*(k-i)/(j-i),a+(b-a)*(k-i+1)/(j-i)]
        i=j
    else: i+=1
ch=[];cur=[]
for i,s in enumerate(S):
    cur.append([s,round(T[i][0],2)]); nx=S[i+1] if i+1<len(S) else ""
    if s[-1] in ".,?!:;…" or (len(" ".join(c[0] for c in cur))>=15 and nx[:1]!="€"): ch.append(cur);cur=[]
if cur: ch.append(cur)
tot=round(dur+CODA,1)
open("index.html","w").write(open("scene.html").read().replace("/*CAPS*/",json.dumps(ch,ensure_ascii=False)).replace("/*TOTAL*/",str(tot)))
print("totale",tot,"s\n"+" | ".join(" ".join(x[0] for x in c)+"@%.1f"%c[0][1] for c in ch))
