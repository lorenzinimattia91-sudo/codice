# Preset "clone-ai" — Reel con l'avatar AI dell'utente

Ricavato da 4 reference (dicembre 2026): avatar che parla in ufficio + scene AI surreali con la sua faccia +
titoli giganti 3D. Durata **14-42 s** (più corti delle altre linee). Pipeline: `voice-clone` (voce ufficiale `voce_reel`) → `ai-avatar talk`
→ scene AI (`ai-avatar edit` + `animate`) → titoli `make_title.py` → montaggio `render_reel.py` con `template.json`.

## Numeri chiave (misurati)
| | |
|---|---|
| Durata | 25-40 s (spiegazione), ~14 s (solo gancio visivo) |
| Cambio scena | ogni **1,5-3 s**; l'avatar parlante non resta mai più di 3-4 s senza un inserto |
| Volume | **-17 LUFS** → loudnorm I=-16 |
| Testo | sempre presente: sottotitoli MAIUSCOLI + titoli giganti sulle parole chiave |

## Struttura del copione
1. **HOOK** con numero o affermazione contro-intuitiva, parola chiave enorme a schermo
   ("le canoniche **40 ore** a settimana…", "il tuo profilo Instagram non sta più **funzionando**",
   "quando sei **saturo** di clienti non hai più tempo per **creare** contenuti").
2. **Spiegazione a punti** ("uno dei motivi…", "oppure…", "oppure ancora…"), ognuno con una scena AI che lo
   rende visivo in modo ironico/surreale.
3. **Sfumatura / consiglio pratico** ("tuttavia, prima di… assicurati che…").
4. **Loop**: la frase finale riattacca all'hook ("Uno dei motivi…").
Tono: consulente esperto, frasi dense, lessico tecnico ma semplice, seconda persona.

## Look
- **Avatar parlante**: inquadratura a mezzo busto, camicia chiara, microfono a clip, ufficio luminoso con quadro
  alle spalle; luce morbida; piccoli zoom tra i tagli. (Look generato con `ai-avatar edit`.)
- **Titolo gigante** (firma della linea) = `make_title.py`:
  parola enorme in **condensato pesante corsivo** (Anton) con **sfumatura** verde lime (`clone_hook`),
  oro/arancio (`clone_hook_gold`) o rosso (`clone_hook_red`), estrusione 3D, contorno scuro e bagliore;
  riga piccola **MAIUSCOLA spaziata** sopra a destra e/o sotto a sinistra ("NON HAI PIÙ TEMPO PER / **Creare** /
  CONTENUTI"). Entra con pop; posizione bassa (`pos: lower`), spesso con un oggetto 3D accanto (orologio, telefono,
  fiamme).
- **Sottotitoli**: MAIUSCOLI, piccoli (~44 px), Montserrat ExtraBold con ombra, 3-6 parole, **una parola chiave
  colorata** (giallo/arancio/rosso), centro schermo.
- **Scene AI surreali con la faccia dell'avatar** (1,5-3 s, poi `animate`):
  avatar "testone" (bobblehead) alla scrivania, ritratto in cornice dorata in abiti d'epoca, statua su colonna,
  folla di sé stesso con simboli €, personaggi claymation/3D cartoon in un bar o a un comizio, pile di soldi in primo
  piano. Sfondo ricorrente: **azzurro cielo con disco bianco** al centro.
- **Card UI 3D**: schede di vetro blu scuro con grafico in crescita ("22 mesi"), card arancio ("1.300 €"),
  diagramma "−92 %", notifiche/commenti in bolle rosse; cerchi con i volti che orbitano.
- **Gancio visivo puro** (ref 14 s): clip AI cinematografica dell'avatar in un loft/strada che fa un gesto
  inaspettato (strappa un foglio col proprio @, piega un vetro) — nessun testo, musica di tendenza.

## Ritmo e transizioni
- **Flash di luce calda giallo/arancio** molto frequenti (anche ogni 2-3 s) tra avatar e scene AI.
- Whip/zoom rapidi, entrate pop dei titoli; le scene AI sono sempre in leggero movimento (Ken Burns o animate).

## Audio
- Voce clonata (`voice-clone`, exaggeration ~0.5), musica leggera di sottofondo con ducking, whoosh sui flash.

## Mix con le altre linee (consentito dall'utente)
Si possono prendere da `grezzi-parlati` i titoli a due righe (bastoni corsivo + corsivo con grazie), le grafiche
numeriche e i b-roll cinematografici, e da `faceless-ai` la tipografia cinetica blur-in e le icone 3D, quando
rendono meglio il contenuto. Restano però distintivi di questa linea: avatar + scene AI surreali con la sua faccia,
titolo gigante 3D sfumato, sottotitoli maiuscoli, flash caldi frequenti, durata corta.

## Procedura
1. Copione (approvazione) → voce (`voice-clone`) → `transcribe.py` per i tempi.
2. `ai-avatar talk` con il look "ufficio" → `reels/input/avatar.mp4`.
3. Per ogni punto del copione una scena: `ai-avatar edit` (foto avatar + prompt surreale) → `ai-avatar animate`
   (5 s) → usata come `cover` sopra la voce.
4. Titoli giganti con `make_title.py --preset clone_hook[_gold|_red]` → `overlays`.
5. `render_reel.py` con `template.json`; controllo provini; consegna.
