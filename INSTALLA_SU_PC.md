# Installazione sul PC (Claude Desktop / Claude Code in locale)

Questo pacchetto contiene tutte le skill e i preset usati nel cloud per i Reel di Risparmia Facile.

## Come usarlo

1. Estrai lo zip in una cartella, per esempio `Documenti/reel-studio`.
2. Apri Claude Desktop, scheda **Code**, e scegli quella cartella come progetto.
3. Incolla a Claude questo messaggio:

> Leggi INSTALLA_SU_PC.md e installa tutto quello che serve su questo PC, verificando ogni passo.

---

## Istruzioni per Claude (esegui in ordine, verifica ogni passo)

Le skill sono già nella cartella `.claude/skills/` e si caricano da sole quando apri il progetto.
Va installato solo il software di sistema.

### 1. Programmi di base

- **Node.js 20+**, per HyperFrames (animazioni ed export MP4). Verifica con `node -v`.
- **Python 3.11+**, verifica con `python --version`.
- **ffmpeg 6.1+**, nel PATH. Verifica con `ffmpeg -version`.
  - Windows: `winget install Gyan.FFmpeg`
  - Mac: `brew install ffmpeg`
- **Git**. Su Windows include Git Bash, che serve per gli script `.sh`.

### 2. Pacchetti Python

```
pip install faster-whisper requests numpy soundfile
```

### 3. HyperFrames

Il primo comando scarica la CLI fissata nel progetto:

```
node .claude/skills/hyperframes/scripts/plugin-cli.mjs --help
```

Serve anche un browser Chromium. HyperFrames lo usa per l'export; se lo chiede, segui il suo messaggio.

Prova: in `reels/progetti/storia_comparatore` esegui

```
python build.py
node ../../../.claude/skills/hyperframes/scripts/plugin-cli.mjs check
```

### 4. Voce con Gemini (consigliata)

La chiave API **non** è nello zip, e così deve restare.

1. Crea o copia la chiave da https://aistudio.google.com/apikey.
2. Impostala come variabile d'ambiente del PC con il nome `GEMINI_API_KEY`.
   - Windows: Start, cerca "variabili d'ambiente", **Nuova**.
   - Mac/Linux: `export GEMINI_API_KEY=...` in `~/.zshrc` o `~/.bashrc`.
3. Riavvia Claude Desktop.

Uso:

```
python .claude/skills/voice-clone/scripts/speak.py --engine gemini --gemini-voice Algieba ...
```

Le altre opzioni sono descritte in `.claude/skills/voice-clone/SKILL.md`.

Voce ufficiale scelta: **Algieba**, modello `gemini-3.8-flash-tts`.

Nota: un'istruzione di stile lunga viene letta ad alta voce. Usa la frase breve in inglese già impostata in `speak.py`.

### 5. Avatar gratuito (facoltativo, pesante)

Servono circa 2,5 GB di modelli e circa 3 GB di librerie (PyTorch).

- Windows: usa **WSL (Ubuntu)** oppure Git Bash.
- Comando: `bash .claude/skills/avatar-local/setup.sh`
- Scarica da solo i pesi di SadTalker e GFPGAN e applica le patch.
- Prima serve PyTorch: `pip install torch torchvision torchaudio`.

### 6. Verifica finale

Chiedi a Claude: "Rigenera il Reel storia_comparatore con la voce Algieba".

---

### 7. Reel modello "perfetto" (approvato 8/12/2026)

`reels/progetti/storia_comparatore/` contiene già tutto: voce Algieba, logo, foto del proprietario, recensioni,
foto del negozio e CTA WhatsApp.

Per rigenerarlo:

```
cd reels/progetti/storia_comparatore
python build.py
node ../../../.claude/skills/hyperframes/scripts/plugin-cli.mjs render -o finale.mp4 -q delivery
```

Le regole complete per i nuovi Reel sono in `reels/presets/STORYTELLING.md`, sezione "VERSIONE APPROVATA".

### 8. Copioni storytelling (scrittura, prima del video)

Chiedi a Claude: "Scrivimi 3 storytelling per il negozio" oppure "riscrivi questo copione con il metodo virale".
Claude usa due skill:
- `storytelling-negozio`: chi è il negozio, recensioni vere, oltre 60 storie vere di consumatori
  (`references/storie-vere.md`), dolori per luce/gas, fibra, SIM, Sky/DAZN, SPID; regole su cosa non dire.
- `reel-virali`: come scrivere gancio, sequenza "ma/quindi", rilanci, finale e CTA; formati CON la faccia e SENZA
  faccia; come leggere le statistiche. Fonti in `references/fonti.md`.
I copioni vengono salvati in `reels/copioni/` e vanno approvati da Mattia prima di fare il video.

## Contenuto

- `.claude/skills/`: tutte le skill, tra cui hyperframes, reel-editor, voice-clone, avatar-local, ffmpeg-skill, media-use e tts.
- `.claude/skills/storytelling-negozio/` e `.claude/skills/reel-virali/`: scrittura dei copioni.
- `reels/copioni/`: i copioni già scritti, da approvare.
- `reels/presets/`: lo stile **STORYTELLING** e i preset faceless.
- `reels/progetti/storia_comparatore/`: il Reel del comparatore. `build.py` contiene scene e grafiche, `voce.words.json` i tempi delle parole.
- `reels/progetti/storia_fibra/` ("La casa nuova") e `reels/progetti/storia_codice/` ("Il codice"): Reel senza faccia
  approvati, con grafiche (`gfx_casa.py`, `gfx_codice.py`) e mix suoni/musica (`mix_sfx.py`).
- `reels/progetti/faccia_simone/`: Reel con la faccia approvato. `taglio.py` taglia il grezzo e velocizza,
  `build.py` monta grafiche, scene a tutto schermo e sottotitoli. Il video grezzo va rimesso in `reels/input/faccia1/grezzo.mp4`.
- `CLAUDE.md` / `.claude/settings.json`, se presenti: le regole del progetto.

## Regole del progetto

- **Sequenza a 3 approvazioni** per ogni Reel: copione (o copione di montaggio) in chat → voce/audio → scene in chat.
- Regole di voce, silenzi, suoni, tagli, volto e qualità: `reels/presets/STORYTELLING.md`,
  `reels/presets/grezzi-parlati/STILE.md`, `.claude/skills/voice-clone/SKILL.md`,
  `.claude/skills/storytelling-negozio/references/stile-mattia.md`.

- Mai inventare recensioni o testimonianze presentate come vere.
- Mai citare o denigrare aziende reali.
- Avatar e voce clonata solo dell'utente.
- Chiavi API solo nelle variabili d'ambiente o nei segreti, mai nei file del progetto.
