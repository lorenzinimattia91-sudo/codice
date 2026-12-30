---
name: reel-studio
description: Punto di partenza UNICO per i Reel di Risparmia Facile Livorno (Mattia). Contiene il flusso di lavoro, le regole fisse dell'utente, la pipeline tecnica (voce Gemini, trascrizione, HyperFrames, mix, consegna) e la configurazione di ambiente e connettori da avere in una sessione nuova. Usala SEMPRE per primo quando l'utente chiede un Reel, un video, un copione, una voce fuori campo, modifiche a un Reel già fatto, oppure "come configuro / cosa installo".
---

# Reel Studio – Risparmia Facile Livorno

Parla in **italiano**, risposte brevi: l'utente lavora dal **telefono Android** e ha fretta.
Consegna sempre il video finito con `SendUserFile` (status `normal`). Dai tempi realistici e rispettali.

## 0. Setup di una sessione nuova (2 minuti)
Leggi `references/setup-connettori.md`: ambiente cloud `codice`, chiave Gemini come *network secret*,
pacchetti Python, ffmpeg, Chromium, HyperFrames. Verifica veloce:
`python3 -c "import faster_whisper, facexlib"`, `ffmpeg -version | head -1`, `node -v`.

## 1. Quale skill usare (questa è la regia, le altre sono gli attrezzi)
| Cosa | Skill / file |
|---|---|
| Scrivere il copione (storie, dolori, ganci, CTA) | `storytelling-negozio` + `reel-virali` |
| Stile e preferenze di Mattia (cosa ha approvato/bocciato) | `storytelling-negozio/references/stile-mattia.md` |
| Regia storytelling, regole apprese | `reels/presets/STORYTELLING.md` |
| Montaggio video con la faccia (grezzi) | `reel-editor` + `reels/presets/grezzi-parlati/STILE.md` |
| **Video senza faccia (grafiche + voce)**: format approvato, usa questo | `reel-virale` (tema `risparmia`) |
| Video senza faccia, stile precedente | `reels/presets/faceless-ai/STILE.md` + `hyperframes` |
| Clone/avatar | `ai-avatar` (a pagamento) o `avatar-local` (gratis, SadTalker) |
| **Format di montaggio predefinito** (motion, motion blur, un suono per movimento) | **`reel-virale`** + reference `reel-virale/references/reference-fatturato/` |
| Render HTML→video | `hyperframes`, `hyperframes-cli` |
| Ritocchi audio/video veloci | `ffmpeg-skill` |
| **Reel scuola di ballo Sabor Latino** (bachata, concetti tecnici) | `reel-ballo` (regole e pipeline sue, non quelle del negozio) |
Progetti modello: `reels/progetti/bollette_reali/` (faceless con bollette vere, ultimo approvato),
`reels/progetti/ads_feste/` (faccia, ADS), `reels/progetti/faccia_simone/`, `reels/progetti/storia_comparatore/`.

## 2. Flusso obbligatorio
0. **Format**: dal 30/12/2026 TUTTI i nuovi Reel usano il format `reel-virale` (guarda prima il suo reference
   `references/reference-fatturato/`), in aggiunta a tutte le regole qui sotto. Con la faccia: grafiche e motion
   attorno al volto, mai sopra. Se le regole sono in contrasto vincono quelle di questa skill.
1. **Copione scritto in chat** → approvazione. (Se l'utente manda un testo da ChatGPT, sistemalo nella
   struttura: Gancio → Scoperta 1 → open loop → Scoperta 2 → open loop → Scoperta 3 → svolta → offerte → CTA con urgenza.)
2. **Voce**: campioni brevi → approvazione. Se l'utente dice "stessa voce di prima" salta l'approvazione.
3. **Scene** descritte in chat → approvazione (salta se l'utente dice di procedere).
4. Montaggio → render → mux → controllo fotogrammi → `SendUserFile` → commit + push.
Quando l'utente chiede una correzione: **modifica SOLO quella parte**. Voce: rigenera solo la frase
(`scripts/sostituisci_frase.py`). Video: se cambia solo un overlay/sticker/sottotitolo, aggiungilo con ffmpeg
sul video finito invece di rifare il rendering (≈6 min). Se il rendering serve, dillo subito con i tempi.

## 3. Regole fisse dell'utente (non negoziabili)
- **Durata max 75 s** (meglio 60–75). Gancio forte nei primi 2 s; niente pause lunghe dopo il gancio, se no si scrolla.
- **Voce**: Gemini TTS `Algieba` (voce "Reel di ballo"), stile in `references/pipeline-tecnica.md`. Prezzi detti
  con **max 2 decimali** (0,154 → "0,15"); a schermo il prezzo preciso.
- Apertura col prezzo = gancio debole: promettere ("ti faccio vedere tre bollette vere…") e mostrare il caso peggiore per ultimo.
- Nome del negozio e indirizzo **solo in chiusura**; "Aspetta… prima ti faccio vedere le offerte" crea attesa.
- **Foto del negozio sempre alla fine** (`reels/progetti/bollette_reali/assets/negozio.jpg`, copiala nel progetto) + logo + indirizzo + WhatsApp.
- Dati negozio: Risparmia Facile, Via Garibaldi 86, Livorno, di fronte a Franza, accanto a Credipass; WhatsApp 329 418 8563.
- Offerte: dire se sono a **prezzo fisso** (non cambia) e mettere in evidenza quelle che scadono prima.
- Risparmio: calcolo prudente + disclaimer a schermo; mai "risparmio garantito"; non dire i consumi di partenza se l'utente non vuole.
- Suoni: presenti ma bassi (SFX 0.12, musica 0.14 nel mix); "blin/ding" sui momenti chiave.
- Video con la faccia: tagli sulle pause, 1,2x, mai testi sul volto, correzione colore/nitidezza/contrasto.
- Niente cappelli/effetti finti sulla faccia (bocciati: "si vede che è finto").

## 4. Regole di sicurezza e contenuto
- Chiavi API **mai** in chat, nel repo o negli zip: solo network secret dell'ambiente (o variabile `GEMINI_API_KEY` sul PC).
- Bollette vere: sfoca loghi operatore, nomi, POD/PDR, indirizzi, codici, numeri fattura, QR. I ritagli restano
  fuori dal repo (gitignore). Mai presentarle come clienti del negozio o "storia vera".
- Mai nominare o denigrare compagnie reali; mai inventare recensioni o testimonianze presentate come vere.
- Avatar e voce clonata solo dell'utente. Non fare login sui social. L'email dell'utente è privata.
- Il repo è pubblico: ricordalo se servono file sensibili. Output video in `reels/output/` (gitignore), mai committati.

## 5. Pipeline tecnica
Comandi pronti in `references/pipeline-tecnica.md`: TTS, taglio dell'istruzione letta, pause, atempo,
trascrizione, build HyperFrames, render in background, mix SFX, mux, contact sheet, sostituzione di una frase.
