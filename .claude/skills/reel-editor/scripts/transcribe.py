#!/usr/bin/env python3
"""Word-level transcription -> words.json (for animated captions) + .srt

Usage: python3 transcribe.py video_or_audio [--lang it] [--model small]

Needs `pip install faster-whisper` and network access to huggingface.co
(the first run downloads the model). If the host is blocked, write the
script text by hand and use captions.script in the plan instead.
"""
import argparse, json, os, sys

ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("--lang", default="it"); ap.add_argument("--model", default="small")
a = ap.parse_args()
try:
    from faster_whisper import WhisperModel
except ImportError:
    sys.exit("pip install faster-whisper")
model = WhisperModel(a.model, device="cpu", compute_type="int8")
import subprocess, numpy as np
pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", a.src, "-vn", "-ac", "1", "-ar", "16000",
                      "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout
audio = np.frombuffer(pcm, dtype=np.float32)
segs, _ = model.transcribe(audio, language=a.lang, word_timestamps=True, vad_filter=True)
words, srt = [], []
for i, s in enumerate(segs, 1):
    for w in s.words:
        words.append({"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)})
    f = lambda t: f"{int(t//3600):02d}:{int(t%3600//60):02d}:{int(t%60):02d},{int(t*1000%1000):03d}"
    srt.append(f"{i}\n{f(s.start)} --> {f(s.end)}\n{s.text.strip()}\n")
base = os.path.splitext(a.src)[0]
json.dump(words, open(base + ".words.json", "w"), ensure_ascii=False, indent=1)
open(base + ".srt", "w").write("\n".join(srt))
print(f"{len(words)} parole -> {base}.words.json / {base}.srt")
