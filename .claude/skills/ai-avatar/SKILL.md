---
name: ai-avatar
description: Crea il clone AI video dell'utente da una sua foto - cambia outfit e sfondo su richiesta, lo fa muovere e parlare in modo naturale con il labiale sincronizzato al voice-over (anche la voce clonata). Anche lip-sync di un video reale su un nuovo audio. Usala per "animami la foto", "fammi parlare", "clone AI", "avatar", "cambiami vestito/sfondo", "sincronizza il labiale".
---

# AI Avatar

Parla italiano, brevi aggiornamenti. **Solo il volto dell'utente** (o di chi ha dato consenso esplicito): niente
volti di terzi, personaggi pubblici, minori; niente contenuti sessuali o ingannevoli (es. far dire a qualcuno cose
che non ha detto per spacciarle per vere).

## REGOLA FISSA DELL'UTENTE: labiale SEMPRE sincronizzato all'audio
- L'avatar parla solo con modelli che generano il movimento della bocca DALL'AUDIO (`talk` = OmniHuman, `lipsync`).
  Mai usare clip `animate` (immagine→video senza audio) con la voce sopra quando si vede la bocca che parla:
  quelle servono solo per scene dove l'avatar non parla (o la bocca non è visibile).
- In montaggio l'audio della voce deve restare lo stesso file usato per generare il video: niente `speed`,
  niente tagli solo audio o solo video sui pezzi parlati (taglia sempre video+audio insieme, `cover` solo con b-roll
  che non mostrano la bocca dell'avatar).
- Controllo prima di consegnare: estrai 6-8 fotogrammi nei punti con consonanti chiuse (p, b, m) usando i tempi di
  `transcribe.py` e verifica che la bocca sia chiusa lì; se è sfasato rigenera o correggi l'offset (`-itsoffset`).

## Perché un servizio esterno
Animare una foto in modo realistico richiede modelli video su GPU: questo container ha solo CPU. Si usa **fal.ai**
(paga a consumo, ~0,15 $/s di video per OmniHuman; controlla i prezzi attuali su fal.ai/models prima di lanciare
render lunghi e avvisa l'utente del costo stimato). Requisiti:
- `pip install fal-client`
- rete: `fal.run`, `queue.fal.run`, `rest.alpha.fal.ai`, `v3.fal.media`, `fal.media`
- chiave: `request_credential` per host `queue.fal.run` (e `fal.run`), header `Authorization`, prefix `Key`

## Dai video reali dell'utente (metodo preferito)
L'utente manda suoi video veri in cui parla. Da questi:
- **voce**: `voice-clone/scripts/extract_voice.py` (timbro + profilo di cadenza);
- **immagine**: `scripts/best_frames.py <video...> -o reels/assets/avatar/candidati` → guarda `candidati.jpg`,
  scegli 1-3 fotogrammi frontali, nitidi, bocca chiusa → `prep` → base dell'avatar;
- **stile comunicativo**: guarda fotogrammi ogni 0,5 s e la trascrizione e scrivi `reels/assets/avatar/persona.md`:
  gesti tipici (mani aperte, indice alzato, conteggio con le dita…), espressioni (sopracciglia, sorriso, sguardo),
  ritmo dei movimenti della testa, postura, energia, intercalari. Riusa queste descrizioni nel `--prompt` di
  `talk` (es. "spiega con le mani aperte all'altezza del petto, alza l'indice sui punti chiave, sorriso leggero,
  movimenti di testa piccoli e frequenti") e nello `stile.md` della voce;
- **massimo realismo**: per frasi nuove su riprese vere usa `lipsync` (video reale dell'utente + nuova voce):
  gesti ed espressioni restano i suoi.

## Flusso
1. **Foto**: l'utente carica 1-3 foto in `reels/input/` (frontale, viso ben illuminato, spalle visibili, bocca chiusa
   o sorriso leggero, niente occhiali da sole). Guarda le foto, scegli la migliore, poi:
   `python3 .claude/skills/ai-avatar/scripts/avatar.py prep reels/input/foto.jpg -o reels/assets/avatar/base.png`
2. **Look (opzionale)**: outfit / sfondo / luce, descritti in modo concreto:
   `avatar.py edit reels/assets/avatar/base.png "giacca di jeans su t-shirt bianca, sfondo studio podcast con luci calde sfocate" -o reels/assets/avatar/look_podcast.png --n 2`
   `--ref vestito.jpg` per copiare un capo preciso. Mostra il risultato all'utente e verifica che il viso sia identico
   prima di animare (rigenera se no). Salva i look approvati in `reels/assets/avatar/` per riusarli.
3. **Voce**: voice-over da `voice-clone` (voce ufficiale `voce_reel`) (`reels/input/voce.wav`) o registrato dall'utente.
4. **Anima + lip-sync**:
   `avatar.py talk reels/assets/avatar/look_podcast.png reels/input/voce.wav -o reels/input/avatar.mp4 --prompt "parla alla camera in modo naturale ed energico, gesti leggeri delle mani, piccoli movimenti della testa"`
   L'audio lungo viene diviso nelle pause (`--max-chunk`, default 28 s) e riunito sull'audio originale: il labiale
   resta sincronizzato. Il prompt guida gesti ed emozione: abbinalo al `profile.json` della voce (espressivo vs calmo).
5. **Montaggio**: passa `reels/input/avatar.mp4` al template `clone_ai.json` della skill `reel-editor` (zoom alternati,
   b-roll con `cover`, sottotitoli da `voce.words.json`).

## Lip-sync di un video reale
`avatar.py lipsync reels/input/mio_video.mp4 reels/input/voce_nuova.wav -o reels/input/sync.mp4`
Utile per correggere una frase o tradurre un video mantenendo la tua faccia vera.

## Note
- I model id stanno in `MODELS` dentro `avatar.py`; con `--model` puoi provarne altri (es.
  `fal-ai/bytedance/omnihuman` versione base, più economica). Se un modello cambia schema, leggi la sua pagina API su
  fal.ai e adatta gli argomenti.
- Controlla sempre il risultato (fotogrammi + ascolto) prima di consegnarlo: mani deformate, denti strani o labiale
  fuori sync → rigenera quella parte con un'altra foto o un prompt più calmo.
