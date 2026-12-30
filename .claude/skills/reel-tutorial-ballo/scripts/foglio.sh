#!/bin/bash
# foglio.sh src.mp4 inizio durata(max ~5) out.jpg : 8 fotogrammi al secondo con i secondi del video originale
set -e
ffmpeg -v error -y -ss "$2" -t "$3" -copyts -i "$1" -vf "fps=8,scale=220:-2,drawtext=text='%{pts\:flt}':fontsize=22:fontcolor=yellow:box=1:boxcolor=black:x=4:y=4,tile=10x4" -frames:v 1 "$4"
