import base64, json, subprocess, sys, urllib.request
VOICE, STYLE, TEXT, OUT = sys.argv[1], sys.argv[2], open(sys.argv[3]).read(), sys.argv[4]
body = {"contents": [{"parts": [{"text": STYLE + "\n\n" + TEXT}]}],
        "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
req = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash-tts:generateContent",
      data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": "dummy"})
d = json.load(urllib.request.urlopen(req, timeout=600))
pcm = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "-", "-ar", "48000", OUT], input=pcm, check=True)
