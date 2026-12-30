"""python3 -B copertina.py <cartella lavoro> <secondo originale> <out.jpg> [numero sequenza]"""
import sys,os
W,T,O=sys.argv[1:4]; N=sys.argv[4] if len(sys.argv)>4 else "01"
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.argv=["build",W]
import build as b
from PIL import Image,ImageDraw,ImageFilter
b.load(); p=b.dance(min(range(b.NT),key=lambda i:abs(b.ts[i]-float(T))),False)
# fascia scura sfumata al centro per leggere il testo
m=Image.new("L",p.size,0); ImageDraw.Draw(m).rectangle((0,790,1080,1330),fill=175)
p=Image.composite(Image.new("RGBA",p.size,(22,4,8,255)),p,m.filter(ImageFilter.GaussianBlur(75)))
def fit(s,w):
    z=60
    while b.F(b.BEB,z+2).getlength(s)<w: z+=2
    return b.F(b.BEB,z)
b.text(p,540,870,"BACHATA SENSUAL",fit("BACHATA SENSUAL",880),b.WH)
b.text(p,540,1055,"TUTORIAL IN 20 SEC",fit("TUTORIAL IN 20 SEC",880),b.GREEN,glow=.8)
d=ImageDraw.Draw(p); d.rounded_rectangle((330,1165,750,1265),50,fill=b.GOLD)
d.text((540,1218),f"SEQUENZA {N}",font=b.F(b.BEB,78),fill=(30,8,8),anchor="mm")
p.convert("RGB").save(O,quality=95)
