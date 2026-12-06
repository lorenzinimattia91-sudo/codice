#!/usr/bin/env python3
"""Render a big "hook" title as a transparent PNG: gradient fill, 3D extrusion, outline, glow, italic slant.
Used as an `overlays` item in render_reel.py (pop/fade animation there).

Usage:
  python3 make_title.py spec.json out.png
  python3 make_title.py --preset clone_hook --small-top "NON STA PIÙ" --big "Funzionando" -o title.png

spec = {"width": 1000, "lines": [
   {"text": "LE CANONICHE", "font": "Montserrat:ExtraBold", "size": 44, "fill": "#FFFFFF", "tracking": 6, "align": "right"},
   {"text": "40 ore", "font": "Anton", "size": 300, "fill": ["#FFE36A", "#F7A21B"], "extrude": 14,
    "extrude_color": "#8A4A00", "outline": 4, "outline_color": "#5A2E00", "skew": -8, "glow": "#FFB000"},
   {"text": "A SETTIMANA", "font": "Montserrat:ExtraBold", "size": 44, "fill": "#FFFFFF", "tracking": 6, "align": "left"}]}
Fonts: a file path, or a name looked up in reels/assets/fonts and system fonts; "Name:Style" picks a variable-font
instance (e.g. Montserrat:ExtraBold). Colours: "#RRGGBB" or [top, bottom] vertical gradient.
"""
import argparse
import glob
import json
import os
import subprocess

from PIL import Image, ImageDraw, ImageFilter, ImageFont

REPO_FONTS = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../reels/assets/fonts"))
FONT_DIRS = ["reels/assets/fonts", REPO_FONTS, os.path.expanduser("~/.fonts"), "/usr/share/fonts"]

PRESETS = {
    # giant condensed word, small spaced caps above/below (clone-AI style)
    "clone_hook": {"width": 1000, "lines": [
        {"key": "small_top", "font": "Montserrat:ExtraBold", "size": 40, "fill": "#FFFFFF", "tracking": 5,
         "align": "right", "skew": -8, "shadow": True},
        {"key": "big", "font": "Anton", "size": 290, "fill": ["#F4FF6B", "#3EE03A"], "extrude": 12,
         "extrude_color": "#0F5A12", "outline": 4, "outline_color": "#0B3D0C", "skew": -8, "glow": "#7CFF3A"},
        {"key": "small_bottom", "font": "Montserrat:ExtraBold", "size": 40, "fill": "#FFFFFF", "tracking": 5,
         "align": "left", "skew": -8, "shadow": True}]},
    "clone_hook_gold": {"base": "clone_hook", "big": {"fill": ["#FFE66B", "#F59A12"], "extrude_color": "#7A3E00",
                                                       "outline_color": "#5A2E00", "glow": "#FFB000"}},
    "clone_hook_red": {"base": "clone_hook", "big": {"fill": ["#FF8A6B", "#E3262F"], "extrude_color": "#5E0A0E",
                                                      "outline_color": "#3D0609", "glow": "#FF4A3A"}},
}


def find_font(name):
    if os.path.isfile(name):
        return name, None
    fam, _, style = name.partition(":")
    key = fam.lower().replace(" ", "")
    cands = []
    for d in FONT_DIRS:
        cands += glob.glob(os.path.join(d, "**", "*.[ot]tf"), recursive=True)
    best = [c for c in cands if os.path.basename(c).lower().replace(" ", "").startswith(key)]
    if style and not any("[" in b for b in best):
        styled = [b for b in best if style.lower() in os.path.basename(b).lower()]
        best = styled or best
    if not best:  # fall back to fontconfig
        out = subprocess.run(["fc-match", "-f", "%{file}", name.replace(":", ":style=")],
                             stdout=subprocess.PIPE, text=True).stdout
        return out, None
    best.sort(key=lambda b: ("italic" in b.lower(), len(b)))
    return best[0], style or None


def load_font(name, size):
    path, style = find_font(name)
    f = ImageFont.truetype(path, size)
    if style:
        try:
            f.set_variation_by_name(style)
        except Exception:
            pass
    return f


def gradient(size, top, bottom):
    w, h = size
    t = tuple(int(top.lstrip("#")[i:i+2], 16) for i in (0, 2, 4))
    b = tuple(int(bottom.lstrip("#")[i:i+2], 16) for i in (0, 2, 4))
    g = Image.new("RGBA", (1, h))
    for y in range(h):
        k = y / max(h - 1, 1)
        g.putpixel((0, y), tuple(int(t[i] + (b[i] - t[i]) * k) for i in range(3)) + (255,))
    return g.resize((w, h))


def rgb(c):
    c = c.lstrip("#"); return tuple(int(c[i:i+2], 16) for i in (0, 2, 4))


def text_mask(text, font, tracking):
    # draw char by char to support letter spacing
    asc, desc = font.getmetrics()
    widths = [font.getlength(ch) for ch in text]
    w = int(sum(widths) + tracking * max(len(text) - 1, 0)) + 4
    h = asc + desc + 4
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    x = 2
    for ch, cw in zip(text, widths):
        d.text((x, 2), ch, font=font, fill=255)
        x += cw + tracking
    return m.crop(m.getbbox() or (0, 0, w, h))


def render_line(ln):
    font = load_font(ln.get("font", "Anton"), int(ln.get("size", 120)))
    mask = text_mask(ln["text"], font, ln.get("tracking", 0))
    pad = int(ln.get("size", 120) * 0.25) + ln.get("extrude", 0)
    W, H = mask.width + 2 * pad, mask.height + 2 * pad
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    big = Image.new("L", (W, H), 0); big.paste(mask, (pad, pad))
    if ln.get("glow"):
        g = Image.new("RGBA", (W, H), rgb(ln["glow"]) + (0,))
        g.putalpha(big.filter(ImageFilter.GaussianBlur(ln.get("size", 120) * 0.12)).point(lambda v: int(v * 0.8)))
        canvas.alpha_composite(g)
    if ln.get("shadow"):
        s = Image.new("RGBA", (W, H), (0, 0, 0, 0)); s.putalpha(big.filter(ImageFilter.GaussianBlur(4)).point(lambda v: int(v * .7)))
        canvas.alpha_composite(s, (3, 4))
    ex = int(ln.get("extrude", 0))
    if ex:
        ec = rgb(ln.get("extrude_color", "#000000"))
        for k in range(ex, 0, -1):
            layer = Image.new("RGBA", (W, H), ec + (0,)); layer.putalpha(big)
            canvas.alpha_composite(layer, (k // 2, k))
    oc = int(ln.get("outline", 0))
    if oc:
        o = Image.new("RGBA", (W, H), rgb(ln.get("outline_color", "#000000")) + (0,))
        o.putalpha(big.filter(ImageFilter.MaxFilter(oc * 2 + 1)))
        canvas.alpha_composite(o)
    fill = ln.get("fill", "#FFFFFF")
    if isinstance(fill, list):
        bb = big.getbbox()
        f = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        f.paste(gradient((W, bb[3] - bb[1]), fill[0], fill[1]), (0, bb[1]))
    else:
        f = Image.new("RGBA", (W, H), rgb(fill) + (255,))
    f.putalpha(big)
    canvas.alpha_composite(f)
    skew = ln.get("skew", 0)
    if skew:
        import math
        k = math.tan(math.radians(-skew))
        extra = int(abs(k) * H)
        canvas = canvas.transform((W + extra, H), Image.AFFINE, (1, k, -extra if k > 0 else 0, 0, 1, 0),
                                  resample=Image.BICUBIC)
    return canvas.crop(canvas.getbbox())


def build(spec):
    imgs = [(render_line(l), l) for l in spec["lines"] if l.get("text")]
    width = max(spec.get("width", 0), max(i.width for i, _ in imgs))
    gap = spec.get("gap", -10)
    height = sum(i.height for i, _ in imgs) + gap * (len(imgs) - 1)
    out = Image.new("RGBA", (width, max(height, 1)), (0, 0, 0, 0))
    big_w = max(i.width for i, _ in imgs)
    left0 = (width - big_w) // 2
    y = 0
    for im, l in imgs:
        a = l.get("align", "center")
        x = {"left": left0, "right": left0 + big_w - im.width}.get(a, (width - im.width) // 2)
        out.alpha_composite(im, (max(x, 0), y))
        y += im.height + gap
    mw = spec.get("max_width", 1000)
    if out.width > mw:
        out = out.resize((mw, int(out.height * mw / out.width)), Image.LANCZOS)
    return out


def from_preset(name, values):
    p = PRESETS[name]
    if "base" in p:
        base = json.loads(json.dumps(PRESETS[p["base"]]))
        for l in base["lines"]:
            if l["key"] in p:
                l.update(p[l["key"]])
        p = base
    p = json.loads(json.dumps(p))
    for l in p["lines"]:
        l["text"] = values.get(l["key"], "")
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec", nargs="?"); ap.add_argument("out", nargs="?")
    ap.add_argument("--preset"); ap.add_argument("--small-top", default="")
    ap.add_argument("--big", default=""); ap.add_argument("--small-bottom", default="")
    ap.add_argument("-o")
    a = ap.parse_args()
    if a.preset:
        spec = from_preset(a.preset, {"small_top": a.small_top, "big": a.big, "small_bottom": a.small_bottom})
        out = a.o
    else:
        spec = json.load(open(a.spec)); out = a.out
    img = build(spec)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    img.save(out)
    print(f"OK -> {out} {img.size}")


if __name__ == "__main__":
    main()
