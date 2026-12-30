import requests,base64,subprocess,sys
voice,style,out,txtf=sys.argv[1:5]
txt=open(txtf).read().replace("\n"," ").strip()
r=requests.post("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash-tts:generateContent",
 headers={"x-goog-api-key":"proxy"},timeout=600,json={"contents":[{"parts":[{"text":style+"\n"+txt}]}],
 "generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":voice}}}}})
if r.status_code!=200: print(r.status_code,r.text[:300]); sys.exit(1)
d=base64.b64decode(r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
raw=out+".raw"; open(raw,"wb").write(d)
inp=["-i",raw] if d[:4]==b"RIFF" else ["-f","s16le","-ar","24000","-ac","1","-i",raw]
subprocess.run(["ffmpeg","-y","-v","error",*inp,"-ar","48000",out+".wav"],check=True)
print("ok")
