#!/usr/bin/env python3
"""Pick the sharpest, best-lit frames from the user's real videos to build the avatar base photo.

Usage: python3 best_frames.py reels/input/mio1.mp4 [mio2.mp4 ...] -o reels/assets/avatar/candidati [--n 8]
Writes the top-N frames (full resolution PNG) + candidati.jpg (contact sheet) to look at and choose from.
Pick frames that are frontal, eyes open, mouth closed or soft smile, hands not covering the face.
"""
import argparse, os, subprocess, tempfile, glob
from PIL import Image, ImageFilter, ImageStat

ap = argparse.ArgumentParser()
ap.add_argument("videos", nargs="+"); ap.add_argument("-o", "--out", required=True)
ap.add_argument("--n", type=int, default=8); ap.add_argument("--every", type=float, default=0.5)
a = ap.parse_args()
os.makedirs(a.out, exist_ok=True)
tmp = tempfile.mkdtemp(prefix="frames_")
scored = []
for vi, v in enumerate(a.videos):
    subprocess.run(["ffmpeg", "-v", "error", "-i", v, "-vf", f"fps=1/{a.every}", os.path.join(tmp, f"v{vi}_%05d.png")], check=True)
for f in glob.glob(os.path.join(tmp, "*.png")):
    im = Image.open(f).convert("L")
    w, h = im.size
    centre = im.crop((w // 4, h // 8, 3 * w // 4, h // 2))  # where the face usually is
    sharp = ImageStat.Stat(centre.filter(ImageFilter.FIND_EDGES)).var[0]
    bright = ImageStat.Stat(centre).mean[0]
    expo = 1 - abs(bright - 130) / 130  # prefer well exposed
    scored.append((sharp * max(expo, 0.1), f))
scored.sort(reverse=True)
picked, last = [], []
for s, f in scored:
    if len(picked) >= a.n:
        break
    tag = os.path.basename(f)[:2]
    idx = int(os.path.basename(f).split("_")[1].split(".")[0])
    if any(t == tag and abs(i - idx) < 4 for t, i in last):  # avoid near-duplicates
        continue
    last.append((tag, idx)); picked.append(f)
outs = []
for k, f in enumerate(picked):
    o = os.path.join(a.out, f"candidato_{k+1}.png"); Image.open(f).save(o); outs.append(o)
thumbs = [Image.open(o).resize((270, int(270 * Image.open(o).height / Image.open(o).width))) for o in outs]
cols = 4; rows = -(-len(thumbs) // cols); th = max(t.height for t in thumbs)
sheet = Image.new("RGB", (cols * 274, rows * (th + 4)), "white")
for k, t in enumerate(thumbs):
    sheet.paste(t, ((k % cols) * 274, (k // cols) * (th + 4)))
sheet.save(os.path.join(a.out, "candidati.jpg"))
print("OK ->", a.out, len(outs), "fotogrammi")
