#!/usr/bin/env python3
"""Ritaglia dalle clip sorgente (reels/input/identita/cN.mp4) solo i pezzi usati -> assets/clips/segK.mp4 (senza audio)."""
import subprocess, concurrent.futures as cf
src = open("build.py").read()
ns = {"WHITE": "", "GOLD": "", "RED": "", "GREY": ""}
exec(src[src.index("TOTAL ="):src.index("FX = {")], ns)
jobs = []
for k, sc in enumerate(ns["SCENES"]):
    if sc[0] != "clip": continue
    _, a, b, cn, ms, rate, *_ = sc
    jobs.append((k, cn, ms, round((b - a) * rate + 0.3, 2)))
def cut(j):
    k, cn, ms, d = j
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ms), "-i", f"../../../input/identita/c{cn}.mp4", "-t", str(d), "-an",
                    "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,eq=contrast=1.06:saturation=1.08",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-g", "15", "-pix_fmt", "yuv420p", f"assets/clips/seg{k}.mp4"], check=True)
    return k
with cf.ThreadPoolExecutor(6) as ex: print(sorted(ex.map(cut, jobs)))
