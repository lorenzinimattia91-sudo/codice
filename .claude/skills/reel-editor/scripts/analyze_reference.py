#!/usr/bin/env python3
"""Analyze a reference Reel to copy its *style* (rhythm, pacing, framing, audio level).

Usage:  python3 analyze_reference.py reference.mp4 [out_dir] [--threshold 0.3]

Writes to out_dir (default: reels/reference/<name>_analysis/):
  report.json       duration, resolution, fps, cut times, shot lengths, cuts/sec, loudness
  contact_sheet.jpg one frame per shot (grid) -> look at it to read text style, framing, colors
  frames/shot_XX.jpg  middle frame of each shot (for closer inspection)
  rhythm_plan.json  skeleton edit plan with the same shot durations, to fill with your own clips
"""
import json
import os
import re
import statistics
import subprocess
import sys


def sh(cmd):
    return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out", nargs="?")
    ap.add_argument("--threshold", type=float, default=0.3)
    a = ap.parse_args()
    thr = a.threshold
    args = [a.src] + ([a.out] if a.out else [])
    src = args[0]
    name = os.path.splitext(os.path.basename(src))[0]
    out = args[1] if len(args) > 1 else os.path.join("reels", "reference", f"{name}_analysis")
    os.makedirs(os.path.join(out, "frames"), exist_ok=True)

    info = json.loads(sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_streams",
                          "-show_format", src]).stdout)
    dur = float(info["format"]["duration"])
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    num, den = (v.get("avg_frame_rate") or "30/1").split("/")
    fps = float(num) / float(den or 1)
    has_audio = any(s["codec_type"] == "audio" for s in info["streams"])

    # scene cuts
    p = sh(["ffmpeg", "-hide_banner", "-i", src, "-filter:v",
            f"select='gt(scene,{thr})',showinfo", "-an", "-f", "null", "-"])
    cuts = [float(m) for m in re.findall(r"pts_time:([0-9.]+)", p.stderr)]
    cuts = [c for c in cuts if 0.15 < c < dur - 0.15]
    bounds = [0.0] + cuts + [dur]
    shots = [round(b - a, 3) for a, b in zip(bounds, bounds[1:]) if b - a > 0.05]

    # loudness
    loud = {}
    if has_audio:
        p = sh(["ffmpeg", "-hide_banner", "-i", src, "-af", "ebur128", "-f", "null", "-"])
        m = re.search(r"Integrated loudness:\s+I:\s+(-?[0-9.]+)", p.stderr)
        if m:
            loud["integrated_lufs"] = float(m.group(1))
        p = sh(["ffmpeg", "-hide_banner", "-i", src, "-af", "silencedetect=n=-35dB:d=0.4",
                "-f", "null", "-"])
        sil = re.findall(r"silence_duration: ([0-9.]+)", p.stderr)
        loud["silence_total_s"] = round(sum(map(float, sil)), 2)

    # frames
    t = 0.0
    for i, d in enumerate(shots):
        mid = t + d / 2
        sh(["ffmpeg", "-y", "-hide_banner", "-ss", f"{mid:.3f}", "-i", src, "-frames:v", "1",
            "-vf", "scale=360:-2", os.path.join(out, "frames", f"shot_{i:02d}.jpg")])
        t += d
    n = len(shots)
    cols = 6 if n > 12 else 4
    rows = max(1, -(-n // cols))
    sh(["ffmpeg", "-y", "-hide_banner", "-framerate", "1", "-i",
        os.path.join(out, "frames", "shot_%02d.jpg"),
        "-vf", f"scale=270:-2,tile={cols}x{rows}:padding=6:color=white", "-frames:v", "1",
        os.path.join(out, "contact_sheet.jpg")])

    report = {
        "source": src, "duration_s": round(dur, 2),
        "resolution": f"{v['width']}x{v['height']}", "fps": round(fps, 2),
        "aspect": "vertical 9:16" if v["height"] > v["width"] else "horizontal/square",
        "shots": n, "cut_times_s": [round(c, 2) for c in cuts], "shot_lengths_s": shots,
        "avg_shot_s": round(statistics.mean(shots), 2) if shots else None,
        "median_shot_s": round(statistics.median(shots), 2) if shots else None,
        "cuts_per_second": round(len(cuts) / dur, 2) if dur else None,
        "first_cut_s": round(cuts[0], 2) if cuts else None,
        "audio": loud or "no audio",
        "pace": ("molto veloce" if shots and statistics.mean(shots) < 1.2 else
                 "veloce" if shots and statistics.mean(shots) < 2.5 else
                 "medio" if shots and statistics.mean(shots) < 5 else "lento"),
    }
    json.dump(report, open(os.path.join(out, "report.json"), "w"), indent=2, ensure_ascii=False)

    plan = {
        "output": f"reels/output/{name}_style.mp4",
        "fit": "fill",
        "transition": {"type": "cut"},
        "segments": [{"type": "clip", "src": "reels/input/CLIP.mp4", "start": 0, "end": d,
                      "_note": f"shot {i+1}: {d}s"} for i, d in enumerate(shots)],
        "texts": [], "captions": {}, "music": None,
    }
    json.dump(plan, open(os.path.join(out, "rhythm_plan.json"), "w"), indent=2, ensure_ascii=False)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    print(f"\n-> {out}/contact_sheet.jpg, frames/, rhythm_plan.json")


if __name__ == "__main__":
    main()
