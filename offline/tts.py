"""Sprecherstimme per ElevenLabs: liest SPRECHTEXT.md, erzeugt voice/v_NNN.mp3 + voice/v_NNN.json (Wortzeiten).

Der API-Schlüssel liegt als Network Secret (Header xi-api-key, Host api.elevenlabs.io) in der Cloud-Umgebung;
der Proxy setzt ihn ein, im Code steht nur ein Platzhalter. Vorhandene Dateien werden übersprungen
(jede Vertonung kostet Zeichen-Guthaben). Neu erzeugen: Datei in voice/ löschen.

    python3 tts.py            # alle fehlenden Abschnitte
    python3 tts.py 4 5        # nur diese Abschnitte (falls fehlend)
"""
import base64, json, os, re, sys, time, urllib.request, urllib.error

VOICE_ID = 'kkJxCnlRCckmfFvzDW5Q'        # „Alexander – Deep TV Narrator“ (Voice Library)
MODEL = 'eleven_multilingual_v2'
SETTINGS = {'stability': 0.5, 'similarity_boost': 0.75, 'style': 0.0, 'use_speaker_boost': True}
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'voice')


def load_script():
    txt = open(os.path.join(HERE, 'SPRECHTEXT.md'), encoding='utf-8').read()
    parts = re.split(r'^## \[(\d+)\][^\n]*\n', txt, flags=re.M)
    return {int(parts[k]): ' '.join(parts[k + 1].split()) for k in range(1, len(parts), 2)}


def words_from_alignment(al):
    """Zeichen-Zeiten -> Liste (wort, start, ende)."""
    words, cur, s, e = [], '', None, None
    for ch, a, b in zip(al['characters'], al['character_start_times_seconds'], al['character_end_times_seconds']):
        if ch.isspace():
            if cur: words.append((cur, s, e)); cur = ''
            continue
        if not cur: s = a
        cur += ch; e = b
    if cur: words.append((cur, s, e))
    return words


def synth(i, script):
    keys = sorted(script)
    k = keys.index(i)
    body = {'text': script[i], 'model_id': MODEL, 'language_code': 'de', 'voice_settings': SETTINGS,
            'previous_text': script[keys[k - 1]] if k > 0 else None,
            'next_text': script[keys[k + 1]] if k + 1 < len(keys) else None}
    req = urllib.request.Request(
        f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}/with-timestamps?output_format=mp3_44100_128',
        data=json.dumps(body).encode(), headers={'xi-api-key': 'placeholder', 'Content-Type': 'application/json'})
    for attempt in range(4):
        try:
            d = json.loads(urllib.request.urlopen(req, timeout=180).read())
            break
        except urllib.error.HTTPError as e:
            msg = e.read()[:300]
            if e.code in (429, 500, 502, 503) and attempt < 3:
                time.sleep(5 * (attempt + 1)); continue
            raise SystemExit(f'Abschnitt {i}: HTTP {e.code} {msg}')
    open(os.path.join(OUT, f'v_{i:03d}.mp3'), 'wb').write(base64.b64decode(d['audio_base64']))
    json.dump({'text': script[i], 'words': words_from_alignment(d['alignment'])}, open(os.path.join(OUT, f'v_{i:03d}.json'), 'w'),
              ensure_ascii=False)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    script = load_script()
    todo = [int(a) for a in sys.argv[1:]] or sorted(script)
    for i in todo:
        if os.path.exists(os.path.join(OUT, f'v_{i:03d}.mp3')): continue
        synth(i, script); print('ok', i, flush=True)
