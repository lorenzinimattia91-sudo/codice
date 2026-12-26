# Demo Social Bachata Toscana, Reel < 2 min
Hook (pezzo REALE e continuo, 178,67-184,20 s, giri veloci) -> corpo continuo da 8,43 s (fotogramma 253) -> chiusura (giri a una mano + frustata + posa, 138,77-143,77 s, dissolvenza solo a posa finita) -> CTA.
- **Regola dell'utente sull'hook:** un solo pezzo reale di ballo di 4-6 s, mai una somma di spezzoni, e deve essere il tratto PIU' dinamico (`energia.py` aiuta a trovarlo): giri veloci o sequenza scenica, partenza gia' dal climax, mai troncata prima che finisca; poi dissolvenza e corpo senza tagli.
- Musica a ~128,05 bpm: i giunti cadono a distanza di battiti interi (0,4686 s).
- `up.py`: upscale AI su CPU (OpenVINO bf16 + realesr-animevideov3, pesi da github xinntao/Real-ESRGAN in `dl/`), ~5 fps.
- `cta2.html`/`cta2.js`: finale fine, firma in corsivo Pinyon Script. L'utente ha bocciato la versione dorata enorme: "fine, luxury, non pacchiana".
- `fin.sh`: monta tutto (serve `in.mp4`, non nel repo).
- **IMPORTANTE, qualita':** i video allegati in chat arrivano ricompressi (122 MB -> 27 MB, 720p). Farsi mandare un link Google Drive. Dal file vero: `hq.sh` (nessun upscale, solo montaggio) e `ver2.sh` (controllo sync e SSIM). `up.py`/`fin.sh` erano per la versione compressa.
- L'utente ha bocciato la chiusura lenta (inginocchiata): anche il secondo hook va dinamico come il primo e NON deve comparire nel corpo.
- Copertina: l'utente ha preferito quella dinamica col casque' (`cover2.py`, 67,53 s) al ritratto con sguardo in camera (`cover.py`).
- Copertina 4K: `upc.py gen` (Real-ESRGAN general, ingresso 720x1280: il piu' fedele ai volti) poi `cover4k.py` e `cover4k.js`.
