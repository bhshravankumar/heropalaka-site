"""tts.py – our own voice for the site (owner, 22 Dec 2026). Reads voice/list.json (written by build.py), asks Google Text-to-Speech once for every
sentence that has no sound file yet, and keeps it as assets/voice/<key>.mp3 (key = the first 12 hex of sha1("lang|text"), the same as site.js).
Run by .github/workflows/voice.yml with the secret GOOGLE_TTS_API_KEY; the key never goes into the site. Children's phones only fetch our files.

    GOOGLE_TTS_API_KEY=... python3 tts.py [max]
"""
import base64
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "voice")
API = os.environ.get("HP_TTS_API", "https://texttospeech.googleapis.com/v1/text:synthesize")
VOICES = ["Leda", "Aoede", "Kore"]      # one young, friendly woman's voice for Sravani in every language; the next one if a language lacks it


def key(lang, text):
    return hashlib.sha1(("%s|%s" % (lang, text)).encode("utf-8")).hexdigest()[:12]


def ask(lang, text, voice, rate=True):
    body = {"input": {"text": text}, "voice": {"languageCode": lang, "name": "%s-Chirp3-HD-%s" % (lang, voice)}, "audioConfig": {"audioEncoding": "MP3", "sampleRateHertz": 24000}}
    if rate:
        body["audioConfig"]["speakingRate"] = 0.9
    req = urllib.request.Request(API + "?key=" + os.environ["GOOGLE_TTS_API_KEY"], data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return base64.b64decode(json.load(r)["audioContent"])


def make(lang, text, voice_for):
    tries = [v for v in VOICES if v == voice_for.get(lang)] or VOICES
    last = None
    for v in tries:
        for rate in (True, False):
            for attempt in range(4):
                try:
                    audio = ask(lang, text, v, rate)
                    voice_for[lang] = v
                    return audio
                except urllib.error.HTTPError as e:
                    msg = e.read().decode("utf-8", "replace")[:300]
                    last = "%s %s" % (e.code, msg)
                    if e.code in (429, 500, 503):
                        time.sleep(2 ** attempt * 2)
                        continue
                    break      # 400/403: try without the speaking rate, then the next voice
    raise RuntimeError(last)


def main():
    if not os.environ.get("GOOGLE_TTS_API_KEY"):
        sys.exit("GOOGLE_TTS_API_KEY is not set")
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    with open(os.path.join(HERE, "voice", "list.json"), encoding="utf-8") as fh:
        todo = [(l, t) for l, t in json.load(fh) if not os.path.exists(os.path.join(OUT, key(l, t) + ".mp3"))]
    os.makedirs(OUT, exist_ok=True)
    print("to make: %d (doing at most %d)" % (len(todo), limit))
    voice_for, made, failed, chars = {}, 0, {}, 0
    for lang, text in todo[:limit]:
        if failed.get(lang, 0) >= 5:      # this language does not work with these voices: skip the rest of it, the phone's voice stays
            continue
        try:
            audio = make(lang, text, voice_for)
        except Exception as e:      # noqa: BLE001
            failed[lang] = failed.get(lang, 0) + 1
            print("✗ %s %r: %s" % (lang, text, e))
            continue
        with open(os.path.join(OUT, key(lang, text) + ".mp3"), "wb") as fh:
            fh.write(audio)
        made += 1
        chars += len(text)
        time.sleep(0.05)
    print("made %d files (%d characters); voices: %s; failed: %s" % (made, chars, voice_for, failed))
    if failed and not made:
        sys.exit(1)


if __name__ == "__main__":
    main()
