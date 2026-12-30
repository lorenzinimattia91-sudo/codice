# Progetto Reel – Risparmia Facile Livorno

Per qualsiasi Reel, video, copione o voce fuori campo: usa PRIMA la skill `reel-studio`
(`.claude/skills/reel-studio/SKILL.md`): flusso, regole dell'utente, pipeline e setup.
Parla in italiano, risposte brevi (l'utente è da telefono).

Per i Reel della **scuola di ballo Sabor Latino Dance Experience** (bachata sensual, bachazouk): usa PRIMA la skill
`reel-ballo` (`.claude/skills/reel-ballo/SKILL.md`): setup, tono da maestro, voce Gemini Charon, montaggio
spezzoni di ballo + grafiche animate HyperFrames, consegna entro ~15 minuti, dati di performance.

Per i **video tutorial di ballo** (video grezzo + conteggio 1-8 a schermo, senza voce): usa PRIMA la skill
`reel-tutorial-ballo` (`.claude/skills/reel-tutorial-ballo/SKILL.md`), non `reel-ballo`. I numeri seguono il movimento, non la voce.

Per **TUTTI i prossimi Reel** (Risparmia Facile e Imprenditoria Fatta Semplice, con o senza faccia): usa anche la skill
`reel-virale` (`.claude/skills/reel-virale/SKILL.md`): format approvato con animazioni, motion blur e un suono per ogni
movimento. Guarda prima il reference `.claude/skills/reel-virale/references/reference-fatturato/` (video + provino).

## Voce Gemini da qualsiasi ambiente o repo
La chiave API NON è nel repo (repo pubblico) e non va mai messa in file, chat o zip.
- Ambiente consigliato: `codice` (la chiave è già salvata come network secret).
- Se sei in un altro ambiente/repo e la chiamata a `generativelanguage.googleapis.com` fallisce
  (401/403, "no rule allows host", chiave mancante): chiama SUBITO lo strumento `request_credential` con
  host `generativelanguage.googleapis.com`, header `x-goog-api-key`, nessun prefisso, tipo bearer.
  L'utente inserisce la chiave nel modulo sicuro una volta per quell'ambiente; poi riprova la chiamata.
- Nel codice manda sempre `x-goog-api-key: proxy` (valore finto, il proxy lo sostituisce).
- Sul PC: variabile d'ambiente `GEMINI_API_KEY`.
- Gli script stanno in `.claude/skills/reel-studio/scripts/` (tts_gemini.py ecc.): se lavori in un altro repo,
  copiali da `lorenzinimattia91-sudo/codice` (branch main).
