"""Accorcia leggermente le pause della voce (assets/voce_lunga.wav -> assets/voce.wav) e riallinea voce.words.json.
Ogni pausa > MIN_GAP s scende al 60% della sua durata (mai sotto KEEP_MIN s).
Le pause di SUSPENSE (dopo "…", "?" o prima delle parole di svolta) restano quasi intere (SUSP_RATIO)."""
import numpy as np, subprocess, json, re, difflib
from faster_whisper import WhisperModel
SRC, MIN_GAP, RATIO, KEEP_MIN, SR = "assets/voce_lunga.wav", 0.25, 0.5, 0.22, 48000
SUSP_RATIO = 0.85
MAX_KEEP, MAX_SUSP = 0.45, 0.75  # tetto: nessuna pausa oltre questi secondi (regola: niente silenzi lunghi)
SVOLTA = {"oggi", "questo", "poi", "ma", "quindi", "giorno"}  # pausa prima di queste parole = suspense
nm = lambda s: re.sub(r"[^\wàèéìòù]", "", s.lower())
S = open("copione_voce.txt").read().split()
MODEL = WhisperModel('small', device='cpu', compute_type='int8')


def align(path):
    a16 = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ar', '16000', '-ac', '1', '-f', 's16le', '-'],
                                       capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    segs, _ = MODEL.transcribe(a16, language='it', word_timestamps=True)
    W = [dict(w=w.word.strip(), s=w.start, e=w.end) for s in segs for w in s.words]
    A, B, T = [nm(s) for s in S], [nm(w["w"]) for w in W], [None] * len(S)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                T[i1 + k] = (W[j1 + k]["s"], W[j1 + k]["e"])
        elif tag == "replace" and j2 > j1:
            s0, e0, m = W[j1]["s"], W[j2 - 1]["e"], i2 - i1
            for k in range(m):
                T[i1 + k] = (s0 + (e0 - s0) * k / m, s0 + (e0 - s0) * (k + 1) / m)
    for i in range(len(T)):
        if T[i] is None:
            p = next((T[j][1] for j in range(i - 1, -1, -1) if T[j]), 0)
            q = next((T[j][0] for j in range(i + 1, len(T)) if T[j]), p + .3)
            T[i] = (p, max(p + .05, q))
    return T


T0 = align(SRC)


def suspense(t):
    """vero se la pausa al tempo t segue un '…'/'?' o precede una parola di svolta"""
    for i in range(len(S) - 1):
        if T0[i][1] - 0.15 <= t <= T0[i + 1][0] + 0.15:
            return S[i].endswith(("…", "?")) or nm(S[i + 1]) in SVOLTA
    return False


x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', SRC, '-ac', '1', '-f', 's16le', '-ar', str(SR), '-'],
                                 capture_output=True).stdout, np.int16).astype(np.float32) / 32768
hop = SR // 100
rms = np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, 'same'))[::hop]
quiet = rms < 10 ** (-38 / 20)
cuts, i, n = [], 0, len(quiet)
while i < n:
    if quiet[i]:
        j = i
        while j < n and quiet[j]:
            j += 1
        d = (j - i) * 0.01
        if d > MIN_GAP and i > 0 and j < n:
            mid = (i + j) / 2 * 0.01
            keep = min(MAX_SUSP, d * SUSP_RATIO) if suspense(mid) else min(MAX_KEEP, max(KEEP_MIN, d * RATIO))
            cuts.append((mid - (d - keep) / 2, mid + (d - keep) / 2))
        i = j
    else:
        i += 1
print("pause accorciate", len(cuts), "- tolti", round(sum(b - a for a, b in cuts), 2), "s")
keep, prev = [], 0
for a, b in cuts:
    keep.append((prev, a)); prev = b
keep.append((prev, len(x) / SR))
fade, out = int(.01 * SR), []
for a, b in keep:
    seg = x[int(a * SR):int(b * SR)].copy()
    if len(seg) > 2 * fade:
        seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
    out.append(seg)
y = np.concatenate(out)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-ac', '2', 'assets/voce.wav'],
               input=y.astype(np.float32).tobytes(), check=True)
# tempi parola per parola sul file nuovo
T = align("assets/voce.wav")
json.dump([dict(w=S[i], s=round(T[i][0], 3), e=round(T[i][1], 3)) for i in range(len(S))],
          open("voce.words.json", "w"), ensure_ascii=False, indent=0)
print("nuova durata voce", round(len(y) / SR, 2), "s")
