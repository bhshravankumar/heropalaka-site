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
MADE = os.path.join(HERE, "voice", "made.json")      # key → the text each file was made from, so a changed way of saying it is made again
OUT = os.path.join(HERE, "assets", "voice")
API = os.environ.get("HP_TTS_API", "https://texttospeech.googleapis.com/v1/text:synthesize")
VOICES = ["Leda", "Aoede", "Kore"]
SHORT = 2400      # bytes: a file smaller than this (about a quarter second) came back silent – Google's voices say nothing for some lone letters      # one young, friendly woman's voice for Sravani in every language; the next one if a language lacks it


def key(lang, text):
    return hashlib.sha1(("%s|%s" % (lang, text)).encode("utf-8")).hexdigest()[:12]


def ask(lang, text, voice, rate=True, speed=0.9):
    body = {"input": {"text": text}, "voice": dict({"languageCode": lang}, **({"name": "%s-Chirp3-HD-%s" % (lang, voice)} if voice else {})), "audioConfig": {"audioEncoding": "MP3", "sampleRateHertz": 24000}}
    if rate:
        body["audioConfig"]["speakingRate"] = speed
    req = urllib.request.Request(API + "?key=" + os.environ["GOOGLE_TTS_API_KEY"], data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return base64.b64decode(json.load(r)["audioContent"])


def make(lang, text, voice_for, speed=0.9):
    tries = [v for v in VOICES if v == voice_for.get(lang)] or VOICES
    last = None
    for v in tries:
        for rate in (True, False):
            for attempt in range(4):
                try:
                    audio = ask(lang, text, v, rate, speed)
                    voice_for[lang] = v
                    return audio
                except urllib.error.HTTPError as e:
                    msg = e.read().decode("utf-8", "replace")[:1500]
                    last = "%s %s" % (e.code, msg)
                    if e.code in (429, 500, 503):
                        time.sleep(2 ** attempt * 2)
                        continue
                    break      # 400/403: try without the speaking rate, then the next voice
    raise RuntimeError(last)


def trim(path):
    """cut the quiet start, so she answers at once (needs ffmpeg; without it the file stays as it is)"""
    tmp = path + ".t.mp3"
    try:
        import subprocess
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-af", "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03", "-b:a", "32k", tmp], check=True, timeout=30)
        if os.path.getsize(tmp) >= SHORT:
            os.replace(tmp, path)
    except Exception:      # noqa: BLE001
        pass
    if os.path.exists(tmp):
        os.remove(tmp)


def main():
    if not os.environ.get("GOOGLE_TTS_API_KEY"):
        sys.exit("GOOGLE_TTS_API_KEY is not set")
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    with open(os.path.join(HERE, "voice", "list.json"), encoding="utf-8") as fh:
        items = [(x[0], x[1], x[2] if len(x) > 2 else x[1]) for x in json.load(fh)]      # language, key text, the text as it is said ("Wow!" keeps its "!")
    try:
        with open(MADE, encoding="utf-8") as fh:
            made_as = json.load(fh)
    except (OSError, ValueError):
        made_as = {}
    def stale(l, t, said):
        f = os.path.join(OUT, key(l, t) + ".mp3")
        return not os.path.exists(f) or os.path.getsize(f) < SHORT or made_as.get(key(l, t), t) != said
    todo = [x for x in items if stale(*x)]
    os.makedirs(OUT, exist_ok=True)
    print("to make: %d (doing at most %d)" % (len(todo), limit))
    try:      # first a quick check, so a wrong setting shows one clear message instead of thousands
        ask("en-IN", "Hello", VOICES[0])
    except urllib.error.HTTPError as e:
        print("Google said no to the first test:", e.code, e.read().decode("utf-8", "replace")[:3000])
        try:
            ask("en-IN", "Hello", None)
            print("…but a plain voice works, so only the Chirp 3 HD voices are refused")
        except urllib.error.HTTPError as e2:
            print("a plain voice is refused too:", e2.code, e2.read().decode("utf-8", "replace")[:600])
        sys.exit(1)
    voice_for, made, failed, chars = {}, 0, {}, 0
    for lang, text, said in todo[:limit]:
        lively = said != text      # Sravani's own words: said with their "!", a little quicker
        if failed.get(lang, 0) >= 5:      # this language does not work with these voices: skip the rest of it, the phone's voice stays
            continue
        try:
            audio = make(lang, said, voice_for, 1.0 if lively else 0.9)
            for say in (text + ".", "“%s”" % text, text + " " + text + "."):      # a lone letter: the same letter, said a little differently
                if len(audio) >= SHORT:
                    break
                audio = make(lang, say, voice_for)
            if len(audio) < SHORT:      # still silent: better no file (the phone's voice says it) than a silent one
                p = os.path.join(OUT, key(lang, text) + ".mp3")
                if os.path.exists(p):
                    os.remove(p)
                print("… %s %r: still silent, left to the phone's voice" % (lang, text))
                continue
        except Exception as e:      # noqa: BLE001
            failed[lang] = failed.get(lang, 0) + 1
            print("✗ %s %r: %s" % (lang, text, e))
            continue
        out = os.path.join(OUT, key(lang, text) + ".mp3")
        with open(out, "wb") as fh:
            fh.write(audio)
        trim(out)
        made_as[key(lang, text)] = said
        made += 1
        chars += len(text)
        time.sleep(0.05)
    with open(MADE, "w", encoding="utf-8") as fh:
        json.dump(made_as, fh, ensure_ascii=False, sort_keys=True, indent=0)
    print("made %d files (%d characters); voices: %s; failed: %s" % (made, chars, voice_for, failed))
    if failed and not made:
        sys.exit(1)


if __name__ == "__main__":
    main()
