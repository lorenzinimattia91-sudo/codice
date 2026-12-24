---
name: reel-editor
description: Montaggio di Reel / TikTok / Shorts verticali 9:16 per l'utente. Usala per qualsiasi richiesta tipo "monta il reel", "fai un reel", "taglia questo video", "sottotitoli", "rifai lo stile di questo video", "video senza faccia", "video con il mio clone AI". Smista il lavoro tra il renderer ffmpeg di questa skill e le altre skill video installate (video-use, hyperframes, remotion, reverse-any-video, reanimate).
---

# Reel Editor

Parla con l'utente in **italiano**. L'utente lavora da **telefono Android**: risposte brevi, niente gergo,
consegna sempre il video finito con `SendUserFile` (status `normal`, display `render`).

## SEQUENZA OBBLIGATORIA (Reel storytelling)
Copione in chat → approvazione → campioni voce e voce → approvazione → descrizione scene/animazioni in chat → approvazione → montaggio e render. Dettagli in `storytelling-negozio/SKILL.md`.

## SEQUENZA OBBLIGATORIA (video con la faccia)
Trascrizione → copione di montaggio in chat → approvazione → audio tagliato/velocizzato → approvazione →
descrizione scene in chat → approvazione → montaggio. Regole complete in `reels/presets/grezzi-parlati/STILE.md`
(sezione "REGOLE DELL'UTENTE"): storia prima del prezzo, tagli sulle pause vere poi 1,2x, mai testi sul volto,
correzione colore + nitidezza + upscale, pulizia voce. Script: `scripts/taglio_grezzo.py`, `scripts/mix_sfx.py`.

## Preset di stile dell'utente (LEGGILI SEMPRE PRIMA DI MONTARE)
| Tipologia | Quando | File |
|---|---|---|
| Grezzi parlati | l'utente manda video in cui parla (talking head) | `reels/presets/grezzi-parlati/STILE.md` + `template.json` |
| Faceless AI | video senza faccia, tutto generato (voce + grafiche) | `reels/presets/faceless-ai/STILE.md` |
| Clone AI | avatar dell'utente che parla + scene AI | `reels/presets/clone-ai/STILE.md` + `template.json` |
Mix: l'utente consente di prendere font, animazioni e grafiche da una linea all'altra quando migliora il
risultato, mantenendo riconoscibili le tre linee (ogni STILE.md elenca cosa è distintivo).
Titoli giganti 3D sfumati: `scripts/make_title.py` (preset clone_hook, clone_hook_gold, clone_hook_red) -> `overlays`
[{src, start, end, pos top|center|lower|bottom, anim pop|fade, width}].

Se l'utente manda nuovi reference per una tipologia: analizzali (analyze_reference.py + fotogrammi +
transcribe.py) e AGGIORNA lo STILE.md di quella tipologia, poi committa e pusha su main.
I video di reference non vanno nel repo (gitignored): salva solo STILE.md, template e misure.

## Cartelle
- `reels/input/` video grezzi, voce, avatar AI caricati dall'utente (o allegati in chat: copiali qui)
- `reels/reference/` video di riferimento da imitare
- `reels/assets/` musica, logo, immagini, font
- `reels/output/` render finali (sono in .gitignore: non committare i video)

## Standard di output (salvo diversa richiesta)
1080x1920, 30 fps, H.264 + AAC, audio normalizzato a -14 LUFS, hook nei primi 1-2 s,
testi dentro la safe zone (lontano dai 250 px in alto e dai ~450 px in basso, dove ci sono le UI di Instagram/TikTok).

## Quale strumento usare

| Lavoro | Strumento |
|---|---|
| Tagli, b-roll, zoom, sottotitoli animati, testi, musica con ducking, transizioni: veloce, solo ffmpeg | `scripts/render_reel.py` + un piano JSON (questa skill) |
| Montaggio "conversazionale" di parlato lungo: togliere pause, errori, ripetizioni | skill `video-use` (serve trascrizione: vedi sotto) |
| Grafiche animate pro, testo cinetico, titoli, grafici, 450 blocchi pronti | skill `hyperframes` + `hyperframes-registry` (HTML+GSAP -> mp4, `npx hyperframes`) |
| Animazioni in React, caption stile TikTok | skill `remotion-best-practices` (+ `remotion-captions`, `remotion-render`) |
| Rifare un video di riferimento il più fedele possibile | `scripts/analyze_reference.py` per il ritmo, poi `reverse-any-video` per ricostruire la grafica |
| Copiare una singola animazione vista in un video o un sito | skill `reanimate` |
| Spiegazioni animate stile lavagna / matematica | skill `manim-video` |
| Musiche royalty-free pronte | `.claude/skills/promo-video/music/*.mp3` |

Regola: parti da `render_reel.py` (più veloce e affidabile); passa a HyperFrames o Remotion solo quando
servono grafiche che ffmpeg+ASS non fa bene (layout complessi, icone animate, grafici, 3D).
I clip prodotti da HyperFrames/Remotion si usano poi come segmenti `clip` in `render_reel.py`.

## Flusso di lavoro
1. **Guarda il materiale**: `ffprobe`, e qualche fotogramma estratto (`ffmpeg -ss T -i f -frames:v 1 x.jpg`) che leggi tu.
2. **Proponi il piano in 3-5 righe** (hook, struttura, durata, stile) e aspetta l'ok, a meno che l'utente
   abbia detto "fai tu".
3. Scrivi il piano JSON in `reels/plans/<nome>.json` (parti da `templates/`) e lancia:
   `python3 .claude/skills/reel-editor/scripts/render_reel.py reels/plans/<nome>.json`
4. **Verifica tu** prima di consegnare: foglio provini con
   `ffmpeg -i out.mp4 -vf "fps=1/2,scale=216:-2,tile=6x2" -frames:v 1 sheet.jpg` e guardalo.
5. Consegna con `SendUserFile` + 1 riga su cosa hai fatto; chiedi cosa cambiare.

## I tre tipi di Reel

### 1. Da video grezzi (`templates/grezzo.json`)
- Trascrivi (vedi Trascrizione) -> scegli le frasi migliori -> segmenti `clip` con `start`/`end` precisi
  ai confini delle parole; elimina pause > 0,3 s ed errori.
- Alterna `zoom` 1.0 / 1.15 tra tagli consecutivi della stessa inquadratura (effetto "jump cut" pulito).
- B-roll sopra la voce: `"cover": {"src": "...", "start": 0}` dentro un segmento `clip` (l'audio resta quello della clip).
- Sottotitoli: `captions.words` = file `.words.json`, `mode: highlight`.

### 2. Da video di riferimento (stile da imitare)
```
python3 .claude/skills/reel-editor/scripts/analyze_reference.py reels/reference/ref.mp4
```
Produce `report.json` (durata dei singoli stacchi, tagli al secondo, loudness), `contact_sheet.jpg` (guardalo per
font, colori, posizione dei testi, inquadrature) e `rhythm_plan.json` (lo scheletro con gli stessi tempi da riempire con
le clip dell'utente). Copia **lo stile** (ritmo, struttura, tipo di testo), non i contenuti di altri creator.

### 3. Senza faccia (`templates/faceless.json`)
Segmenti `gradient` / `color` / `image` (Ken Burns) / clip stock + `texts` animati (`pop`, `slide`, `fade`,
`typewriter`) + `voiceover` + `music`. Per grafiche più ricche: HyperFrames. Voce: registrata dall'utente,
oppure TTS tramite servizio esterno (vedi Limiti).

### 4. Con clone AI (`templates/clone_ai.json`)
Il clone (avatar + voce) si genera in un servizio esterno (HeyGen, Captions, ecc.) dall'utente: tu scrivi il
**copione** (hook in 1 frase, 3 punti, call to action, 20-45 s) che l'utente incolla nel servizio, poi monti l'mp4
dell'avatar: tagli, zoom alternati, b-roll con `cover`, sottotitoli, musica.

## Riferimento del piano JSON
- Radice: `output`, `fit` (`fill` crop 9:16 | `blur` sfondo sfocato | `fit` bande nere), `transition`
  (`{"type":"cut"}` oppure un nome xfade di ffmpeg: `fade`, `slideup`, `slideleft`, `circleopen`, `zoomin`... + `duration`),
  `clip_audio_volume`, `vignette`, `progress_bar`, `crf`, `loudnorm` (default true).
- `segments[]`:
  - `clip`: `src`, `start`, `end`, `speed`, `zoom`, `punch_in` (es. 0.002), `mute`, `volume`, `fit`, `flip`,
    `grade` {contrast, saturation, brightness}, `cover` {src, start, speed, fit, zoom}
  - `image`: `src`, `duration`, `kenburns` (`in`|`out`|`none`), `fit`
  - `gradient`/`color`: `color`, `color2`, `duration`, `grain`
- `texts[]`: `text`, `start`, `end`, `pos` (`top`|`center`|`bottom`|`lower`), `size`, `color`, `font`, `box`,
  `box_color`, `outline`, `margin_v`, `anim` (`pop`|`fade`|`slide`|`typewriter`|`none`)
- `captions`: una fonte tra `words` (lista o file json `[{w,s,e}]`), `srt`, `script` (+`start`,`end`, tempi
  stimati); `mode` (`highlight`|`word`|`plain`), `words_per_line`, `highlight`, `size`, `font`, `uppercase`, `margin_v`
- `voiceover`: `src`, `start`, `volume` - `music`: `src`, `volume`, `offset`, `duck`, `fade_in`, `fade_out`
- `logo`: `src`, `pos`, `width`, `opacity`
- Font: Inter (tutti i pesi, anche Italic) di sistema + quelli in `reels/assets/fonts/` (Playfair Display Italic,
  DM Serif Display Italic, Montserrat) caricati in automatico dal renderer. Nuovi font: mettili in quella cartella.
- Nuove opzioni: `text_presets` + `"preset"` nei testi; testi a più righe con `lines` [{text, font, size, color,
  italic, upper}]; `flash_in: true` su un segmento o `flashes: [t]` (flash di luce calda + whoosh, `flash_color`,
  `sfx_on_flash`, `sfx_volume`); captions `keywords` + `keyword_color`, `hide_during_titles` (default true).

## Trascrizione (sottotitoli e tagli)
`python3 .claude/skills/reel-editor/scripts/transcribe.py reels/input/clip.mp4 --lang it` crea
`clip.words.json` + `clip.srt` (faster-whisper in locale, gratis). Richiede `pip install faster-whisper` e che
la rete dell'ambiente consenta `huggingface.co` (download del modello). Se è bloccato: chiedi all'utente di
abilitarlo (strumenti environment / read_documentation `environment.network`), oppure usa `captions.script` col testo.
La skill `video-use` di default usa ElevenLabs Scribe: serve una chiave API da chiedere con `request_credential`
(mai incollata in chat).

## Limiti noti
- Clone AI, voci TTS, generazione video AI e musica AI richiedono servizi esterni (HeyGen, ElevenLabs, ecc.):
  serve abilitare l'host nella rete dell'ambiente e una chiave API tramite `request_credential`.
- Il container è temporaneo: i video in `reels/output` vanno consegnati all'utente, non lasciati lì.
- Prima di usare HyperFrames/Remotion la prima volta in una sessione: `npx -y hyperframes --help`
  (scarica il pacchetto); Chromium è già installato.

## Storytelling
Per qualsiasi Reel "storytelling" leggi prima `reels/presets/STORYTELLING.md` (stile dell'utente, regola fissa).

## Reel di ballo (scuola Sabor Latino)
Per i reel della scuola di ballo segui la skill `reel-ballo` (`.claude/skills/reel-ballo/SKILL.md`): tono da maestro,
voce Gemini Charon, alternanza spezzoni di ballo / grafiche animate, apertura con animazione tra le prime due clip.
