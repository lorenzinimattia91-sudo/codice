#!/usr/bin/env python3
"""Copertina Reel 3: fotogramma c13 13.5s + domanda. Uso: python3 copertina.py <frame.png>"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
W,H=1080,1920
im=ImageEnhance.Contrast(Image.open(sys.argv[1]).convert('RGB').resize((W,H))).enhance(1.1)
ov=Image.new('L',(W,H)); od=ImageDraw.Draw(ov)
for y in range(H):
    a = 0.88 if y<300 else (0.88-0.5*(y-300)/500 if y<800 else (0.38 if y<1050 else min(0.95,0.38+0.57*(y-1050)/400)))
    od.line([(0,y),(W,y)],fill=int(a*255))
im=Image.composite(Image.new('RGB',(W,H),(8,4,2)),im,ov)
GOLD=(255,194,59)
blk=lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf',s)
pf=lambda s: ImageFont.truetype('hf/assets/fonts/PlayfairDisplay-Italic.ttf',s)
def ctext(y,t,f,fill,glow=None):
    d=ImageDraw.Draw(im); w=d.textlength(t,font=f)
    if glow:
        g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).text(((W-w)/2,y),t,font=f,fill=glow)
        g=g.filter(ImageFilter.GaussianBlur(18)); im.paste(g,(0,0),g)
    ImageDraw.Draw(im).text(((W-w)/2,y),t,font=f,fill=fill)
ctext(200,"?",pf(380),GOLD,glow=(255,194,59,200))
ctext(1090,"La domanda che conta:",pf(84),(255,255,255))
ctext(1205,"COSA RESTA",blk(118),(255,255,255))
ctext(1335,"DEL TUO MODO",blk(118),(255,255,255))
ctext(1465,"DI BALLARE?",blk(130),GOLD,glow=(255,194,59,140))
ImageDraw.Draw(im).rounded_rectangle([330,1635,750,1643],4,fill=GOLD)
im.save('copertina_identita.jpg',quality=93)
