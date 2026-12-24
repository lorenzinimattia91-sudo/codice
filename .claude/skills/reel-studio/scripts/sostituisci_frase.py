"""Sostituisce UNA frase nel voice-over senza rifare tutta la voce.
1) genera solo la frase nuova:  python3 tts_gemini.py Algieba "<stile>" nuova nuova.txt   (-> nuova.wav)
2) trascrivi.py nuova.wav  -> guarda a che secondo inizia la prima parola della frase (lo stile viene letto prima!)
3) python3 sostituisci_frase.py voce.wav DA A nuova.wav INIZIO_FRASE out.wav [atempo=1.16]
   DA/A = secondi della frase vecchia da togliere (tagliare nelle pause, vedi voce.wav.json)
La frase nuova riceve lo stesso trattamento della voce intera: pause strette, atempo, highpass, loudnorm -15."""
import sys, subprocess
voce, da, a, nuova, ini, out = sys.argv[1:7]
at = sys.argv[7] if len(sys.argv) > 7 else "1.16"
P = (f"silenceremove=stop_periods=-1:stop_duration=0.14:stop_threshold=-38dB,atempo={at},highpass=f=70,"
     "loudnorm=I=-15:TP=-1.5,afade=t=in:d=0.03,areverse,silenceremove=start_periods=1:start_threshold=-40dB,areverse,apad=pad_dur=0.15")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", ini, "-i", nuova, "-af", P, "-ar", "24000", "-ac", "1", out + ".frase.wav"], check=True)
M = "aformat=sample_rates=24000:channel_layouts=mono"
fc = (f"[0:a]atrim=0:{da},afade=t=out:st={float(da)-0.06}:d=0.06,asetpts=PTS-STARTPTS,{M}[x];[1:a]{M}[y];"
      f"[0:a]atrim={a},asetpts=PTS-STARTPTS,{M}[z];[x][y][z]concat=n=3:v=0:a=1")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", voce, "-i", out + ".frase.wav", "-filter_complex", fc, out], check=True)
print("ok ->", out, "  ora ritrascrivi e sposta i tempi delle scene DOPO la frase")
