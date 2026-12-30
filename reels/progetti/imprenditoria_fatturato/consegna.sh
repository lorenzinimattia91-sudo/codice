#!/bin/bash
# unisce render + voce + suoni -> finale
O=../../output/imprenditoria_fatturato
ffmpeg -y -v error -i $O/render.mp4 -i assets/voce_ok.wav -i assets/sfx.wav -filter_complex "[1:a]apad[v];[v][2:a]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5,alimiter=limit=0.95[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart -t 59.8 $O/Reel_fatturato.mp4
