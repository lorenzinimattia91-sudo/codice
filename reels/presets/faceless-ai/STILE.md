# Preset "faceless-ai" — Reel senza faccia, tipografia cinetica e grafiche AI

Ricavato da 3 reference (dicembre 2026, Reel/ads in stile "explainer" con voce fuori campo). Durata 40-85 s.
Si produce con **HyperFrames** (scene HTML/GSAP → mp4) + voce (skill `voice-clone` (voce ufficiale `voce_reel`)) + montaggio finale con
`render_reel.py` (musica, flash, loudness).

## Numeri chiave (misurati)
| | |
|---|---|
| Durata | 40-85 s |
| Scena/sfondo | cambia ogni **3-6 s**; il testo cambia **ogni 0,3-1 s** (sincronizzato alle parole) |
| Volume | **-17 LUFS** (più morbido del parlato): usa loudnorm I=-16 |
| Silenzi | nessuno: voce continua, musica soft sotto |
| Movimento | sempre qualcosa in moto: parole che entrano, oggetti che pulsano, linee tratteggiate che si disegnano, lento drift della camera |

## Struttura del copione (problema → costo → prova → CTA)
1. **HOOK** che parla allo spettatore e lo "legge": "Sono sicuro che tu sai quanto spendi ogni mese… ma non sai
   quanto ti costa rimandare." / "Quanto ci metti a montare un video? Cinque ore?"
2. **Agitazione**: dettagli concreti della sua vita (benzina, bollette, arrivare al 27; la PlayStation 2-3 ore al
   giorno = 60-90 ore al mese).
3. **Ribaltamento** con parola chiave colorata: "rimandare sembra GRATIS… e invece ti costa quello che avresti
   GUADAGNATO".
4. **Prova sociale con un nome**: "Luciano faceva il panettiere… oggi 3 clienti, 1.400 € al mese per un'ora e
   mezza al giorno" — con foto/cameo circolare della persona, sveglia alle 04:00, notifica "Bonifico ricevuto".
5. **Conto finale**: il numero che pesa (6 mesi = 8.400 €; "la rata più cara che puoi pagare").
6. **CTA morbida**: risorsa gratuita, "senza lasciare i dati", "clicca il pulsante qui sotto".
7. **Loop**: l'ultima frase si collega alla prima.
Tono: seconda persona, colloquiale, domande retoriche, numeri piccoli e concreti, frasi da 3-8 parole.

## Look
- **Sfondi** (alternati a ogni blocco): bianco/grigio chiarissimo · nero puro · gradiente **petrolio/teal
  scuro** (#0E4A4F → #050B0D) con vignettatura.
- **Tipografia** (firma dello stile): parole che compaiono a gruppi di 1-4 al centro, in due famiglie mescolate:
  bastoni regolare/medium (Inter/Montserrat) + **corsivo con grazie** (Playfair/DM Serif Italic) per le parole
  "di tono" ("quanto ti costa", "video come", "chi ha le competenze").
  Colore solo sulla parola chiave: rosso #E3262F (guadagnato, che puoi pagare), verde #1FA34A (GRATIS),
  viola #6B2BD9 su alone giallo (anche tu), arancio #F07A1A (per guidare l'IA), verde neon #39FF14 con glow per i
  soldi (1.400 €, 1000€).
  Su fondo nero il testo è bianco; su fondo bianco è nero.
- **Animazione testo**: entrata con **sfocatura → nitido** e leggero zoom/slide (blur-in 150-250 ms),
  uscita con motion blur rapido; righe successive impilate sotto la precedente.
- **Oggetti**: emoji/icone **3D lucide** (stile Apple 3D: lente, scontrino, moneta, clessidra, cervello, tocco
  da laurea, auto, joystick, robot) che entrano con pop + anello che pulsa; **linee tratteggiate curve** che si
  disegnano e collegano gli oggetti; numeri grandi tipo contatore (27, 04:00, 5 ore).
- **Mock-up UI**: notifica bancaria "Bonifico ricevuto +1.400,00 €", cronometri, calendario "MESE 27",
  schemi con parentesi (60/90 h → Lamborghini), cornici video con tasto play.
- **Persone**: piccoli cameo (foto/video in cerchio o card arrotondata) della persona della storia; immagini AI
  fotorealistiche in luce calda/scura (ragazzo alla PlayStation).
- **Effetti**: glow morbido, grana leggera, vignettatura, transizioni con motion blur/whip e flash bianco.

## Audio
- Voce fuori campo naturale e veloce (clone dell'utente via `voice-clone`, exaggeration ~0.55).
- Musica soft/ambient sotto (volume 0,10-0,15), whoosh e "pop" sugli ingressi di oggetti.

## Come lo produco (procedura)
1. Scrivo il copione con la struttura sopra (approvazione dell'utente) e genero la voce (`voice-clone`),
   poi `transcribe.py` sulla voce per i tempi esatti parola per parola.
2. Divido in scene (una per idea, 3-6 s). Per ogni scena: sfondo, parole a schermo con tempi dalla trascrizione,
   oggetti/icone, colore della parola chiave.
3. Costruisco le scene in **HyperFrames** (skill `hyperframes` + `hyperframes-registry` per kinetic type, blur-in,
   linee tratteggiate, contatori, notifiche): composizione 1080x1920, 30 fps, audio = voce.
4. Immagini AI (persone, scene) dove servono: generate con fal (skill `ai-avatar`, comando `edit` o modelli
   text-to-image) — mai volti di persone reali senza consenso.
5. Render HyperFrames → `render_reel.py` per musica con ducking, whoosh/flash e loudness.
6. Controllo provini + ascolto, consegna.

## Storytelling (regola fissa dell'utente)
Quando chiede "storytelling" segui `reels/presets/STORYTELLING.md` (racconto in seconda persona della vita
quotidiana → tentativi falliti → svolta → la persona → prova sociale → luogo). Modello: `reels/progetti/storia_comparatore/`
(generatore `build.py`: scene, grafiche per frase, camera whip/punch-in, sincronizzazione con `voce.words.json`).
