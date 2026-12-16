# ElevenLabs TTS: tts2.py out.mp3 voice_id model text_file '{"stability":..}' keyfile   (key never printed)
import sys, json, urllib.request, urllib.error
out, vid, model, tf, vs, kf = sys.argv[1:7]
K = open(kf).read().strip(); text = ' '.join(open(tf).read().split())
body = {"text": text, "model_id": model, "voice_settings": json.loads(vs)}
req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128", data=json.dumps(body).encode(), headers={"xi-api-key": K, "Content-Type": "application/json"})
try: d = urllib.request.urlopen(req, timeout=300).read(); open(out, "wb").write(d); print("ok", out, len(text), "chars")
except urllib.error.HTTPError as e: print("ERR", e.code, e.read()[:300])
