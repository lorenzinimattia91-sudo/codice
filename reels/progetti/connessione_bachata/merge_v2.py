#!/usr/bin/env python3
"""Versione 2: inserisce gfx_v2/gfx.mp4 nel reel v1 al posto delle schermate di solo testo (audio invariato)."""
import subprocess, sys
sys.path.insert(0, "gfx_v2")
CARDS = [(2.2, 4.35), (9.0, 5.2), (14.2, 3.0), (23.6, 7.1), (37.7, 6.5), (53.2, 4.8), (62.4, 2.6), (76.6, 3.0), (93.8, 2.6), (96.4, 4.2)]
V1, GFX, OUT = "../../output/connessione_bachata.mp4", "gfx_v2/gfx.mp4", "../../output/connessione_bachata_v2.mp4"
f, g, last = [], 0.0, "0:v"
for k, (a, d) in enumerate(CARDS):
    f.append(f"[1:v]trim={g:.3f}:{g + d:.3f},setpts=PTS-STARTPTS+{a}/TB[g{k}]")
    f.append(f"[{last}][g{k}]overlay=enable='between(t,{a},{a + d - 0.02})':eof_action=pass[o{k}]")
    last, g = f"o{k}", g + d
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", V1, "-i", GFX, "-filter_complex", ";".join(f), "-map", f"[{last}]",
                "-map", "0:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-maxrate", "6M", "-bufsize", "12M",
                "-c:a", "copy", "-movflags", "+faststart", OUT], check=True)
print(OUT)
