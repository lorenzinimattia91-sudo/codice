#!/usr/bin/env python3
"""Voce del reel con Gemini TTS (voce Charon, tono da maestro). Uso: python3 voce_gemini.py [voce]"""
import base64, json, subprocess, sys, urllib.request
VOICE = sys.argv[1] if len(sys.argv) > 1 else "Charon"
MODEL = "gemini-3.8-flash-tts"
STYLE = ("Leggi in italiano come un maestro esperto di bachata sensuale: voce profonda, calma, autorevole e ispirata, "
         "Ritmo scorrevole e sicuro, da parlato naturale (circa tre parole al secondo), pause brevi tra le frasi, enfasi delicata sulle parole chiave. "
         "Nessun tono pubblicitario.\n\n")
text = open(sys.argv[2] if len(sys.argv)>2 else "copione.txt").read()
body = {"contents": [{"parts": [{"text": STYLE + text}]}],
        "generationConfig": {"responseModalities": ["AUDIO"],
                             "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
                             data=json.dumps(body).encode(),
                             headers={"Content-Type": "application/json", "x-goog-api-key": "dummy"})  # chiave iniettata dal proxy
d = json.load(urllib.request.urlopen(req, timeout=600))
pcm = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "-",
                "-ar", "48000", (sys.argv[3] if len(sys.argv)>3 else "assets/voce.wav")], input=pcm, check=True)
print("assets/voce.wav", VOICE)
