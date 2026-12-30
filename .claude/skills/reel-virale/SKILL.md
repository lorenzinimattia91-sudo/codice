---
name: reel-virale
description: Format "motion" per Reel verticali senza faccia (approvato dall'utente, dicembre 2026) - titoli enormi, scene che si spingono via, motion blur, oggetti che cadono e si schiacciano, un suono per ogni movimento, sottotitoli parola per parola. Contiene motore di animazione, modello pronto, temi colore Risparmia Facile e Imprenditoria Fatta Semplice. Usala per i Reel faceless di Risparmia Facile, di Imprenditoria Fatta Semplice, o quando l'utente dice "reel virale", "stesso format", "come il Reel del fatturato", "massima vitalità".
---

# Reel Virale

Da non confondere con `reel-virali` (regole per scrivere il copione): questa è il **format di montaggio**. Usale insieme.

Questa skill decide **come si muove e come suona** il video. Contenuto, voce, offerte e dati del negozio restano a
`reel-studio` (Risparmia Facile): se le regole sono in contrasto, vince `reel-studio`. Esempio completo e approvato:
`reels/progetti/imprenditoria_fatturato/` (se il repo lo contiene).
Parla in italiano, risposte brevi: l'utente è da telefono.

**Reference da guardare prima di ogni Reel**: `references/reference-fatturato/` (video 60 s, provino, struttura secondo per secondo).

## Pagine
| | Risparmia Facile | Imprenditoria Fatta Semplice |
|---|---|---|
| `<body class>` | `risparmia` (nero, rosso, giallo) | `imprenditoria` (nero, oro) |
| Voce Gemini | quella indicata da `reel-studio` | Algieba, già scelta: non richiederla |
| Chiusura | foto negozio + logo + indirizzo + WhatsApp | logo + bottone SEGUIMI + 👆 |
| Durata | regole di `reel-studio` (max 75 s) | ideale 47-59 s, max 75 s |
Per una pagina nuova: aggiungi un tema in `motore.css` e fai scegliere la voce con 5-6 campioni **prima** del video.

## Regole del format
1. **Easing**: tutto entra veloce e frena. Mai lineare, salvo la deriva lenta della camera.
2. **Motion blur** su ciò che è veloce. Lo aggiunge `cattura.cjs`.
3. **Overlap**: la scena nuova spinge via la vecchia; un elemento entra prima che l'altro si fermi. Mai schermo vuoto
   per più di mezzo secondo.
4. **Squash & stretch**: pacchi, monete, cartellini si schiacciano all'impatto (`drop`, `pop`, `slam`).
5. **Un suono per ogni movimento**, sotto la voce. Il motore lo mette da solo.
6. **Titolo nel primo fotogramma**, uguale alla frase detta. Niente logo o saluti in apertura.
7. **Cambio scena ogni 2-5 s**, qualcosa di nuovo a schermo ogni 1-2 s, sincronizzato alla parola detta.
8. **I numeri si vedono**: barra che si divide, prezzo barrato, confronto prima/dopo. Controlla che i conti tornino.
9. **Una sola scena chiara** (`class="sc chiara"`) sul momento chiave, per riprendere l'attenzione.
10. **Immagini AI** scure, senza testo, numeri, marchi né volti; 5-8 per Reel, tutte nello stesso stile.

## Procedura
`S` = percorso assoluto di `.claude/skills/reel-virale/scripts`. Servono ffmpeg, node con playwright, python con
faster-whisper, numpy, requests. Chiave Gemini: solo dal network secret (vedi `CLAUDE.md`), mai nei file.
```
bash $S/nuovo.sh reels/progetti/NOME && cd reels/progetti/NOME
# copione.txt = testo da leggere (numeri in lettere) | copione_schermo.txt = stesso testo per i sottotitoli (0,15 €)
python3 $S/tts_gemini.py VOCE "STILE. Testo:" grezza copione.txt   # crea grezza.wav
python3 $S/voce.py grezza.wav 1.2      # toglie lo stile letto, stringe le pause, velocizza, trascrive
python3 $S/img_gemini.py               # prima adatta il dizionario P con i soggetti; circa 10 s per 9 immagini
# scrivi scene.html
python3 $S/prepara.py                  # sottotitoli allineati -> index.html (rilancialo dopo ogni modifica)
node $S/cattura.cjs --shots shots 0,1,2.5   # fotogrammi di controllo: guardali TUTTI in un provino
node $S/cattura.cjs --suoni && python3 $S/mix_sfx.py
node $S/cattura.cjs "$PWD/render.mp4"  # in background (run_in_background): circa 5 min per 60 s di video
bash $S/consegna.sh render.mp4 finale.mp4
```
`img_gemini.py` salva i PNG in `assets/`: convertili in JPG (sfondi larghi 1188 px, oggetti 900 px) per un render veloce.
Lo stile delle immagini (`ST`) è nero e oro: per Risparmia Facile cambialo in nero, rosso e giallo.

**Voce**: leggi la trascrizione stampata. Se una parola è diversa dal copione può essere una pronuncia sbagliata
("tra acquisto" → "tra questo"): rigenera solo quella frase con `sostituisci_frase.py` di `reel-studio`, poi rifai
trascrizione (`trascrivi.py`), `prepara.py` e scene. Whisper sbaglia anche da solo: riascolta il pezzo isolato.

## Scrivere scene.html
Parti dal modello. Zona utile delle grafiche y 230-1290, sottotitoli y 1345-1500, sotto niente (interfaccia di Instagram).
Usa sempre `w("parola", n)` per i tempi (la n-esima volta che la voce dice quella parola): se cambia la voce, le scene
si spostano da sole.
| Comando | Effetto | Suono |
|---|---|---|
| `scene([["A",0],["B",w("guarda")]])` | cambi a spinta; chiamalo prima di tutto | whoosh |
| `slam(sel,t)` | titolo che sbatte, con scossa | impatto |
| `drop(sel,t)` | oggetto che cade e si schiaccia | tonfo |
| `pop(sel,t)` | cartellino elastico | pop |
| `L(sel,t)` / `Rr(sel,t)` | entra da sinistra / destra | whoosh |
| `up(sel,t)` | sale dal basso | pop leggero |
| `line(sel,t)` | barra un prezzo (elemento `.x`) | tratto |
| `draw(sel,t,durata)` | disegna una linea SVG | contatore |
| `red(t)` | lampo rosso per l'errore | errore |
| `pulse(sel,t,n)` `out(sel,t)` | pulsa / sparisce | nessuno |
| `suono(t,"ding",.5)` | suono extra: ding, chime, clink, notif, riser, click, stamp… | |
`slam`, `drop` e `pop` accettano un terzo parametro col nome del suono. Chiudi sempre con `fine()`.
Classi pronte: `.a` titolo, `.p` corsivo, `.g` sfumatura, `.r` rosso, `.gr` verde, `.tag` prezzo, `.chip` etichetta,
`.card` riquadro, `.barw` barra a blocchi, `.bg`+`.shade` immagine a tutto schermo, `.img` oggetto su nero.

## Controllo prima di consegnare
- Provino: testi tagliati ai bordi, sovrapposizioni, primo fotogramma pieno, fotogrammi vuoti.
- `ffprobe`: durata, 30 fps, audio presente. Non dire di aver ascoltato i suoni: non puoi.
- Bollette, prezzi e offerte: solo dati veri forniti dall'utente. I numeri nel modello sono di prova.

## Consegna
1. Reel mp4. 2. **Copertina** 1080x1920 con gancio di 4-6 parole e testo tra y 240 e 1680 (esempio: `cover.html` nel
progetto del fatturato). 3. **Caption**: gancio, spiegazione breve con le parole chiave dentro frasi vere, domanda per i
commenti, invito a salvare o mandare a qualcuno, 5 hashtag pertinenti.
Poi commit e push (mp4 e voce restano fuori dal repo).
