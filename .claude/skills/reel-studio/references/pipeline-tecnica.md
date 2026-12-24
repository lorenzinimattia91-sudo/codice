# Pipeline tecnica (comandi provati, dicembre 2026)

Cartella progetto tipo: `reels/progetti/<nome>/` con `build.py` (genera `index.html` + `compositions/*.html`),
`mix_sfx.py`, `assets/` (voce.wav, voce.wav.json, sfx.wav, musica.mp3, logo.png, negozio.jpg, fonts), `voce/`.
Parti copiando `reels/progetti/bollette_reali/` (faceless) o `reels/progetti/ads_feste/` (faccia).

## 1. Voce (Gemini TTS)
```
S=.claude/skills/reel-studio/scripts
python3 $S/tts_gemini.py Algieba "$STILE" voce/full voce/copione.txt   # -> voce/full.wav
```
STILE (approvato):
"Leggi in italiano come una voce narrante dei Reel virali di Instagram: voce bella, calda e piena di energia,
ritmo veloce e coinvolgente, sorriso nella voce, pause brevissime sui puntini, enfasi forte sui numeri e sulle
parole chiave, tono confidenziale come se parlassi a un amico. Testo:"
- Il modello **legge anche lo stile ad alta voce**: trascrivi e taglia dalla prima parola del copione.
- Post: pause > 0,22 s ridotte, poi `atempo` 1,15–1,20, `highpass=f=70`, `loudnorm=I=-15:TP=-1.5`.
- Numeri: scrivili come si devono dire ("0,15", non "0,154").
- Correggere UNA frase: `python3 $S/sostituisci_frase.py voce.wav DA A nuova.wav INIZIO out.wav`, poi ritrascrivi
  e sposta i tempi delle scene successive (in build.py conviene una funzione di mappatura dei tempi).

## 2. Trascrizione con tempi parola
`python3 $S/trascrivi.py assets/voce.wav` → `assets/voce.wav.json` ([parola, inizio, fine]).
Whisper sbaglia alcune parole (bollete, istimati, gassa, marti di…): correggile in una mappa FIX in build.py.

## 3. Grafiche e scene (HyperFrames)
- `python3 build.py` → `node .../plugin-cli.mjs check .` → `snapshot --at 12,30 --no-end -o DIR .` per vedere i fotogrammi.
- GSAP: mai tween a tempi negativi; `immediateRender:false` sui tween ripetuti.
- Sottotitoli in alto/basso lontani dal volto; zona sicura ADS 4:5 per Facebook.
- **Render sempre in background** (`run_in_background`), mai con `&`: viene annullato.
  `node .../plugin-cli.mjs render -o reels/output/<nome>/render.mp4 -q delivery` (≈6 min per 75 s).

## 4. Suoni e mix
`python3 mix_sfx.py` legge `sfx.json` {total, cues[{t,n,v}], svolta} → `assets/sfx.wav` (SFX 0.12, musica 0.14).
Mux:
```
ffmpeg -i render.mp4 -i assets/voce.wav -i assets/sfx.wav -filter_complex \
 "[1:a]apad[v];[v][2:a]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5,alimiter=limit=0.95[a]" \
 -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart -t TOTALE finale.mp4
```

## 5. Ritocchi senza rifare il rendering
- Sticker/overlay: PNG con Pillow + `overlay=...:enable='between(t,A,B)'`.
- Sottotitolo sbagliato: `drawbox` col colore di sfondo + `drawtext` (font Inter ExtraBold 60px).
- Ricodifica `-c:v libx264 -preset veryfast -crf 18` (≈1 min).

## 6. Controllo e consegna
Contact sheet: `ffmpeg -i finale.mp4 -vf "fps=1/5,scale=180:-1,tile=8x2" -frames:v 1 cs.jpg` e guardalo.
Poi `SendUserFile`, commit + push sul branch di lavoro (gli mp4 non si committano).

## 7. Video con la faccia
`reels/progetti/ads_feste/taglio.py` (taglio multi-clip, 1,2x, grading + nitidezza), `track_testa.py`
(RetinaFace facexlib, pesi in `avatar-local/vendor/SadTalker/gfpgan/weights`) per tenere i testi lontani dal volto.
