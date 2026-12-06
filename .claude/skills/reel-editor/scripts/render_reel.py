#!/usr/bin/env python3
"""Render a vertical Reel (1080x1920) from a JSON edit plan using ffmpeg.

Usage:  python3 render_reel.py plan.json

See ../SKILL.md and ../templates/*.json for the plan format.
"""
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile

W, H, FPS = 1080, 1920, 30


# --------------------------------------------------------------------------- utils
def run(cmd):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if p.returncode != 0:
        sys.stderr.write("\n$ " + " ".join(cmd) + "\n" + p.stderr[-3000:] + "\n")
        raise SystemExit("ffmpeg failed")
    return p


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-print_format", "json", "-show_streams", "-show_format", path],
        stdout=subprocess.PIPE, text=True, check=True).stdout
    return json.loads(out)


def duration(path):
    return float(probe(path)["format"]["duration"])


def has_audio(path):
    return any(s.get("codec_type") == "audio" for s in probe(path)["streams"])


def atempo_chain(speed):
    parts, s = [], speed
    while s > 2.0:
        parts.append("atempo=2.0"); s /= 2.0
    while s < 0.5:
        parts.append("atempo=0.5"); s /= 0.5
    parts.append(f"atempo={s:.4f}")
    return ",".join(parts)


def hex_to_ass(color, alpha=0):
    """'#RRGGBB' -> '&HAABBGGRR' (alpha 0 = opaque, 255 = transparent)."""
    c = color.lstrip("#")
    r, g, b = c[0:2], c[2:4], c[4:6]
    return f"&H{alpha:02X}{b}{g}{r}".upper()


def ass_time(t):
    t = max(0.0, t)
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def ass_escape(text):
    return text.replace("\\", "\\\\").replace("{", "(").replace("}", ")").replace("\n", "\\N")


ENC_V = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS)]
ENC_A = ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]


# --------------------------------------------------------------------- segments
def fit_filter(fit, zoom=1.0):
    zw, zh = int(W * zoom) // 2 * 2, int(H * zoom) // 2 * 2
    if fit == "blur":
        return (f"split[fa][fb];[fa]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                f"gblur=sigma=40,eq=brightness=-0.08[bg];"
                f"[fb]scale={zw}:{zh}:force_original_aspect_ratio=decrease[fg];"
                f"[bg][fg]overlay=(W-w)/2:(H-h)/2")
    if fit == "fit":  # letterbox on black
        return (f"scale={W}:{H}:force_original_aspect_ratio=decrease,"
                f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:black")
    # fill (crop to 9:16); `focus_x` handled by crop x expression
    return f"scale={zw}:{zh}:force_original_aspect_ratio=increase,crop={W}:{H}"


def render_segment(seg, idx, tmp, plan):
    out = os.path.join(tmp, f"seg{idx:03d}.mp4")
    kind = seg.get("type", "clip")
    fit = seg.get("fit", plan.get("fit", "fill"))
    post = []  # extra video filters after fitting
    if seg.get("grade"):
        g = seg["grade"]
        post.append(f"eq=contrast={g.get('contrast',1)}:saturation={g.get('saturation',1)}:"
                    f"brightness={g.get('brightness',0)}")
    if seg.get("flip"):
        post.append("hflip")

    if kind == "clip":
        src = seg["src"]
        speed = float(seg.get("speed", 1.0))
        cmd = ["ffmpeg", "-y", "-hide_banner"]
        if "start" in seg:
            cmd += ["-ss", str(seg["start"])]
        if "end" in seg:
            cmd += ["-to", str(seg["end"])]
        cmd += ["-i", src]
        audio = has_audio(src) and not seg.get("mute")
        if not audio:
            cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
        zoom = float(seg.get("zoom", 1.0))
        vin = "[0:v]"
        cover = seg.get("cover")  # b-roll shown instead of the picture, audio kept
        if cover:
            seg_d = (float(seg["end"]) - float(seg.get("start", 0))) / speed
            cmd += ["-ss", str(cover.get("start", 0)), "-t", f"{seg_d:.3f}", "-i", cover["src"]]
            cidx = 1 if audio else 2
            vf = (f"[{cidx}:v]setpts=PTS/{cover.get('speed', 1.0)},"
                  f"{fit_filter(cover.get('fit', fit), float(cover.get('zoom', 1.0)))},"
                  f"tpad=stop_mode=clone:stop_duration={seg_d:.3f},trim=0:{seg_d:.3f}")
        else:
            vf = f"{vin}setpts=PTS/{speed},{fit_filter(fit, zoom)}"
        if seg.get("punch_in"):  # slow push-in during the clip
            vf += (f",scale={W*2}:{H*2},zoompan=z='min(1+on*{seg['punch_in']},1.5)':"
                   f"x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps={FPS}")
        vf += "," + ",".join(post + [f"fps={FPS}", "setsar=1", "format=yuv420p"]) + "[v]"
        if audio:
            vol = seg.get("volume", 1.0)
            af = f"[0:a]{atempo_chain(speed)},volume={vol},aformat=sample_rates=48000:channel_layouts=stereo[a]"
            cmd += ["-filter_complex", vf + ";" + af, "-map", "[v]", "-map", "[a]"]
        else:
            cmd += ["-filter_complex", vf, "-map", "[v]", "-map", "1:a", "-shortest"]
        cmd += ENC_V + ENC_A + [out]
        run(cmd)

    elif kind == "image":
        d = float(seg.get("duration", 3))
        frames = int(d * FPS)
        kb = seg.get("kenburns", "in")
        if kb == "in":
            z = f"min(1+on*{0.25/frames:.6f},1.25)"
        elif kb == "out":
            z = f"max(1.25-on*{0.25/frames:.6f},1)"
        else:
            z = "1"
        vf = (f"[0:v]scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},"
              f"zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={frames}:s={W}x{H}:fps={FPS},"
              + ",".join(post + ["setsar=1", "format=yuv420p"]) + "[v]")
        if fit == "blur":
            vf = (f"[0:v]split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                  f"gblur=sigma=40[bg];[b]scale={W}:{H}:force_original_aspect_ratio=decrease[fg];"
                  f"[bg][fg]overlay=(W-w)/2:(H-h)/2,scale={W*2}:{H*2},"
                  f"zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={frames}:s={W}x{H}:fps={FPS},"
                  + ",".join(post + ["setsar=1", "format=yuv420p"]) + "[v]")
        run(["ffmpeg", "-y", "-hide_banner", "-loop", "1", "-framerate", str(FPS), "-t", str(d),
             "-i", seg["src"], "-f", "lavfi", "-t", str(d), "-i", "anullsrc=r=48000:cl=stereo",
             "-filter_complex", vf, "-map", "[v]", "-map", "1:a", "-t", str(d)] + ENC_V + ENC_A + [out])

    elif kind in ("color", "gradient"):
        d = float(seg.get("duration", 3))
        c1 = seg.get("color", "#111111")
        c2 = seg.get("color2")
        if c2:
            src = (f"gradients=s={W}x{H}:c0=0x{c1.lstrip('#')}:c1=0x{c2.lstrip('#')}:"
                   f"x0=0:y0=0:x1={W}:y1={H}:speed={seg.get('speed', 0.01)}:r={FPS}:d={d}")
        else:
            src = f"color=c=0x{c1.lstrip('#')}:s={W}x{H}:r={FPS}:d={d}"
        vf = ",".join(post + ["setsar=1", "format=yuv420p"])
        if seg.get("grain", True):
            vf = "noise=alls=6:allf=t," + vf
        run(["ffmpeg", "-y", "-hide_banner", "-f", "lavfi", "-i", src,
             "-f", "lavfi", "-t", str(d), "-i", "anullsrc=r=48000:cl=stereo",
             "-vf", vf, "-map", "0:v", "-map", "1:a", "-t", str(d)] + ENC_V + ENC_A + [out])
    else:
        raise SystemExit(f"unknown segment type: {kind}")
    return out


def join_segments(files, plan, tmp):
    tr = plan.get("transition", {"type": "cut"})
    out = os.path.join(tmp, "joined.mp4")
    durs = [duration(p) for p in files]
    td0 = 0.0 if tr.get("type", "cut") == "cut" else float(tr.get("duration", 0.3))
    starts, acc = [], 0.0
    for d in durs:
        starts.append(acc); acc += d - td0
    plan["_seg_starts"] = starts
    if tr.get("type", "cut") == "cut" or len(files) == 1:
        lst = os.path.join(tmp, "list.txt")
        with open(lst, "w") as f:
            for p in files:
                f.write(f"file '{p}'\n")
        run(["ffmpeg", "-y", "-hide_banner", "-f", "concat", "-safe", "0", "-i", lst,
             "-c", "copy", out])
        return out
    td = float(tr.get("duration", 0.3))
    name = tr["type"]  # any ffmpeg xfade name: fade, slideleft, slideup, circleopen, zoomin...
    cmd = ["ffmpeg", "-y", "-hide_banner"]
    for p in files:
        cmd += ["-i", p]
    fc, vprev, aprev, acc = [], "0:v", "0:a", durs[0]
    for i in range(1, len(files)):
        off = acc - td
        fc.append(f"[{vprev}][{i}:v]xfade=transition={name}:duration={td}:offset={off:.3f}[v{i}]")
        fc.append(f"[{aprev}][{i}:a]acrossfade=d={td}[a{i}]")
        vprev, aprev = f"v{i}", f"a{i}"
        acc += durs[i] - td
    cmd += ["-filter_complex", ";".join(fc), "-map", f"[{vprev}]", "-map", f"[{aprev}]"]
    run(cmd + ENC_V + ENC_A + [out])
    return out


# ----------------------------------------------------------------- text / captions
POS = {"top": (8, 300), "center": (5, 0), "bottom": (2, 420), "lower": (2, 650)}


def build_ass(plan, total):
    st = plan.get("style", {})
    font = st.get("font", "Inter Black")
    lines = [
        "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}",
        "WrapStyle: 0", "ScaledBorderAndShadow: yes", "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, "
        "Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    ]

    def style(name, size, color, outline_c, outline, box=False, box_c="#000000", align=5, mv=0, fnt=None):
        bs = 3 if box else 1
        back = hex_to_ass(box_c, 0x30) if box else hex_to_ass("#000000", 0x80)
        if box:  # libass draws the opaque box with OutlineColour; Outline = padding
            outline_c, outline = box_c, max(outline, 18)
        lines.append(f"Style: {name},{fnt or font},{size},{hex_to_ass(color)},{hex_to_ass(color)},"
                     f"{hex_to_ass(outline_c, 0x10 if box else 0)},{back},0,0,0,0,100,100,0,0,{bs},{outline},"
                     f"{0 if box else 2},{align},70,70,{mv},1")

    cap = plan.get("captions") or {}
    style("Cap", cap.get("size", 82), cap.get("color", "#FFFFFF"), "#000000",
          cap.get("outline", 6), align=2, mv=cap.get("margin_v", 520),
          fnt=cap.get("font", font))
    events = []

    presets = plan.get("text_presets", {})
    for i, t in enumerate(plan.get("texts", [])):
        if t.get("preset"):
            t = {**presets.get(t["preset"], {}), **t}
        align, mv = POS.get(t.get("pos", "center"), (5, 0))
        name = f"T{i}"
        style(name, t.get("size", 90), t.get("color", "#FFFFFF"), t.get("outline_color", "#000000"),
              t.get("outline", 0 if t.get("box") else 5), box=t.get("box", False),
              box_c=t.get("box_color", "#000000"), align=align, mv=t.get("margin_v", mv),
              fnt=t.get("font"))
        s, e = float(t["start"]), float(t.get("end", total))
        anim = t.get("anim", "pop")
        if t.get("lines"):  # rich multi-line title: each line its own font/size/colour
            parts = []
            for ln in t["lines"]:
                tx = ln["text"].upper() if ln.get("upper") else ln["text"]
                o = r"{\fn%s\fs%d\c%s\i%d\shad3\4c&H000000&\4a&H70&%s}" % (ln.get("font", font), ln.get("size", t.get("size", 90)),
                                              hex_to_ass(ln.get("color", t.get("color", "#FFFFFF"))),
                                              1 if ln.get("italic") else 0,
                                              r"\bord%s" % ln["outline"] if "outline" in ln else "")
                parts.append(o + ass_escape(tx))
            txt = "\\N".join(parts)
            t = {**t, "text": "".join(l["text"] for l in t["lines"])}
        else:
            txt = ass_escape(t["text"])
        tag = ""
        if anim == "pop":
            tag = r"{\fscx30\fscy30\t(0,140,\fscx112\fscy112)\t(140,240,\fscx100\fscy100)\fad(0,150)}"
        elif anim == "fade":
            tag = r"{\fad(250,250)}"
        elif anim == "slide":
            m = t.get("margin_v", mv)
            y = {8: m, 5: H // 2, 2: H - m}.get(align, H // 2)
            tag = r"{\move(%d,%d,%d,%d,0,220)\fad(120,150)}" % (W // 2, y + 140, W // 2, y)
        elif anim == "typewriter":
            raw = t["text"]
            step = min(0.05, (e - s) / max(len(raw), 1) / 2)
            for k in range(1, len(raw) + 1):
                ks = s + (k - 1) * step
                ke = s + k * step if k < len(raw) else e
                events.append((ks, ke, name, ass_escape(raw[:k])))
            continue
        events.append((s, e, name, tag + txt))

    cevs = caption_events(plan, cap, total)
    if cap.get("hide_during_titles", True):
        spans = [(float(t["start"]), float(t.get("end", total)))
                 for t in plan.get("texts", []) + plan.get("overlays", [])
                 if not t.get("keep_captions") and "start" in t]
        cevs = [c for c in cevs if not any(c[0] < b and c[1] > a for a, b in spans)]
    events += cevs
    lines += ["", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    for s, e, name, txt in events:
        lines.append(f"Dialogue: 0,{ass_time(s)},{ass_time(e)},{name},,0,0,0,,{txt}")
    return "\n".join(lines) + "\n"


def parse_srt(path):
    words = []
    blocks = re.split(r"\n\s*\n", open(path, encoding="utf-8").read().strip())
    for b in blocks:
        ls = b.strip().splitlines()
        tl = next((l for l in ls if "-->" in l), None)
        if not tl:
            continue
        a, z = [x.strip().replace(",", ".") for x in tl.split("-->")]
        to = lambda x: sum(float(p) * m for p, m in zip(x.split(":"), (3600, 60, 1)))
        text = " ".join(ls[ls.index(tl) + 1:])
        s, e = to(a), to(z)
        toks = text.split()
        tot = sum(len(w) + 1 for w in toks) or 1
        cur = s
        for w in toks:
            d = (e - s) * (len(w) + 1) / tot
            words.append({"w": w, "s": cur, "e": cur + d}); cur += d
    return words


def caption_events(plan, cap, total):
    if not cap:
        return []
    if "words" in cap:
        words = cap["words"]
        if isinstance(words, str):
            words = json.load(open(words))
    elif "srt" in cap:
        words = parse_srt(cap["srt"])
    elif "script" in cap:  # evenly timed by character length
        toks = cap["script"].split()
        s, e = float(cap.get("start", 0)), float(cap.get("end", total))
        tot = sum(len(w) + 1 for w in toks) or 1
        words, cur = [], s
        for w in toks:
            d = (e - s) * (len(w) + 1) / tot
            words.append({"w": w, "s": cur, "e": cur + d}); cur += d
    else:
        return []
    n = int(cap.get("words_per_line", 3))
    upper = cap.get("uppercase", True)
    hl = hex_to_ass(cap.get("highlight", "#FFE600"))
    mode = cap.get("mode", "highlight")  # highlight | plain | word
    kws = {k.lower().strip(".,!?") for k in cap.get("keywords", [])}
    kwc = hex_to_ass(cap.get("keyword_color", cap.get("highlight", "#FFD400")))

    def kw(d):
        return (r"{\c%s}%s{\r}" % (kwc, ass_escape(d))) if d.lower().strip(".,!?") in kws else ass_escape(d)
    ev = []
    for i in range(0, len(words), n):
        chunk = words[i:i + n]
        disp = [(w["w"].upper() if upper else w["w"]) for w in chunk]
        if mode == "plain":
            ev.append((chunk[0]["s"], chunk[-1]["e"], "Cap",
                       r"{\fscx80\fscy80\t(0,90,\fscx100\fscy100)}" + " ".join(kw(d) for d in disp)))
            continue
        for j, w in enumerate(chunk):
            end = chunk[j + 1]["s"] if j + 1 < len(chunk) else w["e"]
            if mode == "word":
                txt = r"{\fscx70\fscy70\t(0,80,\fscx105\fscy105)\t(80,140,\fscx100\fscy100)}" + kw(disp[j])
            else:
                parts = []
                for k, d in enumerate(disp):
                    if k == j:
                        parts.append(r"{\c%s\fscx112\fscy112}%s{\r}" % (hl, ass_escape(d)))
                    else:
                        parts.append(ass_escape(d))
                txt = " ".join(parts)
            ev.append((w["s"], end, "Cap", txt))
    return ev


# --------------------------------------------------------------------- effects
def make_light_leak(tmp, color):
    """Warm radial light-leak frame (RGBA) used for flash transitions."""
    from PIL import Image, ImageDraw, ImageFilter
    c = color.lstrip("#"); rgb = tuple(int(c[i:i+2], 16) for i in (0, 2, 4))
    im = Image.new("RGBA", (W, H), rgb + (150,))
    d = ImageDraw.Draw(im)
    d.ellipse((W*0.05, H*0.15, W*1.05, H*0.75), fill=(255, 250, 235, 255))
    d.ellipse((-W*0.4, H*0.5, W*0.5, H*1.1), fill=(255, 120, 30, 200))
    im = im.filter(ImageFilter.GaussianBlur(160))
    p = os.path.join(tmp, "leak.png"); im.save(p)
    return p


def make_whoosh(tmp):
    p = os.path.join(tmp, "whoosh.wav")
    run(["ffmpeg", "-y", "-hide_banner", "-f", "lavfi", "-i", "anoisesrc=d=0.6:c=pink:a=0.6",
         "-af", "bandpass=f=1200:width_type=o:w=1.5,afade=t=in:d=0.35:curve=exp,"
         "afade=t=out:st=0.35:d=0.25,aecho=0.6:0.3:40:0.3", "-ar", "48000", "-ac", "2", p])
    return p


# --------------------------------------------------------------------- final pass
def finalize(joined, plan, tmp):
    total = duration(joined)
    out = plan["output"]
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    ass_path = os.path.join(tmp, "overlay.ass")
    with open(ass_path, "w", encoding="utf-8") as f:
        f.write(build_ass(plan, total))

    cmd = ["ffmpeg", "-y", "-hide_banner", "-i", joined]
    idx = 1
    fdir = plan.get("fonts_dir") or next((d for d in ["reels/assets/fonts", os.path.normpath(os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "../../../../reels/assets/fonts"))] if os.path.isdir(d)), "")
    vchain = f"[0:v]ass='{ass_path}'" + (f":fontsdir='{os.path.abspath(fdir)}'" if fdir and os.path.isdir(fdir) else "")
    if plan.get("vignette"):
        vchain += ",vignette=PI/5"
    if plan.get("progress_bar"):
        pb = plan["progress_bar"]
        col = pb.get("color", "#FFFFFF").lstrip("#") if isinstance(pb, dict) else "FFFFFF"
        vchain += (f",drawbox=x=0:y={H-14}:w='iw*t/{total:.3f}':h=14:color=0x{col}@0.9:t=fill")
    vchain += "[vt]"
    fc = [vchain]
    vlast = "vt"
    flashes = list(plan.get("flashes", []))
    starts = plan.get("_seg_starts", [])
    for k, sg in enumerate(plan.get("segments", [])):
        if sg.get("flash_in") and k < len(starts) and starts[k] > 0:
            flashes.append(starts[k])
    flashes = sorted(set(round(f, 3) for f in flashes))
    if flashes:
        leak = make_light_leak(tmp, plan.get("flash_color", "#FFB13B"))
        for k, ft in enumerate(flashes):
            cmd += ["-loop", "1", "-t", f"{total:.3f}", "-i", leak]
            a0 = max(ft - 0.14, 0)
            fc.append(f"[{idx}:v]format=rgba,fade=t=in:st={a0:.3f}:d=0.14:alpha=1,"
                      f"fade=t=out:st={ft+0.06:.3f}:d=0.32:alpha=1[lk{k}]")
            fc.append(f"[{vlast}][lk{k}]overlay=0:0:enable='between(t,{a0:.3f},{ft+0.4:.3f})'[vf{k}]")
            vlast = f"vf{k}"; idx += 1
    # image overlays (titles from make_title.py, stickers, HyperFrames PNG): pop/fade in at a time
    for k, ov in enumerate(plan.get("overlays", [])):
        S = float(ov["start"]); E = float(ov.get("end", total))
        cmd += ["-loop", "1", "-t", f"{total:.3f}", "-i", ov["src"]]
        wpx = int(ov.get("width", 0))
        base = f"[{idx}:v]format=rgba"
        if wpx:
            base += f",scale={wpx}:-1"
        if ov.get("anim", "pop") == "pop":
            base += (f",scale=w='trunc(iw*if(lt(t-{S},0.14),0.35+4.9*max(t-{S},0),"
                     f"if(lt(t-{S},0.24),1.04-0.4*(t-{S}-0.14),1))/2)*2':h=-2:eval=frame")
        base += f",fade=t=in:st={S:.3f}:d=0.1:alpha=1,fade=t=out:st={max(E-0.12,S):.3f}:d=0.12:alpha=1[ov{k}]"
        fc.append(base)
        pos = ov.get("pos", "center")
        y = {"top": "300", "center": "(H-h)/2", "lower": "H*0.58-h/2", "bottom": "H-h-420"}.get(pos, pos)
        fc.append(f"[{vlast}][ov{k}]overlay=x=(W-w)/2:y={y}:enable='between(t,{S:.3f},{E:.3f})'[vo{k}]")
        vlast = f"vo{k}"; idx += 1
    logo = plan.get("logo")
    if logo:
        cmd += ["-i", logo["src"]]
        lw = logo.get("width", 180)
        op = logo.get("opacity", 0.85)
        pos = {"top-right": f"W-w-50:120", "top-left": "50:120", "bottom-right": "W-w-50:H-h-200",
               "bottom-left": "50:H-h-200", "center": "(W-w)/2:(H-h)/2"}[logo.get("pos", "top-right")]
        fc.append(f"[{idx}:v]scale={lw}:-1,format=rgba,colorchannelmixer=aa={op}[lg]")
        fc.append(f"[{vlast}][lg]overlay={pos}[vl]")
        vlast = "vl"; idx += 1

    # audio
    amix = [f"[0:a]volume={plan.get('clip_audio_volume', 1.0)}[a0]"]
    labels = ["a0"]
    if flashes and plan.get("sfx_on_flash", True):
        wh = make_whoosh(tmp)
        for k, ft in enumerate(flashes):
            cmd += ["-i", wh]
            d = int(max(ft - 0.25, 0) * 1000)
            amix.append(f"[{idx}:a]adelay={d}|{d},volume={plan.get('sfx_volume', 0.35)},"
                        f"aformat=sample_rates=48000:channel_layouts=stereo[sx{k}]")
            labels.append(f"sx{k}"); idx += 1
    vo = plan.get("voiceover")
    if vo:
        cmd += ["-i", vo["src"]]
        delay = int(float(vo.get("start", 0)) * 1000)
        amix.append(f"[{idx}:a]adelay={delay}|{delay},volume={vo.get('volume', 1.0)},"
                    f"aformat=sample_rates=48000:channel_layouts=stereo[vo]")
        labels.append("vo"); idx += 1
    mu = plan.get("music")
    if mu:
        cmd += ["-stream_loop", "-1", "-ss", str(mu.get("offset", 0)), "-i", mu["src"]]
        fo = float(mu.get("fade_out", 1.5))
        amix.append(f"[{idx}:a]atrim=0:{total:.3f},volume={mu.get('volume', 0.25)},"
                    f"afade=t=in:d={mu.get('fade_in', 0.3)},afade=t=out:st={max(total-fo,0):.3f}:d={fo},"
                    f"aformat=sample_rates=48000:channel_layouts=stereo[mu]")
        if mu.get("duck", True) and len(labels) > 0:
            speech = "+".join(labels)
            amix.append(f"[{']['.join(labels)}]amix=inputs={len(labels)}:normalize=0[sp]" if len(labels) > 1
                        else f"[{labels[0]}]anull[sp]")
            amix.append("[sp]asplit[sp1][sp2]")
            amix.append("[mu][sp1]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[mud]")
            amix.append("[sp2][mud]amix=inputs=2:normalize=0[am]")
        else:
            labels.append("mu")
            amix.append(f"[{']['.join(labels)}]amix=inputs={len(labels)}:normalize=0[am]")
        idx += 1
    else:
        amix.append(f"[{']['.join(labels)}]amix=inputs={len(labels)}:normalize=0[am]" if len(labels) > 1
                    else "[a0]anull[am]")
    if plan.get("loudnorm", True):
        amix.append("[am]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
    else:
        amix.append("[am]anull[aout]")
    fc += amix
    cmd += ["-filter_complex", ";".join(fc), "-map", f"[{vlast}]", "-map", "[aout]",
            "-t", f"{total:.3f}", "-movflags", "+faststart"]
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", str(plan.get("crf", 19)),
            "-pix_fmt", "yuv420p", "-r", str(FPS), "-profile:v", "high"] + ENC_A + [out]
    run(cmd)
    return out, total


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    plan_path = os.path.abspath(sys.argv[1])
    plan = json.load(open(plan_path, encoding="utf-8"))
    os.chdir(os.path.dirname(plan_path) if plan.get("relative_to_plan") else os.getcwd())
    tmp = tempfile.mkdtemp(prefix="reel_")
    try:
        segs = []
        for i, s in enumerate(plan["segments"]):
            print(f"[{i+1}/{len(plan['segments'])}] {s.get('type','clip')} {s.get('src','')}", flush=True)
            segs.append(render_segment(s, i, tmp, plan))
        joined = join_segments(segs, plan, tmp)
        out, total = finalize(joined, plan, tmp)
        print(f"OK -> {out}  ({total:.1f}s, {os.path.getsize(out)/1e6:.1f} MB)")
    finally:
        if not plan.get("keep_temp"):
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
