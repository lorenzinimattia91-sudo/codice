"""Mixa effetti sonori + musica in assets/sfx.wav seguendo sfx.json (scritto da build.py)."""
import json, subprocess, numpy as np
SR = 48000
SFX_GAIN = 0.12   # effetti appena percettibili: non devono mai coprire la voce
MUSIC = 0.13     # musica di sottofondo quasi impercettibile
LIB = "/home/user/codice/.claude/skills/media-use/audio/assets/sfx/"
cfg = json.load(open("sfx.json")); N = int((cfg["total"] + .5) * SR)
out = np.zeros(N, np.float32)
rng = np.random.default_rng(7)
t_ = lambda d: np.arange(int(d * SR)) / SR
def load(path):
    a = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(a, np.float32).copy()
def env(x, a=.005, r=.05):
    n = len(x); e = np.ones(n, np.float32); na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nr: e[-nr:] *= np.linspace(1, 0, nr)
    return x * e
def bp(x, lo, hi):  # passa banda grezzo con FFT
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x)).astype(np.float32)
def norm(x, p=.9): return (x / (np.abs(x).max() + 1e-9) * p).astype(np.float32)
def tone(f, d, a=.005, r=.02): return env(np.sin(2 * np.pi * f * t_(d)).astype(np.float32), a, r)
def sil(d): return np.zeros(int(d * SR), np.float32)
def cat(*xs): return np.concatenate(xs)
def keys():
    x = sil(.8)
    for k, st in enumerate([0, .09, .17, .3, .42, .55]):
        d = .18; tt = t_(d); f = [3200, 4100, 5300, 6100][k % 4]
        s = (np.sin(2*np.pi*f*tt) + .6*np.sin(2*np.pi*f*1.47*tt) + .4*np.sin(2*np.pi*f*2.13*tt)) * np.exp(-tt * 28)
        i = int(st * SR); x[i:i + len(s)] += s.astype(np.float32)
    return norm(x)
def noise(d): return rng.standard_normal(int(d * SR)).astype(np.float32)
def roller(): x = bp(noise(.9), 200, 1800); return norm(env(x * (.6 + .4*np.sin(2*np.pi*3*t_(.9))), .1, .2))
def thud(): tt = t_(.35); return norm((np.sin(2*np.pi*(90 - 40*tt)*tt) * np.exp(-tt*14)).astype(np.float32))
def mall(): x = bp(noise(3.5), 150, 900); return norm(env(x, .6, 1.4), .5)
def tick(n=8, gap=.25):
    c = bp(noise(.02), 2000, 8000); c = env(c, .001, .015); x = sil(n * gap)
    for k in range(n): i = int(k * gap * SR); x[i:i + len(c)] += c
    return norm(x)
def scribble(): x = bp(noise(.7), 1500, 6000) * (.5 + .5*np.abs(np.sin(2*np.pi*7*t_(.7)))); return norm(env(x, .02, .1), .7)
def ring():  # squillo di telefono: due toni modulati, 2 squilli
    tt = t_(.9); b = (np.sin(2*np.pi*1000*tt) + np.sin(2*np.pi*1250*tt)) * (np.sign(np.sin(2*np.pi*20*tt)) * .5 + .5)
    b = env(b.astype(np.float32), .01, .05); return norm(cat(b, sil(.35), b))
def clock(): return tick(int(4 / .5), .5)
def birds():
    x = sil(2.6)
    for st, f0 in [(.1, 3800), (.35, 4300), (1.2, 3600), (1.45, 4100), (2.0, 4500)]:
        tt = t_(.12); s = np.sin(2*np.pi*(f0 + 3000*tt)*tt) * np.sin(np.pi*tt/.12); i = int(st*SR); x[i:i+len(s)] += s.astype(np.float32)
    return norm(x, .6)
def van(): x = bp(noise(1.4), 60, 500) * np.sin(np.pi*t_(1.4)/1.4); return norm(x.astype(np.float32), .7)
def hold(d):  # musica d'attesa da centralino, in banda telefonica
    mel = [523, 659, 784, 659, 587, 698, 880, 698, 523, 659, 784, 1047, 988, 784, 659, 587]
    nd = .22; x = cat(*[env((np.sin(2*np.pi*f*t_(nd)) + .3*np.sin(2*np.pi*2*f*t_(nd))).astype(np.float32), .01, .06) for f in mel])
    x = np.tile(x, int(d / len(x) * SR) + 1)[:int(d * SR)]
    return norm(bp(x, 300, 3400), .55)
def busy():  # linea che cade: clic + tono di occupato italiano 425 Hz
    c = env(noise(.03), .001, .02) * .8; b = cat(*[cat(tone(425, .2), sil(.2)) for _ in range(4)])
    return norm(cat(c, sil(.15), b))
def chirp(): return norm(cat(tone(880, .08), tone(1320, .1)), .5)
def tear(): x = bp(noise(.45), 800, 7000) * (np.abs(np.sin(2*np.pi*23*t_(.45)))); return norm(env(x.astype(np.float32), .01, .08), .7)
def pages():
    x = sil(1.6); f = env(bp(noise(.08), 1000, 6000), .005, .05)
    for k in range(7): i = int(k * .2 * SR); x[i:i+len(f)] += f
    return norm(x, .7)
LIBMAP = {"stamp": "impact-bass-1.mp3", "pop": "pop.mp3", "ding": "chime.mp3", "hit": "impact-bass-2.mp3", "click": "click.mp3",
          "error": "error.mp3", "impact": "impact-bass-1.mp3", "impact2": "impact-bass-2.mp3", "ping": "ping.mp3",
          "whoosh": "whoosh-short.mp3", "riser": "riser.mp3", "chime": "chime.mp3", "dreamup": "sparkle.mp3", "notif": "notification.mp3", "sparkle": "sparkle.mp3"}
def clink():
    x = sil(1.0)
    for st, f in [(.0, 2600), (.35, 3100), (.7, 2900)]:
        tt = t_(.25); c = (np.sin(2*np.pi*f*tt) + .5*np.sin(2*np.pi*f*2.7*tt)) * np.exp(-tt*25); i = int(st*SR); x[i:i+len(c)] += c.astype(np.float32)
    return norm(x, .7)
def tvbuzz(): return norm(env(bp(noise(1.6), 300, 2500), .2, .5), .4)
def tics():
    x = sil(1.2); c = env(bp(noise(.03), 1500, 6000), .001, .02)
    for k in range(6): i = int(k * .17 * SR); x[i:i+len(c)] += c
    return norm(x, .7)
def hangup(): return norm(cat(env(noise(.04), .001, .03), sil(.05), thud()[:int(.25*SR)]), .8)
def counter(): return tick(10, .08)
def phonefx(): return norm(env(bp(noise(3.0), 400, 3000) * .3, .3, .6), .3)
def halfring():
    tt = t_(.6); b = (np.sin(2*np.pi*1000*tt) + np.sin(2*np.pi*1250*tt)) * (np.sign(np.sin(2*np.pi*20*tt)) * .5 + .5)
    return norm(env(b.astype(np.float32), .01, .2), .6)
def lockclick():
    c1 = env(bp(noise(.025), 1500, 7000), .001, .02); c2 = env(bp(noise(.03), 800, 4000), .001, .025)
    return norm(cat(c1, sil(.05), c2 * .8, sil(.1)))
def fuse(): x = bp(noise(1.4), 2500, 9000) * (.5 + .5 * np.abs(np.sin(2*np.pi*13*t_(1.4)))); return norm(env(x.astype(np.float32), .05, .3), .6)
def buzz():
    tt = t_(1.5); x = np.sin(2*np.pi*150*tt) * (np.sign(np.sin(2*np.pi*1.6*tt)) * .5 + .5); return norm(bp(env(x.astype(np.float32), .02, .1), 100, 900), .7)
def news():  # stacco "notiziario": tre note di ottone sintetico
    x = cat(*[env((np.sin(2*np.pi*f*t_(d)) + .5*np.sin(2*np.pi*2*f*t_(d)) + .25*np.sin(2*np.pi*3*f*t_(d))).astype(np.float32), .01, .08)
              for f, d in [(523, .14), (659, .14), (784, .45)]])
    return norm(x, .7)
SYN = {"news": news, "lockclick": lockclick, "fuse": fuse, "buzz": buzz, "keys": keys, "roller": roller, "thud": thud, "mall": mall, "tick": tick, "scribble": scribble, "ring": ring, "clock": clock,
       "birds": birds, "van": van, "holdA": lambda: hold(2.4), "holdB": lambda: hold(2.0), "busy": busy, "chirp": chirp,
       "tear": tear, "pages": pages, "clink": clink, "tvbuzz": tvbuzz, "tics": tics, "hangup": hangup,
       "counter": counter, "phonefx": phonefx, "halfring": halfring, "holdL": lambda: hold(3.0)}
cache = {}
for c in cfg["cues"]:
    n = c["n"]
    if n not in cache:
        if n in LIBMAP:
            x = load(LIB + LIBMAP[n])
            if n == "riser": x = x[-int(2.4 * SR):]; x = env(x, .3, .05)
            if n in ("stamp", "impact", "hit", "impact2"): x = env(x[:int(1.2 * SR)], .001, .4)
            cache[n] = norm(x)
        else:
            cache[n] = SYN[n]()
    x = cache[n] * c["v"] * SFX_GAIN; i = max(int(c["t"] * SR), 0); j = min(i + len(x), N); out[i:j] += x[:j - i]
# musica natalizia originale sintetizzata: glockenspiel + campanelli + basso + pad, bassa sotto la voce
def xmas(d, bpm=116):
    beat = 60 / bpm; n = int(d * SR); x = np.zeros(n, np.float32)
    def add(sig, t):
        i = int(t * SR)
        if i >= n: return
        j = min(i + len(sig), n); x[i:j] += sig[:j - i]
    def glock(f, dur=.9):
        tt = t_(dur); return ((np.sin(2*np.pi*f*tt) + .35*np.sin(2*np.pi*f*2.76*tt) + .15*np.sin(2*np.pi*f*5.4*tt)) * np.exp(-tt*5)).astype(np.float32)
    def bell():
        return env(bp(noise(.09), 6000, 12000), .002, .07) * .5
    C = {"C": [261.6, 329.6, 392.0], "Am": [220.0, 261.6, 329.6], "F": [174.6, 220.0, 261.6], "G": [196.0, 246.9, 293.7]}
    prog = ["C", "Am", "F", "G", "C", "Am", "F", "G"]
    mel = [[0, 4, 7, 12], [9, 7, 4, 0], [5, 9, 12, 9], [7, 11, 14, 11], [12, 11, 9, 7], [9, 12, 16, 12], [5, 4, 2, 5], [7, 11, 7, 2]]
    bar = 4 * beat; t0 = 0.0; k = 0
    while t0 < d:
        ch = prog[k % 8]; root = C[ch][0]
        pad = sum(np.sin(2*np.pi*f*t_(bar)) for f in C[ch]).astype(np.float32) / 3
        add(env(pad, .4, .5) * .18, t0)
        for b in range(4):
            add(env((np.sin(2*np.pi*root/2*t_(beat*.9))).astype(np.float32), .01, .2) * .35, t0 + b * beat)
            add(glock(261.6 * 2 ** (mel[k % 8][b] / 12) * 2) * .30, t0 + b * beat)
            for h in range(2): add(bell() * (.6 if h == 0 else .35), t0 + b * beat + h * beat / 2)
        t0 += bar; k += 1
    return norm(x, .8)
m = xmas(cfg["total"] + .5)[:N]
g = np.full(N, MUSIC, np.float32); g[:int(.4 * SR)] = np.linspace(0, MUSIC, int(.4 * SR))
g[-2 * SR:] *= np.linspace(1, 0, 2 * SR)
out += m * g
out = np.clip(out, -1, 1)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ac", "2", "assets/sfx.wav"],
               input=out.tobytes(), check=True)
print("sfx ok", len(cfg["cues"]), "suoni")
