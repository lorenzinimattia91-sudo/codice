# Preset "grezzi-parlati" — Reel parlati da esperto (stile consulente/educational)

Ricavato da 4 reference (dicembre 2026): 1 spiegazione con rischio, 1 storia di un cliente,
1 lista di casi, 1 tutorial con numeri. Durata 50-105 s. Si usa con `template.json` e `render_reel.py`.

## Numeri chiave (misurati)
| | |
|---|---|
| Durata | 50-60 s (spiegazioni/storie), fino a ~105 s (tutorial con calcoli) |
| Cambio di inquadratura | mediana **~2 s**; il parlato da solo regge **4-8 s** poi va interrotto (zoom, b-roll, grafica) |
| Volume | molto alto: **-11 / -13 LUFS** → usa `loudnorm` I=-12 (non -14) |
| Silenzi | **zero**: tutte le pause tagliate (jump cut stretti, respiri eliminati) |
| Testo a schermo | **sempre presente**: o sottotitolo o titolo, mai schermo senza testo |
| Formato | 9:16, persona inquadrata dal petto in su, seduta alla scrivania, ufficio luminoso |

## Struttura del discorso (sceglierne una)
**A. Rischio / errore** (ref "accollo")
1. HOOK 0-2 s: la conseguenza negativa detta subito ("quando vendi casa, la banca può tornare da te a chiederti soldi") + titolo argomento con ⚠.
2. Obiezione recitata dello spettatore in bolle chat ("Daniele, ma che stai a dire? io casa l'ho venduta").
3. "Ti spiego come funziona" → spiegazione con schema animato (2 opzioni: ✅ / ⚠).
4. Prova di autorità ("in 26 anni mai visto fare").
5. "Ma ATTENZIONE" → il rischio concreto.
6. Chiusura "mi raccomando…" + ripresa dell'argomento.

**B. Storia di un cliente** (ref "estratti conto")
1. HOOK in medias res: la battuta finale della storia detta per prima ("guardo gli estratti conto e gli dico: 'sta casa non la compri").
2. Flashback: "Entra in studio un ragazzo tutto entusiasta…" con b-roll cinematografici che recitano la storia.
3. Il dettaglio che cambia tutto (soldi spesi in gioco) → b-roll drammatico (soldi che bruciano).
4. Il dialogo/punchline.
5. Lezione: cosa guarda la banca e perché.

**C. Lista di casi** (ref "3 pratiche nel cestino")
1. HOOK numero + perdita ("3 pratiche di mutuo buttate nel cestino") + sorpresa ("e i redditi erano pure buoni").
2. "Il problema?" → la causa in una parola (titolo grande).
3. PRIMO / SECONDO / TERZO, ognuno con numero o grafica (contatori, barre, icone).
4. Lieto fine ("per fortuna sono venuti da me prima").
5. "Il solito commento" (bolla commento) → risposta.
6. **Loop**: l'ultima frase riattacca alla prima ("Solo questa settimana tre…").

**D. Tutorial con numeri** (ref "mutuo in 15 anni")
1. HOOK promessa numerica (150.000 € in 30 anni → finito in 15).
2. "Il segreto? Semplice, semplice." → "facciamo i conti insieme".
3. Ogni numero diventa una grafica a tutto schermo (sfondo scuro/oro, monete e barre 3D).
4. Confronto prima/dopo, payoff ("MUTUO finito" ✓).
5. Bonus ("in più la rata scende").
6. CTA commenti ("vuoi altre simulazioni? scrivimelo nei commenti") e loop sull'hook.

Regole di scrittura comuni: tono parlato e diretto (tu), frasi corte, intercalari naturali, numeri concreti,
una sola idea per frase, ogni 6-8 s una "svolta" (domanda, "ma attenzione", numero, ribaltamento).

## Grafica e testo
- **Sottotitoli**: 1-2 parole alla volta, minuscolo, Inter SemiBold ~60 px bianco con contorno sottile,
  al centro-basso del petto (margin_v ~760). Parole chiave in **giallo #FFD21F**.
  Spariscono quando c'è un titolo grande.
- **Titolo a due righe** (firma dello stile): riga 1 **MAIUSCOLO bastoni nero corsivo** bianco (Inter Black Italic),
  riga 2 **corsivo con grazie** giallo (Playfair Display Italic) più piccolo. Es. "PRIMA / vai alla tua banca",
  "26 ANNI / mai visto fare", "IL SEGRETO? / semplice, semplice". Entra con pop (scala 30→112→100%).
- **Variante storia**: riga piccola bianca + parola emotiva grande in **corsivo con grazie rosso corallo #E8453C**
  ("un ragazzo / tutto entusiasta", "movimenti verso / siti di gioco"). Entrata fade.
- **Hook**: titolo argomento in alto per i primi 2 s, con icona ⚠ ("ACCOLLO DEL MUTUO / IL RISCHIO NASCOSTO",
  bianco + giallo, bastoni corsivo).
- **Icone 3D/emoji** accanto ai titoli (⚠, chiave, calcolatrice, moneta, calendario).
- **Logo** del brand fisso in alto a destra (piccolo, sempre visibile).
- **Schemi animati** su sfondo bianco/grigio chiaro: card con ombra morbida, icona + testo (es. "LA TUA BANCA",
  "ACQUIRENTE"), frecce tratteggiate che si disegnano, pillole gialle per le domande. → HyperFrames.
- **Grafiche numeriche** a tutto schermo: sfondo nero o oro sfumato, numero enorme bianco/giallo
  ("242.000 €"), monete/barre 3D gialle e bianche, contatori che salgono. → HyperFrames.
- **Bolle chat/commento** (stile messaggi) per obiezioni e "il solito commento".
- **Foglio 3D** (contratto, estratto conto) che entra in primo piano ruotando.

## B-roll
- Ogni 4-8 s di parlato un inserto di 1,5-3 s (con l'audio della voce che continua: `cover`).
- Storie: **b-roll cinematografici AI** scuri e drammatici (luce bassa, toni caldi/freddi), che recitano
  la scena raccontata (ragazzo entusiasta, ragazzo al telefono di notte, mani su documenti, soldi che bruciano,
  silhouette dietro porta a vetri). Da generare con un modello video AI (vedi skill `ai-avatar`/fal) o stock.
- Spiegazioni: b-roll del relatore stesso con un'altra angolazione o mentre mostra documenti.

## Ritmo e transizioni
- **Jump cut** puliti tra frasi; alterna `zoom` 1.0 ↔ 1.15-1.25 a ogni taglio della stessa inquadratura.
- **Flash di luce calda** (`flash_in: true`, colore #FFB13B) + whoosh nei cambi di blocco: verso/da b-roll,
  verso grafiche a tutto schermo, all'inizio di PRIMO/SECONDO/TERZO. Non più di uno ogni ~6-8 s.
- Punch-in rapido sulle frasi forti ("ma ATTENZIONE").
- Finale che riattacca all'inizio (loop) quando possibile.

## Audio
- Voce in primo piano, forte e compressa; musica di sottofondo leggera (volume 0,08-0,12) con ducking.
- Whoosh sui flash; eventuali pop sui titoli.

## Come lo uso (procedura)
1. Trascrivo il grezzo (`transcribe.py`), propongo all'utente la struttura A/B/C/D più adatta e l'hook.
2. Taglio pause/errori; riordino per mettere l'hook all'inizio (anche presa dal centro, come in B).
3. Segno ogni 4-8 s un'interruzione visiva: titolo a due righe, b-roll (`cover`), grafica HyperFrames.
4. Genero le grafiche con HyperFrames (sfondi chiari per schemi, scuro/oro per numeri) a 1080x1920 e le
   inserisco come `cover`.
5. Render con `template.json` (keywords nei sottotitoli = termini del tema), controllo provini, consegno.
