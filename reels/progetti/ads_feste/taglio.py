import os, json, subprocess
import numpy as np
"""Reel ADS festività: monta 7 spezzoni grezzi (reels/input/ads_feste/cN.mp4) nell'ordine approvato,
taglia i silenzi interni (> 0.40 s sotto -40 dB), velocizza 1.2x, pulisce video e voce.
Scrive taglio.mp4 (1080x1920) e taglio.words.json (parole con tempi nuovi)."""
IN = "../../input/ads_feste/"
SPEED, SR = 1.2, 16000
# (clip, blocco, inizio, fine) in secondi del grezzo
PLAN = [("c1", "tre", 2.95, 12.85), ("c2", "chiusura", 0.0, 17.35), ("c3", "offerte", 2.98, 14.35),
        ("c4", "offerte", 0.0, 9.95), ("c5", "offerte", 0.0, 15.25), ("c6", "reperibile", 0.0, 21.35),
        ("c7", "finale", 0.0, 6.15)]
FIX = {"credipasta": "Credipass", "922": "22", "'offerta": "'offerta", "Tolti": "In tutti", "garibaldi": "Garibaldi",
       "risparmia": "Risparmia", "facile": "Facile", "'urgenza": "'urgenza", "whatsapp": "WhatsApp", "del": "",
       "-4188": "418", "-563": "8563", "'Ivone": "Livorno", "all": "a", "9": ""}
def rms_of(f):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                                     capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    hop = SR // 100
    return np.sqrt(np.convolve(a ** 2, np.ones(hop) / hop, "same"))[::hop]
segs, words_out, t_new, CUTS = [], [], 0.0, []
for clip, blk, s, e in PLAN:
    src = IN + clip + ".mp4"; W = json.load(open(src + ".json")); rms = rms_of(src)
    q = rms < 10 ** (-40 / 20); SIL = []; i = 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]: j += 1
            if (j - i) * .01 > 0.40: SIL.append((i * .01 + .13, j * .01 - .13))
            i = j
        else: i += 1
    # bordi: inizio = fine del silenzio che lo contiene, fine = inizio del silenzio successivo
    for x, y in SIL:
        if x <= s < y: s = y
        if x < e <= y + .13: e = min(e, x)
    parts, cur = [], s
    for x, y in SIL:
        if x > s and y < e: parts.append((cur, x)); cur = y
    parts.append((cur, e))
    for ps, pe in parts:
        if pe - ps < 0.1: continue
        segs.append((src, ps, pe))
        for w, ws, we in W:
            if ps - .05 <= ws < pe:
                txt = FIX.get(w, w)
                if txt: words_out.append(dict(w=txt, s=round(t_new + (max(ws, ps) - ps) / SPEED, 3),
                                             e=round(t_new + (min(we, pe) - ps) / SPEED, 3), blk=blk, clip=clip))
        t_new += (pe - ps) / SPEED
    CUTS.append(round(t_new, 3))
json.dump(CUTS, open("taglio.cuts.json", "w")); json.dump(words_out, open("taglio.words.json", "w"), ensure_ascii=False, indent=0)
print("pezzi", len(segs), "durata", round(t_new, 2), "cambi clip", CUTS)
if os.environ.get("SOLO_PIANO"): raise SystemExit
os.makedirs("pezzi", exist_ok=True); lst = []
for k, (src, s0, e0) in enumerate(segs):
    out = f"pezzi/p{k:03d}.mkv"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s0:.3f}", "-i", src, "-t", f"{e0 - s0:.3f}",
                    "-vf", "setpts=PTS-STARTPTS,fps=30,scale=1080:1920:flags=lanczos,setsar=1",
                    "-af", f"asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.02,afade=t=out:st={max(e0-s0-0.03,0):.3f}:d=0.03",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "pcm_s16le", "-ac", "1", "-ar", "48000", out], check=True)
    lst.append(f"file 'p{k:03d}.mkv'")
open("pezzi/lista.txt", "w").write("\n".join(lst))
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", "pezzi/lista.txt",
                "-vf", f"setpts=PTS/{SPEED},fps=30,hqdn3d=1.5:1.5:4:4,eq=contrast=1.08:brightness=0.015:saturation=1.12:gamma=0.97,curves=preset=medium_contrast,colortemperature=temperature=5900:mix=0.35,unsharp=5:5:0.6:3:3:0.0,cas=0.45",
                "-af", f"atempo={SPEED},highpass=f=80,equalizer=f=280:t=q:w=1.2:g=-3.5,equalizer=f=3500:t=q:w=1:g=2,afftdn=nr=8:nf=-45,acompressor=threshold=-20dB:ratio=3:attack=10:release=150,loudnorm=I=-14:TP=-1.5",
                "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "taglio_hd.mp4"], check=True)
