#!/usr/bin/env python3
"""AI avatar from the user's own photo: edit outfit/background, animate, lip-sync to a voice-over.

Commands
  prep     python3 avatar.py prep foto.jpg -o reels/assets/avatar/base.png
           -> 9:16 crop centred on the subject, 1080x1920, colour-safe PNG (local, free)
  edit     python3 avatar.py edit base.png "metti una giacca blu navy, sfondo ufficio moderno" -o look1.png
           -> image edit that keeps the face identical (fal: nano-banana edit)
  talk     python3 avatar.py talk look1.png voce.wav -o reels/input/avatar.mp4 [--prompt "..."] [--max-chunk 28]
           -> photo moves + speaks, lips synced to the audio (fal: OmniHuman v1.5).
              Long audio is split at pauses into chunks, rendered, and re-joined on the original audio.
  animate  python3 avatar.py animate scena.png "slow push-in, he tears the paper" -o broll.mp4 [--duration 5|10]
           -> image-to-video for b-roll, visual hooks and surreal scenes of the avatar (fal: Kling)
  lipsync  python3 avatar.py lipsync video.mp4 voce.wav -o out.mp4
           -> re-sync the lips of an existing real video to a new voice-over (fal: sync lipsync)

Every model id can be overridden with --model (check https://fal.ai/models for newer ones).
Needs: pip install fal-client ; FAL_KEY injected by the environment (request_credential for
queue.fal.run, never pasted in chat); network access to fal.run, queue.fal.run, rest.alpha.fal.ai,
v3.fal.media, fal.media.
Only for the user's own face and voice (or people who gave explicit consent).
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request

MODELS = {
    "edit": "fal-ai/nano-banana/edit",
    "talk": "fal-ai/bytedance/omnihuman/v1.5",
    "lipsync": "fal-ai/sync-lipsync/v2",
    "animate": "fal-ai/kling-video/v2.1/standard/image-to-video",
}

IDENTITY = ("Keep the person's face, identity, facial features, skin tone, hairstyle, body shape "
            "and expression exactly the same. Photorealistic, natural lighting consistent with the "
            "new scene, same camera angle, vertical 9:16 portrait framing with head and shoulders "
            "fully visible. ")


def fal():
    try:
        import fal_client
    except ImportError:
        sys.exit("pip install fal-client")
    if not os.environ.get("FAL_KEY"):
        os.environ["FAL_KEY"] = "injected-by-proxy"  # the environment's proxy adds the real key
    return fal_client


def run_model(model, args):
    fc = fal()
    print(f"-> {model}", flush=True)

    def log(u):
        if hasattr(u, "logs") and u.logs:
            for l in u.logs:
                print("   ", l.get("message", l), flush=True)
    return fc.subscribe(model, arguments=args, with_logs=True, on_queue_update=log)


def upload(path):
    return fal().upload_file(path)


def download(url, out):
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    urllib.request.urlretrieve(url, out)
    return out


def first_url(res, *keys):
    for k in keys:
        v = res.get(k)
        if isinstance(v, list) and v:
            v = v[0]
        if isinstance(v, dict) and "url" in v:
            return v["url"]
        if isinstance(v, str) and v.startswith("http"):
            return v
    raise SystemExit("Risposta inattesa: " + json.dumps(res)[:800])


def sh(cmd):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if p.returncode:
        raise SystemExit(p.stderr[-2000:])
    return p


def dur(f):
    return float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                     "csv=p=0", f]).stdout)


# ------------------------------------------------------------------ commands
def cmd_prep(a):
    from PIL import Image, ImageOps
    im = ImageOps.exif_transpose(Image.open(a.src)).convert("RGB")
    w, h = im.size
    target = 9 / 16
    if w / h > target:  # too wide: crop sides, keep centre (subject usually centred)
        nw = int(h * target)
        x0 = int((w - nw) * a.focus_x)
        im = im.crop((x0, 0, x0 + nw, h))
    else:  # too tall: keep the top part (head) rather than the centre
        nh = int(w / target)
        y0 = int((h - nh) * 0.25)
        im = im.crop((0, y0, w, y0 + nh))
    im = im.resize((1080, 1920), Image.LANCZOS)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    im.save(a.out)
    print("OK ->", a.out)


def cmd_edit(a):
    imgs = [upload(a.src)] + [upload(r) for r in (a.ref or [])]
    prompt = IDENTITY + a.instruction
    if a.ref:
        prompt += " Use the additional reference image(s) for the clothing/background only."
    res = run_model(a.model or MODELS["edit"], {"prompt": prompt, "image_urls": imgs,
                                                 "num_images": a.n, "output_format": "png"})
    outs = []
    base, ext = os.path.splitext(a.out)
    for i, im in enumerate(res.get("images", [])):
        o = a.out if i == 0 else f"{base}_{i+1}{ext}"
        outs.append(download(im["url"], o))
    print("OK ->", ", ".join(outs) or json.dumps(res)[:500])


def split_audio(audio, max_chunk, tmp):
    """Split at the silence nearest to max_chunk so no word is cut."""
    total = dur(audio)
    if total <= max_chunk:
        return [(0.0, total)]
    p = sh(["ffmpeg", "-hide_banner", "-i", audio, "-af", "silencedetect=n=-35dB:d=0.2",
            "-f", "null", "-"])
    starts = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", p.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", p.stderr)]
    mids = [(s + e) / 2 for s, e in zip(starts, ends)]
    cuts, cur = [], 0.0
    while total - cur > max_chunk:
        cands = [m for m in mids if cur + max_chunk * 0.5 < m <= cur + max_chunk]
        c = max(cands) if cands else cur + max_chunk
        cuts.append(c); cur = c
    bounds = [0.0] + cuts + [total]
    return list(zip(bounds, bounds[1:]))


def cmd_talk(a):
    tmp = tempfile.mkdtemp(prefix="avatar_")
    img_url = upload(a.image)
    parts = split_audio(a.audio, a.max_chunk, tmp)
    clips = []
    for i, (s, e) in enumerate(parts):
        seg = os.path.join(tmp, f"a{i:02d}.wav")
        sh(["ffmpeg", "-y", "-v", "error", "-ss", f"{s:.3f}", "-to", f"{e:.3f}", "-i", a.audio,
            "-ac", "1", "-ar", "44100", seg])
        print(f"[{i+1}/{len(parts)}] {s:.1f}-{e:.1f}s", flush=True)
        args = {"image_url": img_url, "audio_url": upload(seg)}
        if a.prompt:
            args["prompt"] = a.prompt
        if a.resolution:
            args["resolution"] = a.resolution
        res = run_model(a.model or MODELS["talk"], args)
        clips.append(download(first_url(res, "video"), os.path.join(tmp, f"v{i:02d}.mp4")))
    # normalise each clip to the exact audio length, then lay the original audio on top
    norm = []
    for i, (c, (s, e)) in enumerate(zip(clips, parts)):
        n = os.path.join(tmp, f"n{i:02d}.mp4")
        sh(["ffmpeg", "-y", "-v", "error", "-i", c, "-an", "-vf",
            "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,"
            f"tpad=stop_mode=clone:stop_duration=2,trim=0:{e-s:.3f},setpts=PTS-STARTPTS",
            "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", n])
        norm.append(n)
    lst = os.path.join(tmp, "l.txt")
    open(lst, "w").write("".join(f"file '{n}'\n" for n in norm))
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    sh(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", a.audio,
        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
        "-shortest", "-movflags", "+faststart", a.out])
    print(f"OK -> {a.out} ({dur(a.out):.1f}s, {len(parts)} parti)")


def cmd_animate(a):
    """Image -> short video clip (b-roll / visual hook / surreal scene of the avatar)."""
    args = {"prompt": a.prompt, "image_url": upload(a.image), "duration": str(a.duration)}
    if a.negative:
        args["negative_prompt"] = a.negative
    res = run_model(a.model or MODELS["animate"], args)
    download(first_url(res, "video"), a.out)
    print("OK ->", a.out)


def cmd_lipsync(a):
    res = run_model(a.model or MODELS["lipsync"],
                    {"video_url": upload(a.video), "audio_url": upload(a.audio),
                     "sync_mode": "cut_off"})
    download(first_url(res, "video"), a.out)
    print("OK ->", a.out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("prep"); p.add_argument("src"); p.add_argument("-o", "--out", required=True)
    p.add_argument("--focus-x", type=float, default=0.5)
    p = sp.add_parser("edit"); p.add_argument("src"); p.add_argument("instruction")
    p.add_argument("-o", "--out", required=True); p.add_argument("--ref", nargs="*")
    p.add_argument("--n", type=int, default=1); p.add_argument("--model")
    p = sp.add_parser("talk"); p.add_argument("image"); p.add_argument("audio")
    p.add_argument("-o", "--out", required=True); p.add_argument("--prompt")
    p.add_argument("--resolution", help="es. 720p o 1080p, se il modello lo supporta")
    p.add_argument("--max-chunk", type=float, default=28.0); p.add_argument("--model")
    p = sp.add_parser("animate"); p.add_argument("image"); p.add_argument("prompt")
    p.add_argument("-o", "--out", required=True); p.add_argument("--duration", type=int, default=5)
    p.add_argument("--negative", default="blur, distort, low quality, extra fingers"); p.add_argument("--model")
    p = sp.add_parser("lipsync"); p.add_argument("video"); p.add_argument("audio")
    p.add_argument("-o", "--out", required=True); p.add_argument("--model")
    a = ap.parse_args()
    {"prep": cmd_prep, "edit": cmd_edit, "talk": cmd_talk, "lipsync": cmd_lipsync, "animate": cmd_animate}[a.cmd](a)


if __name__ == "__main__":
    main()
