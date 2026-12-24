# Setup: ambiente, connettori, pacchetti

## Ambiente cloud (Claude Code sul web / app)
- Usa l'ambiente **`codice`** (personale) con il repo `lorenzinimattia91-sudo/codice`.
  Se una sessione parte sull'ambiente `Default`, la voce Gemini non funziona: avvia la sessione scegliendo `codice`.
- Rete: illimitata. **Network secret** salvati sull'ambiente (il valore non si vede mai, il proxy lo inserisce):
  | Host | Header | A cosa serve |
  |---|---|---|
  | `generativelanguage.googleapis.com` | `x-goog-api-key` | voce Gemini TTS (obbligatorio) |
  | `queue.fal.run` | `Authorization` | avatar/clone a pagamento (opzionale, skill `ai-avatar`) |
  Nel codice si manda un valore finto (`x-goog-api-key: proxy`): il proxy lo sostituisce con la chiave vera.
  Se manca (sessione su un altro ambiente o repo): usa SUBITO `request_credential` con host
  `generativelanguage.googleapis.com`, header `x-goog-api-key`, nessun prefisso. L'utente la inserisce una volta
  nel modulo sicuro di quell'ambiente. Mai chiedere la chiave in chat, mai scriverla nel repo (è pubblico).
- Setup script dell'ambiente (già salvato):
  ```
  pip install -q faster-whisper librosa fal-client requests
  bash codice/.claude/skills/avatar-local/setup.sh   # SadTalker + Kokoro, pesi facexlib
  ```
- Già presenti nel container: ffmpeg, Node, Chromium + Playwright (non reinstallare), Python 3, torch, opencv, Pillow.
- HyperFrames: `node /home/user/codice/.claude/skills/hyperframes/scripts/plugin-cli.mjs` (check, snapshot, render).

## Connettori claude.ai (facoltativi, si attivano da claude.ai → Impostazioni → Connettori)
| Connettore | Uso nei Reel | Necessario? |
|---|---|---|
| GitHub (app Claude) | leggere/salvare il repo, push del branch | **Sì** |
| Canva | grafiche/copertine, upscale immagini, export design | facoltativo |
| Gmail | solo se l'utente chiede di mandare/leggere mail | no |
| Claude Docs / Artifacts | documenti o pagine da condividere (es. copioni lunghi) | no |
| Abracadabrax video/song | genera clip o musica AI a crediti: chiedere conferma prima di spendere | facoltativo |
Non usare connettori per pubblicare sui social: l'utente pubblica a mano.

## Sul PC (versione desktop, `reels/output/reel-studio-pc.zip`)
- Variabile d'ambiente `GEMINI_API_KEY` impostata dall'utente (mai dentro lo zip).
- ffmpeg, Python 3.10+, Node 20+, `pip install faster-whisper requests pillow`.

## Perché le skill siano disponibili in ogni sessione nuova
Le skill stanno in `.claude/skills/` del repo: una sessione nuova le carica dal **branch main**.
Il lavoro si fa sul branch `claude/...`; quando l'utente approva, si unisce in `main` (pull request).
