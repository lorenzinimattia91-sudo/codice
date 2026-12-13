#!/bin/bash
# toglie dal reel finito "la connessione, e la connessione non è una sola" (11.15-13.58 s), video e audio insieme
A=11.15; B=13.58
ffmpeg -y -loglevel error -i ../../output/connessione_bachata_v2.mp4 \
 -vf "select='not(between(t,$A,$B))',setpts=N/FRAME_RATE/TB" \
 -af "aselect='not(between(t,$A,$B))',asetpts=N/SR/TB" \
 -c:v libx264 -preset veryfast -crf 23 -maxrate 6M -bufsize 12M -c:a aac -b:a 192k -movflags +faststart \
 ../../output/connessione_bachata_v3.mp4
