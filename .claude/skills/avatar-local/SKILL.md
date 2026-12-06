---
name: avatar-local
description: Avatar parlante GRATUITO in locale (nessun account, nessuna API) - fa parlare la foto dell'utente col labiale sincronizzato al voice-over, con SadTalker open-source su CPU. Usala quando l'utente vuole l'avatar/clone AI senza servizi a pagamento.
---

# Avatar locale gratuito (SadTalker)

Alternativa gratuita a `ai-avatar` (fal.ai, a pagamento). Codice in `vendor/SadTalker` (Apache-2.0, OpenTalker),
già patchato per Python 3.13 / numpy 2 / torchvision 0.21.

## Installazione (una volta per container)
```bash
cd .claude/skills/avatar-local/vendor/SadTalker && mkdir -p checkpoints gfpgan/weights
R=https://github.com/OpenTalker/SadTalker/releases/download/v0.0.2-rc
for f in mapping_00109-model.pth.tar mapping_00229-model.pth.tar SadTalker_V0.0.2_256.safetensors SadTalker_V0.0.2_512.safetensors; do curl -sL -o checkpoints/$f $R/$f; done
curl -sL -o gfpgan/weights/alignment_WFLW_4HG.pth https://github.com/xinntao/facexlib/releases/download/v0.1.0/alignment_WFLW_4HG.pth
curl -sL -o gfpgan/weights/detection_Resnet50_Final.pth https://github.com/xinntao/facexlib/releases/download/v0.1.0/detection_Resnet50_Final.pth
curl -sL -o gfpgan/weights/GFPGANv1.4.pth https://github.com/TencentARC/GFPGAN/releases/download/v1.3.0/GFPGANv1.4.pth
curl -sL -o gfpgan/weights/parsing_parsenet.pth https://github.com/xinntao/facexlib/releases/download/v0.2.2/parsing_parsenet.pth
pip install face_alignment kornia yacs pydub scikit-image facexlib safetensors imageio imageio-ffmpeg av resampy addict lmdb
# basicsr 1.4.2: setup.py rotto su py3.13 -> scarica sdist da PyPI, in get_version usa exec(..., ns) e ns['__version__'],
# pip install --no-build-isolation --no-deps . ; poi pip install --no-deps gfpgan
# e in basicsr/data/degradations.py: torchvision.transforms.functional_tensor -> torchvision.transforms.functional
```

## Uso
```bash
cd .claude/skills/avatar-local/vendor/SadTalker
python3 inference.py --driven_audio voce.wav --source_image reels/assets/avatar/base_negozio.png \
  --result_dir out --preprocess full --size 256 --still --enhancer gfpgan --cpu
```
- `--preprocess full` mantiene tutta la foto (sfondo del negozio) e anima solo il volto; `--still` = testa più ferma.
- Foto base pulita (senza logo/scritte): `reels/assets/avatar/base_negozio.png`.
- REGOLA FISSA: labiale sincronizzato all'audio. Mai accelerare/tagliare l'audio dopo; rimettere sempre l'audio originale
  sul video finale e controllare i fotogrammi su p/b/m.
- CPU: ~qualche minuto per 10 s. Qualità inferiore a fal.ai (movimento testa limitato).
