#!/usr/bin/env python3
"""Clean a smartphone voice recording (noise, room, music residue) with DeepFilterNet3 + gentle EQ.

Usage: python3 clean_voice.py in.wav out.wav [--atten 30]
Needs: pip install --no-deps deepfilternet deepfilterlib loguru (weights download from GitHub on first run).
"""
import argparse, os, subprocess, tempfile
import torch
from df.enhance import enhance, init_df, load_audio, save_audio

ap = argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("out")
ap.add_argument("--atten", type=float, default=30, help="max attenuation dB (lower = more natural)")
a = ap.parse_args()
tmp = tempfile.mkdtemp()
w48 = os.path.join(tmp, "in48.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.src, "-ac", "1", "-ar", "48000", w48], check=True)
mdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "models", "DeepFilterNet3")
model, state, _ = init_df(model_base_dir=mdir if os.path.isdir(mdir) else None)
audio, _ = load_audio(w48, sr=state.sr())
clean = enhance(model, state, audio, atten_lim_db=a.atten)
raw = os.path.join(tmp, "clean.wav"); save_audio(raw, clean, state.sr())
# gentle broadcast EQ: cut rumble/boxiness, a touch of presence, normalise
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af",
                "highpass=f=80,equalizer=f=300:t=q:w=1.2:g=-2.5,equalizer=f=4500:t=q:w=1.5:g=2,"
                "deesser=i=0.3,loudnorm=I=-18:TP=-2", a.out], check=True)
print("OK ->", a.out)
