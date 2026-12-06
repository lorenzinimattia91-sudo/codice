---
name: voice-clone
description: Clona la voce dell'utente (timbro, cadenza, tono, pause) partendo dall'audio di un suo video e genera voice-over in italiano con quella voce. Usala per "clona la mia voce", "fammi la voce", "voice over con la mia voce", "leggi questo copione con la mia voce", "estrai l'audio dal mio video".
---

# Voice Clone

## VOCE UFFICIALE (scelta dall'utente) — usala SEMPRE per ogni voice-over
`reels/assets/voice/voce_reel/` (campione + `settings.json`: Chatterbox V3, exaggeration 0.55, cfg 0.5, pulizia
DeepFilterNet in uscita). L'utente l'ha approvata ("bellissima") anche se non è identica alla sua: va usata per
Reel faceless e avatar finché lui non dice diversamente. È il default di `speak.py` (basta non passare `--voice`):
`python3 .claude/skills/voice-clone/scripts/speak.py --file copione.txt -o reels/input/voce.wav`
Riferimento d'ascolto: `voce_reel/esempio_approvato.wav`.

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
