"""python3 -B gemini_caption.py <video piccolo> : Gemini guarda il video e scrive le caption, per professionisti e per tutti"""
import sys,json,base64,urllib.request,concurrent.futures as c
v=base64.b64encode(open(sys.argv[1],"rb").read()).decode()
CHI={"PROFESSIONISTI":"ballerini esperti, insegnanti e professionisti di bachata sensual, bachazouk e zouk. Parla da collega a colleghi: autorevole, competente, lessico di settore usato con naturalezza, nessuna spiegazione da principianti, nessuna banalita'.",
"TUTTI":"chi balla o vorrebbe ballare, a qualsiasi livello. Parole semplici ed emotive, nessun tecnicismo, nessun tono da esperto."}
def f(k):
    p=f"""Sei un copywriter italiano che conosce bene il mondo della bachata sensual e dello zouk. Guarda il video: e' un Reel di Mattia Lorenzini (con Tonia), insegnante e direttore artistico, Livorno: "Bachazouk, tutorial in 25 sec, Sequenza 02".
Scrivi 3 caption Instagram in italiano, diverse tra loro. PUBBLICO: {CHI[k]}
Regole: cortissime (massimo 45 parole ciascuna, CTA compresa); NON descrivere ne' elencare i movimenti del video; la prima riga deve fermare lo scorrimento e creare curiosita'; una sola CTA finale, naturale; la parola bachazouk nelle prime due righe; nessun hashtag; massimo 2 emoji; niente frasi fatte da marketing ("la magia", "porta la tua danza al livello successivo", "scopri i segreti"), niente promesse o fatti inventati, niente rimproveri a chi legge. Deve suonare scritta da un maestro vero.
Rispondi solo con le 3 caption numerate."""
    b={"contents":[{"parts":[{"inlineData":{"mimeType":"video/mp4","data":v}},{"text":p}]}]}
    r=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-pro-latest:generateContent",json.dumps(b).encode(),{"x-goog-api-key":"proxy","Content-Type":"application/json"})
    try: return f"=== {k}\n"+json.load(urllib.request.urlopen(r,timeout=100))["candidates"][0]["content"]["parts"][-1]["text"]
    except urllib.error.HTTPError as e: return k+" ERR "+e.read().decode()[:300]
with c.ThreadPoolExecutor() as e:
    for t in e.map(f,CHI): print(t,"\n")
