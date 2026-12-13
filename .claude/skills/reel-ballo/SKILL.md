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
