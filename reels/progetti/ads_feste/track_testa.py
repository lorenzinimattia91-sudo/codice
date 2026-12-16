"""Traccia la testa in taglio_hd.mp4 con RetinaFace (facexlib, pesi locali di SadTalker/gfpgan).
Scrive testa.json: [t, cx, top_fronte, larghezza_viso, angolo_gradi] in pixel 1080x1920, smussati."""
import cv2, json, numpy as np, torch
from facexlib.detection import init_detection_model
torch.set_num_threads(8)
net = init_detection_model("retinaface_resnet50", half=False, device="cpu",
                           model_rootpath="/home/user/codice/.claude/skills/avatar-local/vendor/SadTalker/gfpgan/weights")
cap = cv2.VideoCapture("taglio_hd.mp4"); fps = cap.get(cv2.CAP_PROP_FPS)
S, STEP = 3.0, 3            # analizzo a 360x640, un fotogramma su 3 (10 al secondo)
raw, k = [], 0
while True:
    ok, fr = cap.read()
    if not ok: break
    if k % STEP == 0:
        small = cv2.resize(fr, (360, 640))
        with torch.no_grad(): b = net.detect_faces(small, 0.8)
        if len(b):
            x1, y1, x2, y2, sc, *lm = max(b, key=lambda r: (r[2] - r[0]) * (r[3] - r[1]))
            ang = np.degrees(np.arctan2(lm[3] - lm[1], lm[2] - lm[0]))   # occhio sx -> occhio dx
            raw.append((k / fps, (x1 + x2) / 2 * S, y1 * S, (x2 - x1) * S, ang))
        else: raw.append((k / fps, None, None, None, None))
    k += 1
t = np.array([r[0] for r in raw]); out = []
for j in (1, 2, 3, 4):
    v = np.array([np.nan if r[j] is None else r[j] for r in raw], float)
    ok = ~np.isnan(v); v = np.interp(t, t[ok], v[ok])
    m = np.array([np.median(v[max(i - 2, 0):i + 3]) for i in range(len(v))])
    out.append(np.convolve(np.pad(m, 2, mode="edge"), np.ones(5) / 5, "valid"))
print("campioni", len(raw), "visi trovati", sum(r[1] is not None for r in raw))
json.dump([[round(a, 3), round(b), round(c), round(d), round(e, 1)] for a, b, c, d, e in zip(t, *out)], open("testa.json", "w"))
