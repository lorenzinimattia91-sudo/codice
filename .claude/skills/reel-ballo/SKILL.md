---
name: reel-ballo
description: Reel per la scuola di ballo Sabor Latino Dance Experience (bachata sensual, bachazouk, salsa) - video "da maestro" che spiega un concetto tecnico di ballo alternando gli spezzoni di ballo dell'utente, infografiche e animazioni generate, voce Gemini. Usala per "reel per la scuola di ballo", "video sulla connessione / tecnica / musicalità", "reel bachata", "spiega questo concetto di ballo".
---

# Reel di ballo — metodo approvato dall'utente (dicembre 2026)

Modello approvato ("È PERFETTO"): `reels/progetti/connessione_bachata/` → reel "LA CONNESSIONE".
Parla in italiano, risposte brevi (l'utente è da telefono), consegna con `SendUserFile` (render).
L'utente ha fretta: dai sempre un tempo di consegna realistico e aggiornalo.

## 1. Copione: voce da maestro, NON storytelling
- Tono: maestro esperto di bachata sensual / bachazouk, "guru illuminato": calmo, autorevole, tecnico.
  NON il racconto in seconda persona dei reel del negozio (STORYTELLING.md qui non vale).
- **Segui quello che scrive l'utente: sviluppalo, non modificarlo.** Tieni i suoi concetti, il suo ordine e le sue
  parole. Se l'utente manda il voice-over già scritto, usalo parola per parola.
- Lessico giusto: flusso dell'energia (prestata dal suolo, scorre nel corpo, passa dai punti di connessione:
  mani, braccia, busto, bacino), il partner accoglie e trasforma, dialogo e non imposizione, effetto fisarmonica
  (espandersi/raccogliersi, tensione/compressione), livelli basso/medio/alto per riempire la musica, musicalità
  (salire, scendere, sospendere, accelerare, rallentare). Il centro è il flusso dell'energia, non il cambio di peso.
- Durata: **90 s ideale, max 120 s**.

## 2. Voce: Gemini TTS (sempre)
- Script: `reels/progetti/connessione_bachata/voce_gemini.py` (modello `gemini-3.8-flash-tts`, voce **Charon**,
  chiave iniettata dal proxy: header `x-goog-api-key: dummy`).
- **Attenzione: Gemini legge ad alta voce anche le istruzioni di stile messe nel testo.** Dopo la generazione
  trascrivi e taglia tutto quello che c'è prima della prima parola del copione (o metti lo stile in
  `systemInstruction` e verifica con la trascrizione).
- Gemini ignora "parla più veloce": per stare nei tempi accorcia le pause e accelera leggermente:
  `ffmpeg -i voce.wav -af "silenceremove=stop_periods=-1:stop_duration=0.28:stop_threshold=-40dB,atempo=1.12"`
  (≈ 170 s → 105 s).
- Tempi parola per parola: `python3 .claude/skills/reel-editor/scripts/transcribe.py voce.wav --lang it --model base`
  (25 s di CPU). La trascrizione sbaglia le parole (baciata, fissarmonica…): usala SOLO per i tempi, i testi a schermo
  li prendi dal copione.

## 3. Montaggio (struttura che funziona)
- Spezzoni dell'utente in `reels/input/<progetto>/clipN.mp4` (9:16, 30 fps; spesso hanno già watermark in basso:
  testi nella parte alta, margin_v 330-700). Guardali con un foglio provini 1 fps e abbina ogni clip alla frase
  (mani sul busto → punti di connessione, discesa a terra → livelli, abbraccio stretto → partner/condizioni, giri e
  headroll → musicalità).
- **Alterna sempre**: clip di ballo (3-9 s, rallenty 0,6-0,9 se serve) ↔ infografica/animazione generata
  (2,5-7 s). Mai due schermate di solo testo: dove non c'è una clip ci va una grafica animata che SPIEGA il concetto.
- **Apertura**: tra il primo e il secondo spezzone (verso i 2 s) ci deve essere un'animazione/infografica di **2-2,5 s**
  (non di più),
  così chi scorre capisce subito che è un reel "spiegato" e non un semplice video di ballo.
- Passo A, base: `plan.py` → `reels/plans/<nome>.json` → `render_reel.py` (clip tagliate sui tempi della voce,
  titoli Bebas Neue + Playfair Italic, oro #FFC23B / rosso #E3262F / bianco, card su gradiente nero→vino #3A0508 o
  nero→bronzo #2A1A05, flash tra i blocchi, musica `promo-video/music/inspired-ambient-141686.mp3` a 0,14 con ducking).
  **Non usare `punch_in` sulle clip rallentate: ffmpeg si blocca** (zoompan + setpts).
- Passo B, grafiche: `gfx_v2/build.py` (HyperFrames, 1080x1920) genera una scena animata per ogni schermata da
  sostituire: grafica in alto (sagome stilizzate `fig()`, linee d'energia oro che si disegnano, anelli che
  pulsano, card che vengono barrate, equalizzatore, molla della fisarmonica, cerchi che si uniscono), la linea
  tratteggiata e poi le parole che entrano con blur. Testi auto-adattati alla larghezza. Render:
  `npx --yes hyperframes@0.10.17 render -o gfx.mp4` (~2 min per 40 s).
- Passo C, unione: `merge_v2.py` sovrappone ogni pezzo di `gfx.mp4` al reel base nei suoi intervalli
  (`overlay enable=between`), audio copiato: ~1 min. Così una modifica rifà solo le grafiche, non tutto.
- Grafiche "asciutte": poche parole chiave, non frasi lunghe. Se un concetto dura più di ~3 s, fai metà grafica e
  metà clip di ballo con sopra effetti (particelle d'oro che salgono, anelli) e 1-2 parole chiave.
- Clip dentro le grafiche HyperFrames: il `<video>` va a livello root (non dentro il div della scena, altrimenti lint
  `video_nested_in_timed_element`), gli effetti sopra vanno in un div timed separato. Non specchiare le clip
  (il watermark si legge al contrario).
- Per togliere una frase dal reel finito: taglia video e audio insieme (`cut_v3.sh`, select/aselect) nei silenzi
  trovati con `silencedetect` sulla voce pulita (`voce_final.wav`), poi ricontrolla trascrivendo il punto del taglio.
- Le modifiche dell'utente si fanno **sostituendo solo dove serve** (non rifare da zero): aggiungi una voce a
  CARDS in `build.py` e lo stesso intervallo in `merge_v2.py`, rirenderizza le grafiche e unisci.

## 4. Consegna
- Comprimi per Instagram (crf 23-24, maxrate 5-6M, ~40 MB), guarda il foglio provini (fps=1/4, tile 9x3) prima di
  mandare, poi `SendUserFile` e un riassunto breve di cosa c'è e cosa si può migliorare.
- Video, clip e render non vanno nel repo (.gitignore); committa script, piani, voce e copione sul ramo di lavoro.
- Chiusura: "Sabor Latino Dance Experience" + saborlatinolivorno.com (+ frase finale del copione).

## 5. Risultati del modello (reel "LA CONNESSIONE", 1:44, dati a 90 minuti dalla pubblicazione)
Pubblicato in collaborazione con mattia_y_tonia_bachata + altri 3 account; copertina = infografica del triangolo
SUOLO / MUSICA / PARTNER.
- 847 visualizzazioni (507 account), tempo medio di visione 15 s, 37 like, 2 commenti, 6 condivisioni,
  **16 salvataggi**, 3 nuovi follower. Provenienza: Feed 50%, Tab Reels 41%, Esplora 6%.
- Dopo 3,5 ore: **1.853 visualizzazioni (1.286 account), tempo medio 17 s, 75 like, 5 commenti, 12 condivisioni,
  26 salvataggi, 9 follower**. Collaborazione cresciuta (bachata_sensual_roma + altri 4). Instagram lo segnala come
  **"Questo reel ha un hook accattivante"**: le persone continuano a guardarlo oltre i primi 3 secondi.
- Dopo 5 ore (alle 02:10, crescita ancora lineare e senza fermarsi): **2.326 visualizzazioni (1.661 account), tempo medio
  19 s, 105 like, 6 commenti, 16 condivisioni, 36 salvataggi, 16 follower**. Valori rispetto ai reel simili, nell'ordine
  di importanza che Instagram dà alla copertura: percentuale di salti 52,8% (inferiore = bene), condivisioni 1,5%
  (superiore), "Mi piace" 5,8% (superiore), salvataggi 2,0% (superiore), repost 0,9% (superiore).
- Dopo 14 ore (10:45 del giorno dopo): **3.241 visualizzazioni (1.870 account, ~1,7 visualizzazioni a testa: lo
  riguardano), 143 like, 7 commenti, 21 condivisioni, 50 salvataggi, 17 follower**, tempo medio stabile a 19 s.
  Percentuale di salti scesa a **42,9%**; condivisioni 1,1%, like 5,6%, salvataggi 2,0%, repost 0,8%, tutti sopra la
  media. Circa 2.700 visualizzazioni (~85%) arrivano da **non follower**: la spinta verso i non follower è cresciuta
  fino a ~8-9 ore dalla pubblicazione (pubblicato alle 21) e poi si è stabilizzata (plateau notturno, normale).
- Dopo 17 ore (13:30): **seconda spinta confermata**. Dalla mattina la crescita è ripartita: 4.146 visualizzazioni,
  **3.097 account** (+1.200 in 3 ore), 175 like, 9 commenti, 22 condivisioni, 64 salvataggi, 20 follower.
  Percentuale di salti 55,5% (risale perché il pubblico è più freddo, ma resta sotto la media), condivisioni 1,8% (in salita).
  Lezione: con salvataggi e condivisioni alti il plateau notturno NON è la fine. Non ripubblicarlo né modificarlo.
- Dopo ~25 ore (22:24 del giorno dopo): **6.952 visualizzazioni, 5.471 account, tempo medio 17 s, 264 like,
  13 commenti, 34 condivisioni, 93 salvataggi, 24 follower**. La seconda spinta è durata tutto il giorno, in modo
  lineare (~300 visualizzazioni all'ora). Salti 59,0%, condivisioni 1,5%, like 4,6% e salvataggi 1,6%: tutti meglio
  della media. Solo i repost (0,6%) sono scesi sotto la media. Con il pubblico più ampio i tassi calano un po'
  e il tempo medio scende: è fisiologico.
- Giudizio dell'utente: "continua a girare da dio". **Il formato funziona: da rifare uguale.**
- Lezioni:
  - I salvataggi alti (~2% delle visualizzazioni) confermano che il contenuto "da maestro" che spiega viene
    conservato: tieni il tono tecnico e le infografiche che riassumono il concetto.
  - L'apertura (prima clip, poi un'animazione di 2,3 s entro il secondo 2, poi la seconda clip) è stata premiata
    da Instagram come hook: tienila sempre così. La curva cala comunque nei primi 3-5 s: per migliorare ancora,
    prima frase brevissima e grafica chiarissima nel primo fotogramma.
  - Un'infografica pulita funziona bene come copertina.
  - Pubblicare alle 21 ha funzionato: la spinta dura ~8-9 ore. Dopo il plateau rilancialo con storia + sticker,
    commento fissato con una domanda, e dopo 2-3 giorni un estratto corto (30-45 s) di un solo concetto.
  - Le collaborazioni con i ballerini delle clip portano Feed e Tab Reels.
- File: progetto `reels/progetti/connessione_bachata/` (copione.txt, voce_gemini.py, plan.py, gfx_v2/build.py,
  merge_v2.py, cut_v3.sh). Il video finale era `reels/output/connessione_bachata_v3.mp4`, non salvato nel repo.

## 6. Procedura rapida per il prossimo reel di ballo
1. Copione dell'utente (sviluppato, non modificato) → `copione.txt`.
2. `voce_gemini.py` → taglia le istruzioni lette per sbaglio → silenceremove + atempo → trascrizione base.
3. Foglio provini degli spezzoni → abbinamento clip ↔ frase → `plan.py` (base con render_reel, transizioni cut).
4. `gfx_v2/build.py`: una grafica per ogni momento senza clip + apertura di 2-2,5 s tra le prime due clip → render.
5. `merge_v2.py` → controllo del foglio provini → consegna compressa (~40 MB). Modifiche: solo dove servono.

## 7. Regole aggiunte con il Reel 2 ("Less is more · Intenzione · Presenza")

- **Consegna entro ~15 minuti** dal momento in cui l'utente manda testo + clip. 30-40 min è troppo.
  Come starci dentro:
  1. Voce Gemini subito (in parallelo: ricodifica clip senza audio + contact sheet delle clip).
  2. Taglio prefisso di stile + silenceremove/atempo 1.12 + transcribe in un solo comando.
  3. Riusa `reels/progetti/intenzione_bachata/hf/build.py` come template: cambia solo SCENES/testi
     e i `kind` grafici (eyes, less, question, bubble, intent, special, versus, audience, logo + quelli di connessione).
  4. Un solo `lint` + uno `snapshot` a 6-8 tempi, poi un solo render (≈6-10 min). Niente giri di revisione extra.
  Dare sempre all'utente una stima realistica e brevissima.
- **Scelta delle clip per concetto**: prima di assegnare le clip, fare un contact sheet di ogni clip
  (1 frame ogni ~1.5 s) e GUARDARLO. Assegna a ogni frase la porzione di clip che la rappresenta:
  pubblico/telefoni che filmano → "chi ti guarda / ego / telecamera"; giri e figure spettacolari →
  "numero di figure / wow che bello / tecnica"; abbraccio, mano sul busto, sguardo vicino →
  "persona davanti / intenzione / brividi / far sentire"; abbraccio finale → chiusura.
  Usa `data-media-start` per prendere solo il pezzo giusto della clip, anche riusando la stessa clip più volte.
- **Pipeline in un solo passaggio HyperFrames** (`hf/build.py` → `index.html`): clip `<video>` a root,
  grafiche, voce (`<audio id>` volume 1) e musica (0.12, fade-out) nella stessa composizione → `render -o reel.mp4`,
  poi solo compressione ffmpeg per IG. Niente merge/overlay separati: più veloce.
- `systemInstruction` con il modello TTS dà HTTP 400: lo stile va inline e poi si taglia l'audio.

### Risultati Reel 2 ("Per chi sto ballando?", 1:45, collab con bachata_sensual_roma + altri 4)
- ~4 h (pubblicato di giorno, non alle 21): 2.324 views (1.545 account), tempo medio 18 s, 104 like, 10 commenti,
  16 repost, 34 salvataggi, 6 follow. Salti 50,3% (inferiore alla media = bene), condivisioni 2,5%, like 5,7%,
  salvataggi 1,9%, repost 0,9%, commenti 0,5%: tutti sopra la media. Curva ancora in accelerazione a 3 h.
- Rispetto al Reel 1 alla stessa ora: views già pari a quelle del Reel 1 a 5 h, condivisioni e commenti più alti
  (tema emotivo/riflessivo "per chi balli" fa condividere e discutere), salti più bassi.
  Punto debole: follow più bassi (6 vs 9-16) → nei prossimi reel aggiungere una CTA esplicita al seguito
  (es. "Segui Sabor Latino per il prossimo concetto") prima del logo finale.
- Copertina: grafica "?" + "PER CHI STO BALLANDO?" (domanda diretta) — funziona come gancio.
- ~4,5 h: 2.946 views (2.196 account), 18 s, 125 like, 13 commenti, 24 repost, 39 salvataggi, 8 follow.
  Salti 47,7% (in calo = meglio), condivisioni 2,3%, like 5,3%, salvataggi 1,7%, repost 1,0%, commenti 0,6%.
  Badge "Questo reel ha un hook accattivante". ~+27% di views rispetto al Reel 1 alla stessa ora.
  Leggero rallentamento della pendenza dopo ~3 h (normale nel pomeriggio, attesa ripresa serale).
- ~6,5 h (19:00): 4.608 views (3.547 account), 18 s, 195 like, 17 commenti, 30 repost, 48 salvataggi, 12 follow.
  86,5% non follower. Età: 25-34 34%, 35-44 29%, 45-54 18%, 18-24 9%, 55-64 9%. Italia 95%.
  Accelerazione serale: +1.660 views in 2 h (~830/h, prima ~620/h). Già sopra il Reel 1 a 17 h (4.146).
  Pubblico target = adulti 25-54: tono "maestro", temi emotivi/relazionali funzionano; niente linguaggio da teen.
- ~12,5 h (01:25): 10.526 views (8.828 account), 17 s, 401 like, 24 commenti, 64 repost, 105 salvataggi, 28 follow.
  Salti 54,1%, condivisioni 1,7%, like 4,6%, salvataggi 1,2%, repost 0,7%: tutti ancora sopra media.
  Superato il Reel 1 (6.952 a 25 h) in metà tempo; curva ancora quasi lineare (~1.000 views/h la sera), nessun plateau.
  Le % calano mentre il pubblico si allarga ai non follower: normale, conta che restino "superiori".
  Lezione: temi emotivi/identitari ("per chi balli?") + copertina-domanda > tema tecnico puro per reach e like.
- ~22 h (10:45 giorno dopo): 13.562 views (11.306 account), 18 s, 527 like, 29 commenti, 83 repost, 130 salvataggi, 48 follow.
  Salti 51,9% (migliorati di notte), condivisioni 1,6%, like 4,7%, salvataggi 1,2%, repost 0,7%: tutti sopra media.
  Plateau notturno dopo ~12-13 h, poi ripresa lenta al mattino (come Reel 1). Follow quasi raddoppiati di notte (28→48):
  i follow arrivano in ritardo, dopo che la gente rivede/visita il profilo. Reel 2 ≈ 2x il Reel 1 su tutte le metriche.

- Reel 2 a ~10 giorni: >35k views, >1.300 like, ~400 condivisioni, ~150 follow; continua a ricevere like e condivisioni.

### Reel 1 di lungo periodo (~38 h, mentre girava il Reel 2)
- 10.075 views (7.785 account), 17 s, 363 like, 14 commenti, 52 repost, 130 salvataggi, 41 follow.
  Da 6.952 a 25 h → 10.075: il Reel 2 ha trascinato il Reel 1 (chi visita il profilo guarda anche l'altro).
- Confronto per tipo di contenuto: Reel 1 TECNICO = più salvataggi in proporzione (1,3% vs 1,0%) e follow/view
  leggermente più alti (0,41% vs 0,35%); Reel 2 EMOTIVO = più reach, like, commenti, repost.
  Strategia: alternare reel emotivi (reach) e tecnici (salvataggi/autorevolezza), pubblicandoli a pochi giorni
  di distanza così si spingono a vicenda.
- Reel 2 a ~25 h (14:05): 15.218 views (12.426 account), 18 s, 589 like, 30 commenti, 88 repost, 142 salvataggi, 56 follow.
  Ripresa diurna ~500 views/h dopo il plateau notturno. % stabili (salti 52%, cond. 1,6%, like 4,7%, salv. 1,1%).
  A 25 h: Reel 2 = 2,2x Reel 1 (6.952). Follow/view in salita: 0,45%.
- Reel 2 a ~28 h (17:05): 16.507 views (13.598 account), 18 s, 631 like, 32 commenti, 93 repost, 152 salvataggi, 59 follow.
  ~430 views/h (leggero rallentamento, fisiologico al 2° giorno). % invariate, tutte sopra media.
- Reel 2 a ~48 h (19 dic 13:30): 21.190 views (17.267 account), tempo medio 19 s (salito), 817 like, 39 commenti,
  121 repost, 190 salvataggi, 78 follow. Non follower ~18 mila views. Curva in appiattimento dal 2° giorno sera.
  Bilancio: Reel 2 ≈ 2x Reel 1 a 48 h (Reel 1 ~10k). Benchmark per i prossimi: obiettivo >20k views e >75 follow in 48 h.

## 8. Lezioni dal Reel 3 ("Identità artistica")
- **Mai incollare pezzi di voce senza verificarne il volume**: l'inizio era MUTO (concat sbagliato) e il reel
  "sembra muto, la gente scrolla". Dopo ogni montaggio voce: `ffmpeg -i voce.wav -t 3 -af volumedetect -f null -`.
  Meglio: rigenerare TUTTO il testo in una sola chiamata e tagliare solo il prefisso di stile.
- **Il tono di Charon varia tra una generazione e l'altra.** Riferimento approvato = Reel 2, F0 mediana ≈ 90 Hz.
  Il Reel 3 v1 era a 104 Hz ("non profonda come le altre"). Misura con librosa.pyin (fmin 60, fmax 250) e
  scegli/genera la take più vicina a 90 Hz (fai 2 take in parallelo). Il pitch-shift è l'ultima risorsa.
- Per cambiare la voce senza rifare il montaggio: allinea parola per parola vecchia→nuova (difflib sulle parole
  trascritte) → `hf/timemap.json`, e in build.py rimappa tutti i tempi con `M(t)` (vedi identita_bachata/hf/build.py).
- **Copertina: SOLO GRAFICA, niente foto** (stile Reel 1-2): sfondo rosso scuro radiale, simbolo oro grande e
  CHIARO a colpo d'occhio (l'impronta digitale non si capiva), riga in corsivo "Tu che balli bachata:" + domanda
  in Inter Black oro, sottolineatura, pulsante "GUARDA IL REEL". Script: identita_bachata/copertina.py.
- Clip da Google Drive: `pip install gdown; gdown --folder <url>` (cartella condivisa con link).
  Poi `prep.py` ritaglia solo i pezzi usati (velocità, zoom in/out/punch, flash agli stacchi in build.py).

### Risultati Reel 3 ("Identità artistica", 1:27, collab bachata_loverssss_official + altri 4 — NON bachata_sensual_roma)
- ~1 h (pubblicato ~21:35): 775 views (348 account), tempo medio 12 s (vs 17-19), 18 like, 12 commenti, 6 repost,
  6 salvataggi, 0 follow. Salti 46,9% (migliore di sempre), condivisioni 2,4%, salvataggi 1,4%, repost 1,4%,
  commenti 2,9% (altissimi, effetto domanda in caption), like 4,3% (unica "inferiore"). Badge "hook accattivante".
  Curva sopra la media del profilo. Ansia dell'utente alla prima ora: confrontare sempre alla STESSA ora
  (Reel 1 a 90 min: 847) e guardare le %, non i numeri assoluti.
  Tema "critico" (non copiare) = meno like, molti più commenti.
- ~1,5 h (23:08): 1.003 views (468 account), 27 like, 13 commenti, 11 repost, 8 salvataggi, 0 follow, 12 s.
  TUTTE le % sopra media (like salito a 4,8% "superiore", condivisioni 3,2%, repost 2,0%). Curva ~2x la media profilo.
