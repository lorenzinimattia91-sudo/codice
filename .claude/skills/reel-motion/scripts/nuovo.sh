#!/bin/bash
# crea un progetto: nuovo.sh reels/progetti/<nome>
set -e; D=${1:?cartella del progetto}; [ -e "$D" ] && { echo "esiste gia: $D"; exit 1; }
mkdir -p "$(dirname "$D")"; cp -r "$(cd "$(dirname "$0")/.." && pwd)/modello" "$D"
printf 'assets/*.wav\nassets/*.json\n*.raw\n*.wav\nindex.html\n' > "$D/.gitignore"; echo "ok: $D"
