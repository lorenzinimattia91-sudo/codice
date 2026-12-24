---
name: voice-clone
description: Clona la voce dell'utente (timbro, cadenza, tono, pause) partendo dall'audio di un suo video e genera voice-over in italiano con quella voce. Usala per "clona la mia voce", "fammi la voce", "voice over con la mia voce", "leggi questo copione con la mia voce", "estrai l'audio dal mio video".
---

# Voice Clone

## REGOLA OBBLIGATORIA SULLA VOCE (must have, richiesta dell'utente 9/12/2026)
- La voce deve essere **calda, umana, naturale, espressiva, con intonazione narrativa e italiano perfetto**
  (nessun accento straniero). Se un campione non è così, si scarta.
- L'**istruzione di stile per Gemini va SEMPRE scritta in italiano** (un'istruzione in inglese ha prodotto l'accento
  inglese). Default in `speak.py` → `GEMINI_STYLE`.
- **Prima di generare la voce di un Reel nuovo: 2-3 campioni brevi** (stesso testo, stili/voci diverse) da far
  ascoltare all'utente; si genera la voce completa solo con quella scelta.
- **Voce approvata = intoccabile**: nelle correzioni del Reel non si rigenera e non si accelera. Una sola
  generazione per tutto il testo (spezzare in parti con toni diversi ha tolto espressività: l'utente ha scelto la v1).
- **Regola dei silenzi**: suspense SOLO dove serve (dopo "…", prima delle svolte "ma/poi"); tutte le altre pause
  vanno accorciate, perché troppi silenzi rendono il Reel lento e la gente scorre via. Con `accorcia_silenzi.py`:
  pause normali al 50% (minimo 0,22 s), pause di suspense al 90%.
- Gemini a volte legge ad alta voce l'istruzione: controllare sempre con la trascrizione e tagliare prima della
  prima parola del copione (`trim_style`).

## VOCE UFFICIALE (scelta dall'utente l'8/12/2026) — usala SEMPRE per ogni voice-over
**Gemini TTS, voce `Algieba`, modello `gemini-3.8-flash-tts`, velocità 1.13** (`reels/assets/voice/voce_reel/settings.json`).
È il default di `speak.py` (basta non passare `--voice`/`--engine`):
`python3 .claude/skills/voice-clone/scripts/speak.py --file copione.txt -o voce.wav`
- Tutto il copione in UNA richiesta (intonazione coerente, quota del piano gratuito).
- Gemini a volte legge ad alta voce l'istruzione di stile: `speak.py` la taglia da solo con faster-whisper.
- Chiave: cloud = segreto di rete `generativelanguage.googleapis.com` (header `x-goog-api-key`); PC = variabile
  `GEMINI_API_KEY`. Mai scriverla nei file del repo (è pubblico).
- Campione approvato: `reels/output/voci_gemini/2_Algieba.m4a`. La vecchia voce Chatterbox è stata scartata.

Parla italiano, risposte brevi (l'utente è su Android). **Solo la voce dell'utente** o di persone che hanno dato
consenso esplicito: mai clonare voci di terzi, VIP o creator.

## 1. Estrai e profila la voce (gratis, locale)
```
python3 .claude/skills/voice-clone/scripts/extract_voice.py reels/input/<video>.mp4 --name <nome>
```
Crea `reels/assets/voice/<nome>/`: `full_clean.wav` (tutto il parlato pulito), `reference.wav` (i 10-20 s
migliori), `profile.json` (tono medio, estensione, velocità, pause, energia + parametri consigliati).
- Ascolta il risultato con l'utente: consegna `reference.wav` con `SendUserFile`.
- Servono almeno 30 s di parlato pulito, senza musica. Se il video ha musica sotto, dillo: la qualità cala.
  Più video = profilo migliore (lancia lo script su ognuno con nomi diversi e scegli il reference più pulito).

## 2. Tone of voice nel testo
La cadenza non dipende solo dal modello: scrivi i copioni **come parla l'utente**. Trascrivi i suoi video
(`reel-editor/scripts/transcribe.py`) e salva in `reels/assets/voice/<nome>/stile.md`: frasi tipiche, intercalari,
lunghezza delle frasi, dove fa le pause, se dà del tu. Usa punteggiatura per guidare il ritmo: virgole = pause brevi,
punto = pausa, "..." = esitazione, frasi brevi = più energia.

## 3. Genera il voice-over
```
python3 .claude/skills/voice-clone/scripts/speak.py --voice reels/assets/voice/<nome> --file copione.txt -o reels/input/voce.wav [--engine chatterbox|elevenlabs]
```
- `chatterbox` (default): open-source, gratis, locale, italiano (`--lang it`). Serve `pip install chatterbox-tts` e la
  rete aperta verso `huggingface.co` (scarica ~2 GB di pesi la prima volta). Su CPU impiega 2-6 volte la durata
  dell'audio. Regola: `--exaggeration` (0.3 calmo, 0.7 enfatico), `--cfg` (più basso = ritmo più lento e naturale
  con reference veloci), `--speed`.
- `elevenlabs`: a pagamento, il più naturale in italiano. Crea il clone istantaneo da `full_clean.wav` alla prima
  chiamata e salva `elevenlabs.json`. Chiave: `request_credential` per host `api.elevenlabs.io`, header `xi-api-key`
  (mai chiedere di incollarla in chat).
- In alternativa la skill `tts` (provider ElevenLabs con il `voice_id` del clone) per voice-over a scene con manifest.
Output: `voce.wav` + `voce.words.json` + `voce.srt`, già pronti per `reel-editor` (voiceover + captions) e per `ai-avatar talk`.

## Regole per il testo (evitano errori di pronuncia)
- Numeri, indirizzi, prezzi e sigle **scritti in lettere** ("via Garibaldi ottantasei", "seicentoquarantatré euro",
  "trenta centesimi al chilowattora"): le cifre vengono lette male o allucinate.
- Frasi brevi; punto alla fine di ogni frase; niente parentesi o simboli.
- Se l'audio sorgente ha musica sotto, prima separa la voce (`audio-separator` con modello
  `UVR-MDX-NET-Voc_FT.onnx`, scaricato da GitHub) e poi `extract_voice.py --denoise 0` sul file Vocals.
  ATTENZIONE: installare audio-separator aggiorna torch/setuptools e rompe Chatterbox; dopo l'uso ripristina con
  `pip install torch==2.6.0 torchaudio==2.6.0 torchvision==0.21.0 transformers==5.2.0 "setuptools<81"`.

## Pulizia e modello (lezioni dalla prima prova)
- Registrazioni da smartphone: SEMPRE `scripts/clean_voice.py in.wav out.wav` (DeepFilterNet3, pesi già in
  `models/`) sul campione di riferimento PRIMA di clonare, e di nuovo sull'uscita (`--atten 20`). Chatterbox copia
  anche stanza e rumore del campione. Install: `pip install --no-deps deepfilternet deepfilterlib loguru`.
- Chatterbox: usare il modello multilingue **V3** (`--t3 v3`, default). Il pacchetto PyPI 0.1.7 ha solo V2:
  installare il sorgente aggiornato con `pip install --no-deps git+https://github.com/resemble-ai/chatterbox`
  (o copiare `src/chatterbox` sopra il pacchetto installato).
- Limite noto: Chatterbox prende il timbro ma NON l'accento regionale (toscano) né la cadenza → per l'utente il
  risultato "non è la sua voce". Per una somiglianza vera usare ElevenLabs (Instant/Professional Voice Clone).
  La similarità misurata con il VoiceEncoder di Chatterbox non distingue questi casi (tutto ~0,85-0,9).

## Controllo qualità
Prima di consegnare: ascolta i primi secondi trascrivendoli (`transcribe.py`): parole sbagliate o allucinazioni
→ rigenera quella frase (abbassa exaggeration o cambia punteggiatura). Confronta durata/pause con `profile.json`.
