#!/bin/bash
# render.sh cartella_progetto cartella_lavoro output.mp4 : render completo senza audio + foglio di controllo
set -e
rm -f "$2"/seg*.mp4   # segmenti del render precedente
python3 -B "$1/build.py" "$2"
mkdir -p "$(dirname "$3")"
ffmpeg -v error -y -f concat -safe 0 -i "$2/l.txt" -c copy -an -movflags +faststart "$3"
ffmpeg -v error -y -i "$3" -vf "fps=2,scale=170:-1,tile=11x5" -frames:v 1 "$2/controllo.jpg"
ffprobe -v error -show_entries stream=codec_type,width,height:format=duration -of csv "$3"
