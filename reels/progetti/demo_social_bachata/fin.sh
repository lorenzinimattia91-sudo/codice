set -e
ffmpeg -v error -y -i a.wav -filter_complex "[0]asplit=3[a][b][c];[a]atrim=124.63333:129.8,asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st=4.867:d=0.3[x];[b]atrim=8.43333:113.46667,asetpts=PTS-STARTPTS,afade=t=in:d=0.15,afade=t=out:st=104.73:d=0.3[y];[c]atrim=169.7:178.53333,asetpts=PTS-STARTPTS,afade=t=in:d=0.15,afade=t=out:st=4.3:d=4.5:curve=qsin[z];[x][y][z]concat=n=3:v=0:a=1[o]" -map "[o]" mixa.wav
while ! grep -q done main.log; do pgrep -f 'up.py main' >/dev/null || exit 9; sleep 1; done
python3 up.py hook.mp4 2 10 3739:155 > hook.log 2>&1
python3 up.py close.mp4 8 18 5091:105 > close.log 2>&1
printf "file hook.mp4\nfile main.mp4\nfile close.mp4\nfile cta.mp4\n" > j.txt
ffmpeg -v error -y -f concat -i j.txt -i mixa.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart DEMO.mp4
echo FINITO
