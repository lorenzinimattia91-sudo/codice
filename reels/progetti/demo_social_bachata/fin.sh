set -e
node cta2.js "@mattia_bachatasensual" c1 0 2 160 & node cta2.js "@mattia_bachatasensual" c1 1 2 160 & wait
ENC="-c:v libx264 -preset veryfast -crf 17 -maxrate 14M -bufsize 28M -bf 2 -g 60 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -video_track_timescale 15360"
ffmpeg -v error -y -framerate 30 -i c1/%04d.jpg -vf "scale=in_range=full:in_color_matrix=bt601:out_range=tv:out_color_matrix=bt709" $ENC cta.mp4
ffmpeg -v error -y -i in.mp4 -vn -ar 48000 -ac 2 a.wav
ffmpeg -v error -y -i a.wav -filter_complex "[0]asplit=3[a][b][c];[a]atrim=76.39:81.09,asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st=4.5:d=0.2[x];[b]atrim=8.43333:113.46667,asetpts=PTS-STARTPTS,afade=t=in:d=0.15,afade=t=out:st=104.73:d=0.3[y];[c]atrim=169.7:178.53333,asetpts=PTS-STARTPTS,afade=t=in:d=0.15,afade=t=out:st=4.3:d=4.5:curve=qsin[z];[x][y][z]concat=n=3:v=0:a=1[o]" -map "[o]" mixa.wav
while ! grep -q done main.log; do pgrep -f 'up.py main' >/dev/null || exit 9; sleep 1; done
python3 up.py hook.mp4 2 6 605:28,3782:28,2010:28,2376:57 > hook.log 2>&1
python3 up.py close.mp4 8 18 5091:105 > close.log 2>&1
printf "file hook.mp4\nfile main.mp4\nfile close.mp4\nfile cta.mp4\n" > j.txt
ffmpeg -v error -y -f concat -i j.txt -i mixa.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart DEMO.mp4
echo FINITO
