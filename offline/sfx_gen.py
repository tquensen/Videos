"""Geräusch-Bibliothek über ElevenLabs Sound Effects erzeugen (fehlende Dateien).
Schlüssel kommt als Network-Secret über den Proxy (Header-Platzhalter)."""
import json, os, sys, time, urllib.request

LIB = {
    'stamp':     ('Single rubber stamp slammed hard onto paper on a wooden desk, one dry thud, no reverb', 0.8),
    'pop':       ('Soft clean user interface pop sound, short and bubbly, single', 0.5),
    'error':     ('Short soft digital error buzz, low two-tone, user interface denial sound', 0.6),
    'ok':        ('Soft positive user interface confirmation chime, single bright tone', 0.6),
    'glitch':    ('Digital signal dropping out, short static glitch burst then silence', 1.2),
    'phone_old': ('Old mechanical rotary telephone bell ringing twice', 2.5),
    'typewriter':('Vintage typewriter typing several keys quickly then carriage bell ding', 2.5),
    'paper':     ('Single sheet of paper sliding across a desk with a light rustle', 1.0),
    'coins':     ('A few coins dropping onto a shop counter', 1.0),
    'radio':     ('Analog radio tuning through static and crackle, short', 1.5),
    'chain':     ('Heavy metal chain snapping apart, sharp metallic break', 1.0),
    'train':     ('Old passenger train passing slowly, rhythmic wheels on rail joints', 4.0),
    'bike_bell': ('Bicycle bell ringing twice, bright', 1.0),
    'siren':     ('Distant ambulance siren passing in a city', 3.0),
    'mailbox':   ('Letter envelope dropped into a metal mailbox slot, soft clank', 1.0),
    'plug':      ('Cable plug inserted into an old telephone switchboard jack, mechanical click', 0.6),
    'crowd':     ('Small pub crowd cheering and clapping as a live band starts', 3.0),
    'ice':       ('Ice freezing and crackling, cold crystalline crackle', 1.5),
    'chalk':     ('Writing with chalk on a blackboard, a few strokes', 2.0),
    'keys':      ('Fast typing on a computer keyboard, short', 1.2),
    'cash_reg':  ('Old mechanical cash register drawer opening with a bell', 1.2),
    'tick':      ('Mechanical clock ticking, four ticks', 2.0),
    'alarm':     ('Old analog alarm clock bell ringing briefly', 1.5),
    'murmur':    ('Murmuring crowd of people in a hall, indistinct chatter', 3.0),
    'engine':    ('Old diesel tractor engine starting and idling', 3.0),
    'page':      ('Book pages flipping quickly', 1.2),
    'swoosh_dn': ('Deep descending whoosh, cinematic downward sweep', 1.2),
    'riser':     ('Short tense cinematic riser, rising tone', 1.5),
    'heartbeat': ('Two slow deep heartbeats', 1.5),
    'news':      ('Short urgent news broadcast jingle sting, three tones', 1.5),
}


def gen(name, prompt, dur):
    out = os.path.join('sfx', name + '.mp3')
    if os.path.exists(out): return
    body = json.dumps({'text': prompt, 'duration_seconds': dur, 'prompt_influence': 0.5}).encode()
    for tr in range(4):
        req = urllib.request.Request('https://api.elevenlabs.io/v1/sound-generation', body,
                                     {'xi-api-key': 'placeholder', 'Content-Type': 'application/json', 'Accept': 'audio/mpeg'})
        try:
            with urllib.request.urlopen(req, timeout=120) as r: data = r.read()
            open(out, 'wb').write(data); print('ok', name, len(data)); return
        except urllib.error.HTTPError as e:
            print('HTTP', e.code, name, e.read()[:200]); time.sleep(3 * (tr + 1))
    raise SystemExit('fehlgeschlagen: ' + name)


if __name__ == '__main__':
    names = sys.argv[1:] or list(LIB)
    for n in names: gen(n, *LIB[n])
