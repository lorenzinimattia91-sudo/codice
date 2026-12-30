import json,difflib,re
R=1.22;OFF=16.02;TOTAL=59.8
W=[w for w in json.load(open("assets/cut.wav.json")) if w[1]>=16.1]
norm=lambda s:re.sub(r"\W","",s.lower())
txt=re.sub(r"\s+"," ",open("vo.txt").read()).strip()
for a,b in [("ottanta","80"),("novanta","90"),("cento","100"),("venti ","20 "),("venti.","20."),("dieci per 100","10%"),("dieci","10"),("soltanto due.","soltanto 2."),("otto euro","8 euro"),(" euro"," €")]: txt=txt.replace(a,b)
S=txt.split(" ")
w2=[[w[0].replace("euro","€"),(w[1]-OFF)/R,(w[2]-OFF)/R] for w in W]
key=lambda s: "€" if "€" in s else norm(s)
sm=difflib.SequenceMatcher(None,[key(x) for x in S],[key(w[0]) for w in w2],autojunk=False)
T=[None]*len(S)
for a,b,n in sm.get_matching_blocks():
    for i in range(n): T[a+i]=w2[b+i][1:]
print("non allineate:",[S[i] for i in range(len(S)) if T[i] is None])
i=0
while i<len(S):
    if T[i] is None:
        j=i
        while j<len(S) and T[j] is None: j+=1
        a=T[i-1][1] if i else 0.05; b=T[j][0] if j<len(S) else a+.4
        for k in range(i,j): T[k]=[a+(b-a)*(k-i)/(j-i),a+(b-a)*(k-i+1)/(j-i)]
        i=j
    else: i+=1
ch=[];cur=[]
for i,s in enumerate(S):
    cur.append([s,round(T[i][0],2)])
    nxt=S[i+1] if i+1<len(S) else ""
    if s[-1] in ".,?!:…" or (len(" ".join(c[0] for c in cur))>=15 and nxt[:1]!="€"): ch.append(cur);cur=[]
if cur: ch.append(cur)
print(" | ".join(" ".join(x[0] for x in c)+"@%.1f"%c[0][1] for c in ch))
open("index.html","w").write(open("template.html").read().replace("/*CAPS*/",json.dumps(ch,ensure_ascii=False)))
C="1.66 whoosh .5;5.43 whoosh .5;8.67 whoosh .5;14.43 whoosh .5;22.28 whoosh .5;29.18 whoosh .5;33.84 whoosh .5;41.25 whoosh .4;47.9 whoosh .5;51.67 whoosh .5;55.6 whoosh .5;0.05 impact .7;0.77 impact2 .6;2.2 counter .4;4.2 error .4;5.77 error .5;7.3 stamp .6;8.1 impact .5;9.2 riser .3;10.03 ding .5;11.5 pop .5;12.66 click .5;13.7 chime .4;15.56 ding .5;16.4 pop .5;17.0 pop .5;17.46 pop .5;18.16 impact .5;20.74 scribble .5;21.74 impact .7;21.8 ding .4;22.87 stamp .4;26.33 pop .5;26.88 pop .5;27.6 pop .5;30.66 stamp .6;31.95 pop .5;33.11 impact .5;35.1 pop .5;36.1 impact .8;37.15 counter .4;37.7 error .4;37.4 riser .4;38.75 impact .7;38.9 ding .6;40.0 error .4;41.46 ding .5;42.5 whoosh .4;42.69 pop .5;43.26 pop .5;45.6 notif .4;47.3 chime .5;49.8 impact .6;49.85 ding .6;53.0 pop .5;54.1 pop .5;55.65 impact .6;56.4 click .6;56.5 notif .4;58.2 dreamup .4;1.9 pop .5;2.4 clink .35;4.6 tick .3;6.05 whoosh .35;8.75 pop .4;10.5 whoosh .4;12.3 whoosh .4;14.76 thud .8;16.2 whoosh .4;18.0 clink .4;19.0 pop .4;22.0 clink .5;23.4 pop .4;24.5 clink .4;29.25 pop .4;30.75 scribble .4;32.6 pop .4;34.3 pop .5;36.2 clink .6;36.5 whoosh .35;39.7 pop .5;40.8 whoosh .4;41.46 thud .7;42.51 thud .9;44.15 whoosh .4;46.35 whoosh .4;48.4 stamp .5;49.3 pop .4;50.1 clink .5;51.9 stamp .5;52.6 whoosh .4;53.9 whoosh .4;55.95 pop .5"
json.dump(dict(total=TOTAL,svolta=38.7,cues=[dict(t=float(a),n=b,v=float(c)) for a,b,c in (x.split() for x in C.split(";"))]),open("sfx.json","w"))
