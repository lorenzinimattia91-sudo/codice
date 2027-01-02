---
name: reel-tutorial-ballo
description: Video tutorial di ballo da un video grezzo dell'utente (bachata sensual, bachazouk, salsa) - conteggio 1-8 a schermo sincronizzato col movimento, nomi dei movimenti, slow motion e zoom, correzione immagine, titolo animato e chiusura like/condividi/seguimi. Usala per "tutorial di ballo", "video tutorial bachata", "tutorial in 20 secondi", "mettici il conteggio".
---

# Tutorial di ballo: format approvato ("Ora è perfetto", dicembre 2026)

Modello: `reels/progetti/tutorial_bachata_20s/build.py`. Per i Reel "da maestro" con voce e concetti usa invece `reel-ballo`.
Italiano, risposte brevi, consegna in pochi minuti. Niente domande: scegli tu e correggi dopo.

## Cosa contiene sempre
- 1080x1920, 30 fps, **senza audio** (la canzone la mette l'utente). Circa 20 s di ballo + 4 s di chiusura.
- **Titolo**: "BACHATA SENSUAL / TUTORIAL IN 20 SEC" entra animato e grande, "tutorial" verde neon; dopo ~1,2 s si
  rimpicciolisce e resta piccolo in basso a sinistra. Non deve coprire i ballerini.
- **Conteggio 1-8** in colonna a sinistra, numero attivo in un cerchio oro.
- **Nomi dei movimenti in alto**, in inglese (Down & Bouncing Hips, Arm Behind the Neck, Cambré, Head Roll, Side Wave,
  Double Turn & Basic); "Caricamento" resta in italiano. Sotto, una frase brevissima di tecnica o guida.
- **Slow motion + zoom** nei momenti salienti (0,55x con flusso ottico), scritta SLOW, cerchio oro sul punto di guida
  (mano, bacino), frecce verdi sui down. Non saltare il down iniziale.
- Inquadratura che segue la coppia, piedi e teste sempre visibili; luce, contrasto, colore, nitidezza e upscale.
- **Chiusura animata**: Metti like, Condividi, foto + nome, Seguimi, "per altri contenuti".

## Conteggio: la parte che conta di più
**Si sincronizza col MOVIMENTO, non con la voce.** Spiegando, l'utente rallenta, accelera e salta numeri
("5 6 7 e" = 8): la voce serve solo a capire l'andamento.
1. Fogli provini a 8 fps con i secondi: `scripts/foglio.sh src.mp4 <inizio> <durata> out.jpg`. GUARDALI tutti.
2. Trova l'inizio di ogni movimento e dividi in mezze frasi: ogni figura occupa 1-4 oppure 5-8.
3. Dentro la mezza frase metti ogni numero dove il piede si appoggia o il movimento arriva.
4. La sequenza deve essere continua (…7, 8, 1, 2…), anche se il video parte a metà frase.
5. Se l'utente manda uno screen con il numero giusto, ricava il secondo del video originale (tempo di uscita → `ts[]`)
   e usalo come punto fermo.

Riferimento, sequenza approvata: sospensione 4 · bacino andata 5-6, ritorno 7-8 (all'8 mano dietro al collo) · giro che
porta al cambré 1-4 · head roll 5-8 · giro 1-4 · side wave 5-8 · caricamento 1-4 · double turn 5-8 · basic dall'1.
Vale per quella coreografia: in un altro video le figure possono cadere su numeri diversi.

## Procedura
1. Cartella di lavoro nello scratchpad con `src.mp4` e `profilo.jpg` (screenshot del profilo).
2. Copia `reels/progetti/tutorial_bachata_20s/build.py` in `reels/progetti/<nuovo>/` e cambia, tutto in **secondi del
   video originale**: `BEATS` (secondo, numero), `LAB` (inizio, fine, nome, frase), `SLOW`, `CX` (centro x della coppia ogni
   0,5 s), `HAND` e i cerchi dei fianchi (pixel dell'originale), la durata in `while t<18.7`, i testi di `title()`.
   I numeri di inquadratura (`ch`, `y0`, limite 480) valgono per un originale 480x852: con altre misure
   ridimensiona prima il video a 480x852 oppure adattali. Meglio adattarli se l'originale è più nitido.
   Il ritaglio della foto in `cta()` vale per quello screenshot: ricontrollalo.
3. `python3 build.py <cartella> test` → `test.jpg` in 4 s. Controlla testi su teste/mani e numeri.
4. `scripts/render.sh <cartella progetto> <cartella lavoro> reels/output/<nome>.mp4` (~40 s), poi guarda il foglio
   `controllo.jpg` e consegna con `SendUserFile`.
5. Correzioni: cambia solo le righe interessate e rilancia. Nella risposta metti la tabella movimento → conteggio.

## Apertura, upscale, copertina e caption (dal tutorial 02, `reels/progetti/tutorial_bachazouk_25s/`)
- **Apertura**: 2 s del momento più forte (giri, capelli che volano) con il titolo grande, poi parte il conteggio.
- **Upscale AI**: `upscale.py` (Real-ESRGAN, ~15 min per 24 s di video): lancialo subito, mentre prepari il montaggio.
- **Copertina della serie**: `gemini_copertina.py` (luce calda, sfondo scuro, persone invariate) + `copertina.py` (scritte).
  Scegli un fotogramma con ENERGIA: capelli che volano, pieghe, giri, visi visibili. Mai una posa ferma: bocciata.
  Proponi 2-3 fotogrammi e confronta sempre i volti con l'originale.
- **Caption**: cortissima, NON descrive la sequenza. Deve incuriosire e invitare a guardare, con parole chiave naturali
  (stile, tutorial, corsi, città), CTA finale, nessun hashtag.
  La scrive **Gemini**, non Claude: `gemini_caption.py <video piccolo>` (guarda il video). Usa la versione "TUTTI":
  parole semplici ed emotive, niente tecnicismi né tono da esperti. Consegna il testo di Gemini, non una riscrittura.
  Modello scelto dall'utente (tutorial 02), per tono e lunghezza:
  > C'è un istante preciso in cui smetti di pensare.
  > È lì che inizia il bachazouk: fiducia, ascolto e abbandono totale tra le braccia del partner. Un flusso continuo.
  > Salva questo video per ritrovare questa sensazione alla tua prossima serata. 🫂

  Bocciata: "Tutti guardano i capelli. Pochi vedono la guida" (sembra rivolta ai professionisti).

## Errori già fatti
- Numeri agganciati alla voce: bocciati.
- Video caricato in ogni processo: memoria esaurita e render bloccato. Si carica una volta sola prima di `Pool`.
- Titoli in ritardo sul primo numero della figura: devono partire insieme.
- Username tagliato nello screenshot: non indovinarlo, usa il nome.
- Per stare nei 20 s le parti normali vanno a circa 1,3x: dillo all'utente, perché incide sulla scelta della canzone.
- Video e render non vanno nel repo.
