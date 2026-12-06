#!/usr/bin/env python3
"""Extract and clean the user's voice from a video, and profile their cadence.

Usage: python3 extract_voice.py reels/input/mio_video.mp4 [--name mattia] [--ref-seconds 15]

Writes reels/assets/voice/<name>/:
  full_clean.wav   the whole speech track, denoised and normalized (for ElevenLabs cloning)
  reference.wav    the best continuous 10-20 s of speech (for Chatterbox zero-shot cloning)
  profile.json     pitch, speaking rate, pauses, energy + suggested generation settings
"""
import argparse
import json
import os
import re
import subprocess

import numpy as np


def sh(cmd):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if p.returncode:
        raise SystemExit(p.stderr[-2000:])
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--name", default="mia_voce")
    ap.add_argument("--ref-seconds", type=float, default=15.0)
    ap.add_argument("--denoise", type=float, default=12, help="afftdn strength (0 = off)")
    a = ap.parse_args()

    out = os.path.join("reels", "assets", "voice", a.name)
    os.makedirs(out, exist_ok=True)
    full = os.path.join(out, "full_clean.wav")
    af = ["highpass=f=70", "lowpass=f=12000"]
    if a.denoise:
        af.append(f"afftdn=nr={a.denoise}:nf=-40")
    af += ["loudnorm=I=-18:TP=-2:LRA=11"]
    sh(["ffmpeg", "-y", "-hide_banner", "-i", a.src, "-vn", "-ac", "1", "-ar", "44100",
        "-af", ",".join(af), full])

    # speech / silence map
    p = sh(["ffmpeg", "-hide_banner", "-i", full, "-af", "silencedetect=n=-38dB:d=0.25",
            "-f", "null", "-"])
    starts = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", p.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", p.stderr)]
    dur = float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                    "csv=p=0", full]).stdout)
    silences = list(zip(starts, ends + [dur] * (len(starts) - len(ends))))
    speech, cur = [], 0.0
    for s, e in silences:
        if s - cur > 0.05:
            speech.append((cur, s))
        cur = e
    if dur - cur > 0.05:
        speech.append((cur, dur))
    speech_total = sum(e - s for s, e in speech)
    pauses = [e - s for s, e in silences if 0 < s and e < dur]

    # best reference window: the span with the most speech and fewest long pauses
    best, best_score = (0, min(dur, a.ref_seconds)), -1
    step = 0.5
    t = 0.0
    while t + a.ref_seconds <= dur + 1e-6:
        w0, w1 = t, t + a.ref_seconds
        sp = sum(max(0, min(e, w1) - max(s, w0)) for s, e in speech)
        long_p = sum(1 for s, e in silences if s >= w0 and e <= w1 and e - s > 0.8)
        score = sp - long_p * 1.5
        if score > best_score:
            best, best_score = (w0, w1), score
        t += step
    # snap window edges to pauses so no word is cut in half
    w0, w1 = best
    for s, e in silences:
        if abs(e - w0) < 1.0:
            w0 = max(0, e - 0.1)
        if abs(s - w1) < 1.5:
            w1 = s + 0.15
    ref = os.path.join(out, "reference.wav")
    sh(["ffmpeg", "-y", "-hide_banner", "-ss", f"{w0:.2f}", "-to", f"{w1:.2f}", "-i", full,
        "-ar", "24000", ref])

    # prosody
    import librosa
    y, sr = librosa.load(full, sr=22050, mono=True)
    f0, voiced, _ = librosa.pyin(y, fmin=60, fmax=400, sr=sr, frame_length=2048)
    f0v = f0[voiced & ~np.isnan(f0)]
    onsets = librosa.onset.onset_detect(y=y, sr=sr, units="time")
    rms = librosa.feature.rms(y=y)[0]
    rms_speech = rms[rms > np.percentile(rms, 30)]
    syl_rate = len(onsets) / speech_total if speech_total else 0  # rough syllables/s
    pitch_med = float(np.median(f0v)) if len(f0v) else None
    semitone_range = (float(12 * np.log2(np.percentile(f0v, 95) / np.percentile(f0v, 5)))
                      if len(f0v) else None)
    energy_var = float(np.std(rms_speech) / (np.mean(rms_speech) + 1e-9)) if len(rms_speech) else 0

    expressive = (semitone_range or 0) > 9 or energy_var > 0.6
    fast = syl_rate > 5.0
    profile = {
        "source": a.src,
        "duration_s": round(dur, 1), "speech_s": round(speech_total, 1),
        "reference_window_s": [round(w0, 2), round(w1, 2)],
        "pitch_median_hz": round(pitch_med, 1) if pitch_med else None,
        "voice_register": (None if not pitch_med else "grave" if pitch_med < 120 else
                           "medio" if pitch_med < 190 else "acuto"),
        "pitch_range_semitones": round(semitone_range, 1) if semitone_range else None,
        "syllables_per_s_approx": round(syl_rate, 2),
        "pace": "veloce" if fast else "lento" if syl_rate < 3.5 else "medio",
        "pause_avg_s": round(float(np.mean(pauses)), 2) if pauses else None,
        "pauses_per_min": round(len(pauses) / (dur / 60), 1) if dur else None,
        "energy_variation": round(energy_var, 2),
        "style": "espressivo/energico" if expressive else "calmo/regolare",
        "suggested": {
            "chatterbox": {"exaggeration": 0.65 if expressive else 0.45,
                           "cfg_weight": 0.3 if fast else 0.5, "temperature": 0.8},
            "elevenlabs": {"stability": 0.35 if expressive else 0.55, "similarity_boost": 0.85,
                           "style": 0.35 if expressive else 0.15, "use_speaker_boost": True},
            "pause_between_sentences_s": round(min(max(float(np.median(pauses)) if pauses else 0.35,
                                                       0.2), 0.7), 2),
        },
    }
    json.dump(profile, open(os.path.join(out, "profile.json"), "w"), indent=2, ensure_ascii=False)
    print(json.dumps(profile, indent=2, ensure_ascii=False))
    print(f"\n-> {full}\n-> {ref} ({w1-w0:.1f}s)")
    if speech_total < 20:
        print("ATTENZIONE: meno di 20 s di parlato. Per un clone fedele servono 30 s - 2 min.")


if __name__ == "__main__":
    main()
