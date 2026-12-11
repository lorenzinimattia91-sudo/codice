import os
"""Taglia e riordina il grezzo (reels/input/faccia1/grezzo.mp4) secondo il copione di montaggio approvato,
toglie i silenzi tra le parole e velocizza. Scrive taglio.mp4 e taglio.words.json (parole con i tempi nuovi)."""
import json, subprocess
SRC = "../../input/faccia1/grezzo.mp4"
SPEED = 1.2
GAP, PRE, POST = 0.45, 0.15, 0.22
W = json.load(open("../../input/faccia1/grezzo.mp4.json"))
DUR = 111.96
# blocchi (indici parola inclusi), nell'ordine del montaggio approvato
BLOCKS = [("apertura", [(0, 27)]), ("ingresso", [(28, 46)]), ("controllo", [(70, 105)]),
          ("rimborso", [(106, 117), (123, 131), (134, 162)]),
          ("sim", [(163, 166), (170, 182), (185, 192), (200, 238)]), ("chiusura", [(239, 281)])]
pieces, words_out, t_new = [], [], 0.0
CUTS = []
for name, ranges in BLOCKS:
    for a, b in ranges:
        idx = list(range(a, b + 1))
        # raggruppa parole vicine in pezzi continui
        cur = None
        for i in idx:
            s, e = W[i][1], W[i][2]
            if cur and s - cur[1] <= GAP:
                cur[1] = e; cur[2].append(i)
            else:
                if cur: pieces.append(cur)
                cur = [s, e, [i], name]
        pieces.append(cur)
import numpy as np
SR = 16000
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", SRC, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                                 capture_output=True).stdout, np.int16).astype(np.float32) / 32768
hop = SR // 100
rms = np.sqrt(np.convolve(a ** 2, np.ones(hop) / hop, "same"))[::hop]
thr = 10 ** (-40 / 20)                          # sotto -40 dB = pausa vera
quiet = rms < thr
SIL = []  # silenzi > 0.25 s (secondi)
i = 0
while i < len(quiet):
    if quiet[i]:
        j = i
        while j < len(quiet) and quiet[j]: j += 1
        if (j - i) * .01 > 0.40: SIL.append((i * .01 + .14, j * .01 - .14))
        i = j
    else: i += 1
def quiet_point(t, lo, hi):
    a_, b_ = int((t + lo) * 100), int((t + hi) * 100)
    a_, b_ = max(a_, 0), min(max(b_, a_ + 1), len(rms))
    return (a_ + int(np.argmin(rms[a_:b_]))) * .01 if b_ > a_ else t
segs = []
for s, e, ids, name in pieces:
    s0 = quiet_point(max(s - PRE, 0), -0.12, 0.0); e0 = quiet_point(min(e + POST, DUR), 0.0, 0.15)
    # mai dentro una parola esclusa: limita ai confini delle parole vicine
    if ids[0] > 0: s0 = max(s0, W[ids[0] - 1][2] + 0.02)
    if ids[-1] + 1 < len(W): e0 = min(e0, W[ids[-1] + 1][1] - 0.02)
    cuts = [(x, y) for x, y in SIL if x > s0 and y < e0]
    parts, cur = [], s0
    for x, y in cuts:
        parts.append((cur, x)); cur = y
    parts.append((cur, e0))
    for ps, pe in parts:
        if pe - ps < 0.08: continue
        pid = [i for i in ids if ps - .05 <= W[i][1] < pe] or []
        segs.append((ps, pe, pid, name))
print("silenzi interni tagliati:", sum(len([1 for x, y in SIL if x > max(s-PRE,0) and y < e+POST]) for s, e, _, _ in pieces))
for s0, e0, ids, name in segs:
    for i in ids:
        words_out.append(dict(w=W[i][0], s=round(t_new + (max(W[i][1], s0) - s0) / SPEED, 3), e=round(t_new + (min(W[i][2], e0) - s0) / SPEED, 3), blk=name))
    t_new += (e0 - s0) / SPEED
    CUTS.append(round(t_new, 3))
json.dump(CUTS, open('taglio.cuts.json', 'w'))
if os.environ.get('SOLO_PIANO'): raise SystemExit
os.makedirs("pezzi", exist_ok=True)
lst = []
for k, (s0, e0, _, _) in enumerate(segs):
    out = f"pezzi/p{k:03d}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s0:.3f}", "-i", SRC, "-t", f"{e0 - s0:.3f}",
                    "-vf", f"setpts=PTS-STARTPTS,fps=30", "-af", f"asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={max(e0-s0-0.03,0):.3f}:d=0.03",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-c:a", "pcm_s16le", "-ar", "48000", out.replace(".mp4", ".mkv")], check=True)
    lst.append(f"file '{out.replace('.mp4', '.mkv')}'")
open("pezzi/lista.txt", "w").write("\n".join(l.replace("pezzi/", "") for l in lst))
n = len(segs)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", "pezzi/lista.txt",
                "-vf", f"setpts=PTS/{SPEED},fps=30,hqdn3d=1.5:1.5:4:4,eq=contrast=1.08:brightness=0.015:saturation=1.12:gamma=0.97,curves=preset=medium_contrast,colortemperature=temperature=5900:mix=0.35,unsharp=5:5:0.6:3:3:0.0", "-af", f"atempo={SPEED},highpass=f=80,equalizer=f=280:t=q:w=1.2:g=-3.5,equalizer=f=3500:t=q:w=1:g=2,afftdn=nr=8:nf=-45,acompressor=threshold=-20dB:ratio=3:attack=10:release=150",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "aac", "-b:a", "192k", "taglio.mp4"], check=True)
json.dump(words_out, open("taglio.words.json", "w"), ensure_ascii=False, indent=0)
print("pezzi", n, "durata", round(t_new, 2))
