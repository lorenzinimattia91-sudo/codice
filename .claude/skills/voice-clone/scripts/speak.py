#!/usr/bin/env python3
"""Say a script with the user's cloned voice.

Usage:
  python3 speak.py --voice reels/assets/voice/mattia --text "Ciao a tutti..." -o reels/input/voce.wav
  python3 speak.py --voice reels/assets/voice/mattia --file copione.txt -o reels/input/voce.wav \
      [--engine chatterbox|elevenlabs] [--lang it] [--exaggeration 0.5 --cfg 0.5] [--speed 1.0]

Engines
  chatterbox  (default) free, local, open-source (Resemble AI Chatterbox Multilingual).
              Needs: pip install chatterbox-tts ; network access to huggingface.co (first run
              downloads ~2 GB of weights). Runs on CPU: about 2-6x slower than real time.
  elevenlabs  paid API, best Italian quality. Needs ELEVENLABS_API_KEY injected by the
              environment (request_credential for api.elevenlabs.io; never in chat).
              The first call creates an Instant Voice Clone from full_clean.wav and stores
              its id in <voice>/elevenlabs.json.

Output: the wav plus <out>.words.json (sentence-level timing, for captions) and <out>.srt.
Sentences are generated one at a time and joined with the pause length from profile.json,
so long scripts stay stable and keep the user's rhythm.
"""
import argparse
import json
import sys
import os
import re
import subprocess
import tempfile


def sentences(text):
    text = re.sub(r"\s+", " ", text.strip())
    parts = re.split(r"(?<=[.!?…])\s+", text)
    out = []
    for p in parts:  # keep chunks short: Chatterbox is most stable under ~250 chars
        while len(p) > 240:
            cut = p.rfind(",", 0, 240)
            cut = cut if cut > 60 else p.rfind(" ", 0, 240)
            out.append(p[:cut + 1].strip()); p = p[cut + 1:].strip()
        if p:
            out.append(p)
    return out


def load_profile(vdir):
    p = os.path.join(vdir, "profile.json")
    return json.load(open(p)) if os.path.exists(p) else {"suggested": {}}


def tts_chatterbox(chunks, vdir, a, prof, tmp):
    import torch
    import torchaudio as ta
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    torch.set_num_threads(os.cpu_count() or 4)
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    try:
        model = ChatterboxMultilingualTTS.from_pretrained(device=dev, t3_model=a.t3)
    except TypeError:  # older package without V3 support
        model = ChatterboxMultilingualTTS.from_pretrained(device=dev)
    sug = prof.get("suggested", {}).get("chatterbox", {})
    ex = a.exaggeration if a.exaggeration is not None else sug.get("exaggeration", 0.5)
    cfg = a.cfg if a.cfg is not None else sug.get("cfg_weight", 0.5)
    ref = a.ref or os.path.join(vdir, "reference.wav")
    files = []
    for i, c in enumerate(chunks):
        print(f"[{i+1}/{len(chunks)}] {c[:60]}", flush=True)
        wav = model.generate(c, language_id=a.lang, audio_prompt_path=ref,
                             exaggeration=ex, cfg_weight=cfg,
                             temperature=a.temperature if a.temperature is not None else sug.get("temperature", 0.8))
        f = os.path.join(tmp, f"s{i:03d}.wav")
        ta.save(f, wav, model.sr)
        files.append(f)
    return files


def tts_elevenlabs(chunks, vdir, a, prof, tmp):
    import requests
    key = os.environ.get("ELEVENLABS_API_KEY", "x")  # the proxy injects the real key
    base = "https://api.elevenlabs.io/v1"
    meta_p = os.path.join(vdir, "elevenlabs.json")
    if os.path.exists(meta_p):
        voice_id = json.load(open(meta_p))["voice_id"]
    else:
        with open(os.path.join(vdir, "full_clean.wav"), "rb") as fh:
            r = requests.post(f"{base}/voices/add", headers={"xi-api-key": key},
                              data={"name": os.path.basename(vdir.rstrip("/")),
                                    "remove_background_noise": "true"},
                              files=[("files", ("voice.wav", fh, "audio/wav"))], timeout=300)
        r.raise_for_status()
        voice_id = r.json()["voice_id"]
        json.dump({"voice_id": voice_id}, open(meta_p, "w"))
        print("Voce ElevenLabs creata:", voice_id)
    vs = prof.get("suggested", {}).get("elevenlabs",
                                       {"stability": 0.5, "similarity_boost": 0.85, "style": 0.2})
    if a.speed:
        vs = dict(vs, speed=a.speed)
    files = []
    for i, c in enumerate(chunks):
        print(f"[{i+1}/{len(chunks)}] {c[:60]}", flush=True)
        prev = chunks[i - 1] if i else None
        nxt = chunks[i + 1] if i + 1 < len(chunks) else None
        body = {"text": c, "model_id": a.model or "eleven_multilingual_v2",
                "language_code": a.lang, "voice_settings": vs}
        if prev: body["previous_text"] = prev
        if nxt: body["next_text"] = nxt
        r = requests.post(f"{base}/text-to-speech/{voice_id}?output_format=mp3_44100_128",
                          headers={"xi-api-key": key}, json=body, timeout=300)
        if r.status_code == 400 and "language_code" in r.text:
            body.pop("language_code")
            r = requests.post(f"{base}/text-to-speech/{voice_id}?output_format=mp3_44100_128",
                              headers={"xi-api-key": key}, json=body, timeout=300)
        r.raise_for_status()
        f = os.path.join(tmp, f"s{i:03d}.mp3")
        open(f, "wb").write(r.content)
        files.append(f)
    return files


# Nota: un'istruzione lunga in italiano viene LETTA ad alta voce. Usare una frase breve in inglese
# che finisce con ":" (formato consigliato da Google), poi il testo.
GEMINI_STYLE = ("Sei un narratore italiano madrelingua, pronuncia italiana perfetta, nessun accento straniero. "
                "Racconta come un doppiatore che narra una storia vera a un amico: voce calda, umana, naturale, espressiva, "
                "intonazione narrativa, pause brevi sui puntini, enfasi sulle parole forti. Testo:\n")


def tts_gemini(chunks, vdir, a, prof, tmp):
    """Gemini TTS (Google AI Studio). Chiave iniettata dal proxy (header x-goog-api-key, host
    generativelanguage.googleapis.com). Un'unica richiesta per tutto il copione: intonazione coerente."""
    import base64
    import requests
    model = a.model or "gemini-2.5-pro-preview-tts"
    voice = a.gemini_voice or "Charon"
    text = (a.style or GEMINI_STYLE) + " ".join(chunks)
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    body = {"contents": [{"parts": [{"text": text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    r = requests.post(url, json=body, headers={"x-goog-api-key": os.environ.get("GEMINI_API_KEY", "proxy-injected")},
                      timeout=600)
    if r.status_code != 200:
        raise SystemExit(f"Gemini {r.status_code}: {r.text[:600]}")
    part = r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]
    raw = base64.b64decode(part["data"])
    f = os.path.join(tmp, "s000.wav")
    if raw[:4] == b"RIFF":  # alcuni modelli rispondono gia' in WAV
        open(f, "wb").write(raw)
        return [trim_style(f, chunks[0], tmp)]
    pcm = os.path.join(tmp, "g.pcm")
    open(pcm, "wb").write(raw)
    rate = 24000
    mt = part.get("mimeType", "")
    if "rate=" in mt:
        rate = int(mt.split("rate=")[1].split(";")[0])
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", pcm, f], check=True)
    return [trim_style(f, chunks[0], tmp)]


def trim_style(f, first_sentence, tmp):
    """Gemini a volte LEGGE ad alta voce l'istruzione di stile: taglia tutto prima della prima parola del copione."""
    try:
        import re
        import numpy as np
        from faster_whisper import WhisperModel
    except ImportError:
        print("ATTENZIONE: faster-whisper non installato, controlla a orecchio che l'istruzione non sia letta")
        return f
    norm = lambda x: re.sub(r"[^\wàèéìòù]", "", x.lower())
    target = norm(first_sentence.split()[0])
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ar", "16000", "-ac", "1", "-f", "s16le", "-"],
                         capture_output=True).stdout
    audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    model = WhisperModel("small", device="cpu", compute_type="int8")
    off = 0.0
    for _ in range(4):  # whisper a volte si ferma dopo l'istruzione in inglese: riparte da li'
        segs, _ = model.transcribe(audio[int(off * 16000):], language="it", word_timestamps=True)
        words = [w for seg in segs for w in seg.words]
        if not words:
            break
        for w in words:
            if norm(w.word) == target:
                st = off + w.start
                if st < 0.6:
                    return f
                out = os.path.join(tmp, "s000_trim.wav")
                subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{max(0, st - 0.12):.3f}", "-i", f,
                                "-af", "afade=t=in:d=0.04", out], check=True)
                return out
        off += words[-1].end + 0.05
    return f


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                 "-of", "csv=p=0", f], stdout=subprocess.PIPE, text=True).stdout)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", default="reels/assets/voice/voce_reel", help="cartella voce (default: voce ufficiale voce_reel)")
    ap.add_argument("--text"); ap.add_argument("--file")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--engine", default="chatterbox", choices=["chatterbox", "elevenlabs", "gemini"])
    ap.add_argument("--lang", default="it")
    ap.add_argument("--exaggeration", type=float); ap.add_argument("--cfg", type=float)
    ap.add_argument("--speed", type=float, help="velocità finale (0.8-1.2), senza cambiare il tono")
    ap.add_argument("--pause", type=float, help="pausa tra frasi in s (default: dal profilo)")
    ap.add_argument("--model", help="model id ElevenLabs (default eleven_multilingual_v2)")
    ap.add_argument("--t3", default="v3", help="Chatterbox multilingual: v3 (default, migliore) o v2")
    ap.add_argument("--ref", help="campione di riferimento alternativo (wav 8-15 s di parlato pulito)")
    ap.add_argument("--temperature", type=float)
    ap.add_argument("--no-clean", action="store_true")
    ap.add_argument("--gemini-voice", help="voce Gemini (es. Charon, Orus, Fenrir, Iapetus, Algieba, Sadaltager)")
    ap.add_argument("--style", help="istruzione di stile per Gemini (tono, ritmo)")
    a = ap.parse_args()
    sp = os.path.join(a.voice, "settings.json")
    st = json.load(open(sp)) if os.path.exists(sp) else {}
    for k_arg, k_set in [("exaggeration", "exaggeration"), ("cfg", "cfg"), ("temperature", "temperature"),
                         ("gemini_voice", "gemini_voice"), ("model", "model"), ("speed", "speed")]:
        if getattr(a, k_arg) is None and k_set in st:
            setattr(a, k_arg, st[k_set])
    if a.t3 == "v3" and st.get("t3"):
        a.t3 = st["t3"]
    if a.engine == "chatterbox" and st.get("engine") and "--engine" not in sys.argv:
        a.engine = st["engine"]
    text = a.text if a.text else open(a.file, encoding="utf-8").read()
    chunks = sentences(text)
    prof = load_profile(a.voice)
    pause = a.pause if a.pause is not None else min(prof.get("suggested", {}).get(
        "pause_between_sentences_s", 0.3), 0.3)  # reels want tight pauses
    tmp = tempfile.mkdtemp(prefix="voice_")
    fn = {"chatterbox": tts_chatterbox, "elevenlabs": tts_elevenlabs, "gemini": tts_gemini}[a.engine]
    files = fn(chunks, a.voice, a, prof, tmp)
    if a.engine == "gemini":  # un solo file per tutto il copione
        chunks = [" ".join(chunks)]

    # trim each sentence, then join with natural pauses; keep timing for captions
    trimmed, t, words, srt = [], 0.0, [], []
    for i, (f, c) in enumerate(zip(files, chunks)):
        g = os.path.join(tmp, f"t{i:03d}.wav")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f, "-af",
                        "silenceremove=start_periods=1:start_threshold=-40dB,areverse,"
                        "silenceremove=start_periods=1:start_threshold=-40dB,areverse,"
                        "aresample=44100", "-ac", "1", g], check=True)
        d = dur(g)
        toks = c.split()
        tot = sum(len(w) + 1 for w in toks) or 1
        cur = t
        for w in toks:
            wd = d * (len(w) + 1) / tot
            words.append({"w": w, "s": round(cur, 3), "e": round(cur + wd, 3)}); cur += wd
        fmt = lambda x: f"{int(x//3600):02d}:{int(x%3600//60):02d}:{int(x%60):02d},{int(x*1000%1000):03d}"
        srt.append(f"{i+1}\n{fmt(t)} --> {fmt(t+d)}\n{c}\n")
        trimmed.append(g)
        t += d + (pause if i + 1 < len(files) else 0)
    sil = os.path.join(tmp, "sil.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
                    f"anullsrc=r=44100:cl=mono", "-t", str(pause), sil], check=True)
    lst = os.path.join(tmp, "l.txt")
    with open(lst, "w") as fh:
        for i, g in enumerate(trimmed):
            fh.write(f"file '{g}'\n")
            if i + 1 < len(trimmed):
                fh.write(f"file '{sil}'\n")
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    af = "loudnorm=I=-16:TP=-1.5:LRA=11"
    if a.speed and a.engine in ("chatterbox", "gemini"):
        af = f"atempo={a.speed}," + af
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-af", af, "-ar", "44100", a.out], check=True)
    if st.get("post_clean") and not a.no_clean:
        here = os.path.dirname(os.path.abspath(__file__))
        tmpc = a.out + ".clean.wav"
        subprocess.run([sys.executable, os.path.join(here, "clean_voice.py"), a.out, tmpc,
                        "--atten", str(st.get("post_clean_atten", 20))], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if a.out.lower().endswith(".wav"):
            os.replace(tmpc, a.out)
        else:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmpc, a.out], check=True); os.remove(tmpc)
    base = os.path.splitext(a.out)[0]
    if a.speed and a.engine in ("chatterbox", "gemini"):
        words = [{"w": w["w"], "s": round(w["s"] / a.speed, 3), "e": round(w["e"] / a.speed, 3)}
                 for w in words]
    json.dump(words, open(base + ".words.json", "w"), ensure_ascii=False, indent=1)
    open(base + ".srt", "w").write("\n".join(srt))
    print(f"OK -> {a.out} ({dur(a.out):.1f}s) + {base}.words.json")
    print("Per tempi parola-per-parola esatti: transcribe.py della skill reel-editor sul file finale.")


if __name__ == "__main__":
    main()
