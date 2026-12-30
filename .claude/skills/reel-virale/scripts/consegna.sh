#!/bin/bash
# unisce video, voce e suoni: consegna.sh render.mp4 finale.mp4 (dalla cartella del progetto)
set -e; T=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")
ffmpeg -y -v error -i "$1" -i assets/voce.wav -i assets/sfx.wav -filter_complex "[1:a]apad[v];[v][2:a]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5,alimiter=limit=0.95[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart -t "$T" "$2"; echo "ok $2 ($T s)"
