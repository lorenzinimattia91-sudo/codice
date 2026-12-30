"""Trascrive in italiano con tempi parola per parola (faster-whisper, CPU).
Uso: python3 trascrivi.py file1.wav [file2.wav ...]  -> scrive file.wav.json = [[parola, inizio, fine], ...]"""
import sys, subprocess, json
import numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small", compute_type="int8")
for f in sys.argv[1:]:
    a = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
    x = np.frombuffer(a, np.int16).astype(np.float32) / 32768
    segs, _ = m.transcribe(x, language="it", word_timestamps=True)
    W = [(w.word.strip(), round(w.start, 2), round(w.end, 2)) for s in segs for w in s.words]
    json.dump(W, open(f + ".json", "w"), ensure_ascii=False)
    print("==", f); print(" ".join(f"{w[0]}@{w[1]}" for w in W))
