#!/usr/bin/env bash
# Installa avatar-local (SadTalker) e la voce Kokoro: pesi modelli + dipendenze. Idempotente.
# Uso: bash .claude/skills/avatar-local/setup.sh   (dalla radice del repo o da qualsiasi cartella)
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
ST="$HERE/vendor/SadTalker"
mkdir -p "$ST/checkpoints" "$ST/gfpgan/weights"
dl() { [ -s "$2" ] || curl -sL --retry 3 -o "$2" "$1"; }
R=https://github.com/OpenTalker/SadTalker/releases/download/v0.0.2-rc
for f in mapping_00109-model.pth.tar mapping_00229-model.pth.tar SadTalker_V0.0.2_256.safetensors SadTalker_V0.0.2_512.safetensors; do
  dl "$R/$f" "$ST/checkpoints/$f"
done
dl https://github.com/xinntao/facexlib/releases/download/v0.1.0/alignment_WFLW_4HG.pth "$ST/gfpgan/weights/alignment_WFLW_4HG.pth"
dl https://github.com/xinntao/facexlib/releases/download/v0.1.0/detection_Resnet50_Final.pth "$ST/gfpgan/weights/detection_Resnet50_Final.pth"
dl https://github.com/TencentARC/GFPGAN/releases/download/v1.3.0/GFPGANv1.4.pth "$ST/gfpgan/weights/GFPGANv1.4.pth"
dl https://github.com/xinntao/facexlib/releases/download/v0.2.2/parsing_parsenet.pth "$ST/gfpgan/weights/parsing_parsenet.pth"

pip install -q face_alignment kornia yacs pydub scikit-image facexlib safetensors imageio imageio-ffmpeg av resampy addict lmdb
if ! python3 -c "import basicsr" 2>/dev/null; then
  T=$(mktemp -d)
  U=$(curl -s https://pypi.org/pypi/basicsr/1.4.2/json | python3 -c "import json,sys;print([u['url'] for u in json.load(sys.stdin)['urls'] if u['url'].endswith('.tar.gz')][0])")
  curl -sL "$U" -o "$T/bs.tgz" && tar xzf "$T/bs.tgz" -C "$T"
  python3 - "$T/basicsr-1.4.2/setup.py" <<'EOF'
import sys; p=sys.argv[1]; s=open(p).read()
s=s.replace("exec(compile(f.read(), version_file, 'exec'))\n    return locals()['__version__']","ns={}\n        exec(compile(f.read(), version_file, 'exec'), ns)\n    return ns['__version__']")
open(p,'w').write(s)
EOF
  (cd "$T/basicsr-1.4.2" && pip install -q --no-build-isolation --no-deps .)
  pip install -q --no-deps gfpgan
fi
F=$(python3 -c "import importlib.util as u;print(u.find_spec('basicsr').submodule_search_locations[0])")/data/degradations.py
sed -i 's/torchvision.transforms.functional_tensor/torchvision.transforms.functional/' "$F"

# voce gratuita Kokoro (italiano): serve espeak-ng
command -v espeak-ng >/dev/null || (apt-get update -q && apt-get install -y -q espeak-ng) >/dev/null 2>&1 || true
pip install -q --no-deps kokoro misaki
pip install -q phonemizer-fork espeakng-loader num2words loguru soundfile spacy jinja2
echo "avatar-local pronto"
