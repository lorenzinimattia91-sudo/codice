#!/usr/bin/env python3
"""Genera il piano render_reel per 'La connessione' (tempi = voce_final.words.json)."""
import json
IN = "reels/input/connessione/"
GOLD, RED, WHITE, GREY = "#FFC23B", "#E3262F", "#FFFFFF", "#BDBDBD"
segs, texts = [], []

def clip(n, a, b, dur):  # porta il tratto a-b della clip a durare dur (rallenty se serve)
    segs.append({"type": "clip", "src": f"{IN}clip{n}.mp4", "start": a, "end": b, "speed": round((b - a) / dur, 3),
                 "mute": True, "grade": {"contrast": 1.08, "saturation": 0.9, "brightness": -0.03}, "punch_in": 0.0015})

def card(dur, c2="#3A0508"):
    segs.append({"type": "gradient", "color": "#000000", "color2": c2, "duration": dur, "grain": True, "flash_in": True})

def t(text, s, e, mv=330, size=96, color=WHITE, font="Bebas Neue", italic=False, anim="pop"):
    texts.append({"start": s, "end": e, "pos": "top", "margin_v": mv, "anim": anim,
                  "lines": [{"text": text, "font": font, "size": size, "color": color, "italic": italic}]})

def it(text, s, e, mv=330, size=84, color=WHITE, anim="fade"):
    t(text, s, e, mv, size, color, "Playfair Display", True, anim)

# 1 hook
clip(3, 0, 3.6, 4.3)
t("LA CONNESSIONE", 0.0, 2.2, 360, 150, GOLD)
it("non è il contatto.", 0.85, 2.2, 540)
it("È ciò che accade", 2.25, 4.3, 360, 88)
it("attraverso il contatto.", 2.85, 4.3, 470, 88, GOLD)
# 2 passi, figure, sequenze
clip(1, 0, 4.7, 4.7)
it("Siamo abituati a pensare…", 4.35, 6.6, 330)
t("PASSI", 6.6, 9.0, 440, 120); t("FIGURE", 7.35, 9.0, 560, 120); t("SEQUENZE", 8.1, 9.0, 680, 120)
# 3 card: viene prima
card(5.2)
it("Ma c'è qualcosa", 9.05, 11.2, 700, 96); it("che viene prima.", 9.7, 11.2, 820, 96)
t("LA CONNESSIONE", 11.25, 14.2, 760, 150, GOLD)
it("E non è una sola.", 12.6, 14.2, 940, 84)
# 4 infografica tre connessioni
card(3.0, "#2A1A05")
it("Connessione con…", 14.2, 17.2, 520, 80, GREY)
t("① IL SUOLO", 14.8, 17.2, 680, 130, GOLD); t("② LA MUSICA", 15.6, 17.2, 840, 130, WHITE); t("③ IL PARTNER", 16.6, 17.2, 1000, 130, RED)
# 5 terra
clip(2, 0, 6.4, 6.4)
t("TUTTO COMINCIA DA TERRA", 17.25, 19.75, 330, 104, GOLD)
t("CAMBIO DI PESO", 19.85, 23.6, 330, 100); t("PRESSIONE", 20.9, 23.6, 440, 100); t("EQUILIBRIO", 22.0, 23.6, 550, 100, GOLD)
# 6 infografica: l'energia sale dal suolo
card(7.1, "#2A1A05")
it("Il suolo ci restituisce energia", 23.65, 30.7, 330, 72, GREY)
t("SUOLO", 23.7, 30.7, 1240, 120, GOLD)
t("↑", 25.3, 30.7, 1110, 110, GOLD); t("CORPO", 26.2, 30.7, 980, 120)
t("↑", 27.0, 30.7, 850, 110, GOLD); t("MOVIMENTO", 27.5, 30.7, 720, 120)
t("↑", 28.4, 30.7, 590, 110, GOLD); t("COMUNICAZIONE", 29.4, 30.7, 460, 120, GOLD)
# 7 punti di connessione
clip(4, 0, 7.0, 7.0)
it("E qui accade qualcosa di straordinario.", 30.75, 32.85, 330, 70)
t("PUNTI DI CONNESSIONE", 32.9, 37.7, 330, 104, GOLD)
t("MANI", 35.05, 37.7, 450, 100); t("BRACCIA", 35.75, 37.7, 560, 100); t("BUSTO", 36.5, 37.7, 670, 100); t("BACINO", 37.1, 37.7, 780, 100)
# 8 card: non spingere
card(6.5)
it("L'intenzione arriva al partner.", 37.75, 40.3, 640, 78)
it("Ma attenzione:", 39.85, 41.2, 760, 78, GREY)
t("NON SPINGERE", 41.2, 44.2, 860, 130, RED); t("NON TIRARE", 41.75, 44.2, 1000, 130, RED); t("NON IMPORRE", 42.75, 44.2, 1140, 130, RED)
# 9 crea le condizioni
clip(3, 3.6, 8.8, 9.0)
t("CREA LE CONDIZIONI", 44.25, 49.2, 330, 104, GOLD)
it("percepire", 46.4, 49.2, 450, 84); it("accogliere", 47.35, 49.2, 550, 84); it("trasformare", 48.3, 49.2, 650, 84, GOLD)
it("Chi riceve non è un corpo passivo.", 49.25, 51.4, 330, 70)
t("È PARTE ATTIVA DEL DIALOGO", 51.45, 53.2, 330, 100, GOLD)
# 10 card: la musica
card(4.8, "#2A1A05")
t("E POI… LA MUSICA", 53.25, 58.0, 700, 130, GOLD)
it("Non basta andare a tempo.", 54.25, 58.0, 860, 80)
it("Bisogna ascoltare ciò che suggerisce.", 55.4, 58.0, 960, 64, GREY)
# 11 verbi musicali
clip(4, 13.0, 17.4, 4.4)
for w, s in [("SALIRE", 58.0), ("SCENDERE", 58.8), ("SOSPENDERE", 59.55), ("ACCELERARE", 60.45), ("RALLENTARE", 61.45)]:
    t(w, s, 62.4, 330 + 110 * ["SALIRE", "SCENDERE", "SOSPENDERE", "ACCELERARE", "RALLENTARE"].index(w), 100, GOLD if w == "SOSPENDERE" else WHITE)
# 12 fisarmonica
card(2.6, "#3A0508")
it("È qui che entra in gioco", 62.45, 65.0, 700, 80)
t("L'EFFETTO FISARMONICA", 63.4, 65.0, 820, 124, GOLD)
# 13 livelli (scala)
clip(2, 6.4, 12.95, 7.0)
it("Il corpo cambia livello", 65.0, 68.15, 330, 76)
t("ALTO  ━━", 67.55, 68.15, 450, 110, GOLD); t("MEDIO  ━━", 66.9, 68.15, 570, 110); t("BASSO  ━━", 66.2, 68.15, 690, 110, RED)
it("si espande · si raccoglie", 68.15, 70.1, 330, 82)
it("si allunga · si comprime", 70.1, 72.0, 330, 82, GOLD)
# 14 sfumature
clip(4, 17.4, 21.3, 4.6)
it("Non per aggiungere figure…", 72.05, 73.3, 330, 76)
it("ma per dare forma fisica", 73.3, 76.6, 330, 76); t("ALLE SFUMATURE DELLA MUSICA", 74.6, 76.6, 440, 96, GOLD)
# 15 card integra
card(3.0)
it("E quando tutto questo si integra…", 76.65, 79.6, 760, 80)
t("SUCCEDE QUALCOSA DI DIVERSO", 78.2, 79.6, 880, 100, GOLD)
# 16 onda continua
clip(4, 7.0, 13.0, 8.7)
it("Non più azioni separate.", 79.65, 82.1, 330, 80)
t("DIVENTA CONTINUO", 82.15, 83.3, 330, 120, GOLD)
t("UN'ONDA", 83.35, 88.3, 330, 120, GOLD)
t("SUOLO →", 84.05, 88.3, 450, 96); t("CORPO →", 85.25, 88.3, 550, 96); t("ALTRO CORPO →", 86.5, 88.3, 650, 96); t("TRASFORMAZIONE", 87.45, 88.3, 750, 96, GOLD)
# 17 non muovere qualcuno
clip(1, 4.7, 10.3, 5.5)
it("La vera connessione", 88.35, 91.35, 330, 84); t("NON È MUOVERE QUALCUNO", 89.6, 91.35, 450, 100, RED)
it("È creare un", 91.4, 93.8, 330, 84); t("DIALOGO", 92.3, 93.8, 440, 150, GOLD)
# 18 card: sentire interpretare diventare
card(2.6, "#2A1A05")
t("SENTIRE", 93.85, 96.4, 700, 130); t("INTERPRETARE", 94.8, 96.4, 840, 130); t("DIVENTARE MOVIMENTO", 95.7, 96.4, 980, 120, GOLD)
# 19 eseguire vs abitare
card(4.2)
it("La differenza tra", 96.45, 100.6, 640, 80, GREY)
t("ESEGUIRE UNA BACHATA", 97.75, 100.6, 760, 110, GREY)
it("e imparare davvero", 98.75, 100.6, 900, 80)
t("AD ABITARLA", 99.85, 100.6, 1010, 150, GOLD)
# 20 chiusura
card(6.3)
t("SABOR LATINO", 100.65, 106.9, 560, 150, WHITE, anim="fade")
t("DANCE EXPERIENCE", 100.65, 106.9, 710, 90, GOLD, anim="fade")
it("Non imparare soltanto a ballare.", 102.35, 106.9, 900, 70, GREY)
t("IMPARA A SENTIRE", 103.85, 106.9, 1000, 130, GOLD)
t("saborlatinolivorno.com", 104.8, 106.9, 1160, 56, GREY, font="Montserrat", anim="fade")

plan = {"output": "reels/output/connessione_bachata.mp4", "fit": "fill", "transition": {"type": "cut"},
        "segments": segs, "texts": texts, "vignette": True, "progress_bar": False,
        "voiceover": {"src": "reels/progetti/connessione_bachata/assets/voce_final.wav", "start": 0, "volume": 1.0},
        "music": {"src": ".claude/skills/promo-video/music/inspired-ambient-141686.mp3", "volume": 0.14, "duck": True,
                  "fade_in": 1, "fade_out": 2.5},
        "sfx_on_flash": True, "sfx_volume": 0.25}
tot = sum(s.get("duration", 0) or 0 for s in segs) + sum((s["end"] - s["start"]) / s["speed"] for s in segs if s["type"] == "clip")
print("durata segmenti", round(tot, 2))
json.dump(plan, open("/home/user/codice/reels/plans/connessione_bachata.json", "w"), ensure_ascii=False, indent=1)
