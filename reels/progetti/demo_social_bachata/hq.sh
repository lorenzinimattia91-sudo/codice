# Montaggio dal file originale (hq.mp4, 1080x1920 HEVC): nessun upscale, una sola codifica
set -e
# i timestamp audio dell'originale sono dilatati di 77 ms su 194,8 s: ricampiono per rispettarli (sync esatto)
ffmpeg -v error -y -i hq.mp4 -vn -af "asetrate=44082.5,aresample=48000:resampler=swr:filter_size=64" -c:a pcm_s24le ahq.wav
O="-ss 178.7293 -i hq.mp4 -ss 8.4293 -i hq.mp4 -ss 169.7293 -i hq.mp4"
ffmpeg -v error -stats_period 5 -progress prog.txt -y $O -i cta.mp4 -i ahq.wav -filter_complex "
[0:v]trim=end_frame=166,setpts=N/30/TB,fade=t=in:s=0:n=2,fade=t=out:s=156:n=10[a];
[1:v]trim=end_frame=3151,setpts=N/30/TB,fade=t=in:s=0:n=9,fade=t=out:s=3141:n=10[b];
[2:v]trim=end_frame=105,setpts=N/30/TB,fade=t=in:s=0:n=8,fade=t=out:s=87:n=18[c];
[3:v]setpts=N/30/TB[d];[a][b][c][d]concat=n=4:v=1:a=0,fps=30,format=yuv420p[v];
[4:a]asplit=3[p][q][r];
[p]atrim=178.73333:184.26667,asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st=5.233:d=0.3[x];
[q]atrim=8.43333:113.46667,asetpts=PTS-STARTPTS,afade=t=in:d=0.15,afade=t=out:st=104.73:d=0.3[y];
[r]atrim=169.73333:178.56667,asetpts=PTS-STARTPTS,afade=t=in:d=0.15,afade=t=out:st=4.3:d=4.5:curve=qsin[z];
[x][y][z]concat=n=3:v=0:a=1[o]" -map "[v]" -map "[o]" -c:v libx264 -preset medium -crf 15 -maxrate 30M -bufsize 60M -profile:v high -g 60 -bf 2 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 320k -movflags +faststart HQ.mp4
echo FINITO
