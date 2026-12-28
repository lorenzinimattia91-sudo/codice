#!/usr/bin/env python3
"""Copertina Reel 3 — solo grafica (stile copertine Reel 1-2): sfondo scuro rosso, impronta digitale oro, domanda."""
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920
GOLD = (255, 194, 59)
# sfondo radiale rosso scuro -> nero
bg = Image.new("RGB", (W, H))
px = bg.load()
for y in range(H):
    for x in range(0, W):
        d = math.hypot((x - W/2) / (W*0.75), (y - H*0.40) / (H*0.55))
        t = max(0.0, 1 - d)
        px[x, y] = (int(8 + 62*t), int(3 + 8*t), int(3 + 8*t))
im = bg.convert("RGBA")
def layer(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def glow(l, r=22):
    g = l.filter(ImageFilter.GaussianBlur(r)); im.alpha_composite(g); im.alpha_composite(l)
# archi decorativi oro negli angoli
L = layer(); d = ImageDraw.Draw(L)
for k in range(3):
    d.arc([-800 + k*30, 1560 + k*25, 400 + k*30, 2760], 270, 360, fill=GOLD + (110 - k*30,), width=4)
    d.arc([620 - k*30, -650 - k*25, 1800 - k*30, 520], 90, 180, fill=GOLD + (110 - k*30,), width=4)
im.alpha_composite(L)
# impronta digitale
L = layer(); d = ImageDraw.Draw(L); cx, cy = 540, 560
for k in range(10):
    r = 36 + k*30
    rot = k*37
    for s, e in [(0, 250), (275, 340)]:
        d.arc([cx - r*0.78, cy - r, cx + r*0.78, cy + r], s + rot, e + rot, fill=GOLD, width=13)
glow(L, 26)
# connettore tratteggiato
L = layer(); d = ImageDraw.Draw(L)
pts = [(540 + 40*math.sin(t/9), 920 + t*1.6) for t in range(0, 70)]
for i in range(0, len(pts) - 2, 4):
    d.line([pts[i], pts[i+2]], fill=(255, 255, 255, 170), width=6)
im.alpha_composite(L)
blk = lambda s: ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", s)
bold = lambda s: ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", s)
pf = lambda s: ImageFont.truetype("hf/assets/fonts/PlayfairDisplay-Italic.ttf", s)
def ctext(y, t, f, fill, g=False):
    L = layer(); d = ImageDraw.Draw(L); w = d.textlength(t, font=f)
    d.text(((W - w)/2, y), t, font=f, fill=fill)
    if g:
        gl = L.filter(ImageFilter.GaussianBlur(14)); im.alpha_composite(gl)
    im.alpha_composite(L)
ctext(1060, "La domanda che conta:", pf(80), (255, 255, 255))
ctext(1170, "COSA RESTA", blk(116), GOLD, True)
ctext(1300, "DEL TUO MODO", blk(116), GOLD, True)
ctext(1430, "DI BALLARE?", blk(116), GOLD, True)
# sottolineatura a goccia
L = layer(); d = ImageDraw.Draw(L)
for i in range(-300, 301):
    th = 7 * (1 - (i/300)**2)
    d.line([(540 + i, 1590 - th/2), (540 + i, 1590 + th/2)], fill=GOLD)
glow(L, 8)
# bottone GUARDA IL REEL
L = layer(); d = ImageDraw.Draw(L)
d.rounded_rectangle([250, 1660, 830, 1770], 55, fill=(20, 8, 6, 230), outline=GOLD, width=5)
d.rounded_rectangle([300, 1690, 352, 1740], 10, outline=(255, 255, 255), width=5)
d.polygon([(318, 1702), (318, 1728), (340, 1715)], fill=(255, 255, 255))
d.text((380, 1688), "GUARDA IL REEL", font=bold(50), fill=(255, 255, 255))
glow(L, 10)
im.convert("RGB").save("copertina_identita.jpg", quality=93)
print("ok")
