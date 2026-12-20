# Videos

## offline/
Erklärvideo „OFFLINE – Was passiert, wenn das Internet für immer ausfällt?“ (fiktives Szenario, 7 Kapitel, 68 Abschnitte).

- **Original (Übergabe):** Hochformat 1080×1920 ohne Sprache: `film.py`, `base.py`, `icons.py`, `audio.py`, `build.sh`
  (`WORKERS=4 bash build.sh` → `OFFLINE_Szenario.mp4`), Details in `offline/HANDOFF.md`.
- **YouTube-Fassung:** Querformat 1920×1080, 30 fps, H.265 (CRF 20, slow, `hvc1`), AAC 192k, ca. 18 min,
  KI-Sprecher (ElevenLabs, Stimme „Alexander“), eigene Animation je Szene.

### Ablauf Querformat
```bash
cd offline
python3 tts.py                      # Sprechtext SPRECHTEXT.md → voice/v_NNN.mp3 + .json (Wortzeiten), nur fehlende
python3 sfx_gen.py                  # Geräusch-Bibliothek sfx/*.mp3 (ElevenLabs Sound Effects), nur fehlende
python3 quer.py info                # Zeitplan
python3 quer.py stills qst 25@c:stempeln+0.8 …   # Testbilder: Abschnitt@Sekunde oder @c:Wort+Versatz
python3 quer.py render seg.mp4 0 273.5           # Bildsegment (x264 CRF 10 als Zwischenstufe), 4 Segmente parallel
python3 qaudio.py mix.wav           # Tonspur: Stimme + Klangfläche je Kapitel + Übergänge + Ereignis-Geräusche
python3 yt.py work/yt               # SRT-Untertitel, Kapitelmarken, Beschreibung
python3 thumb.py work/yt/OFFLINE_Thumbnail.jpg
```
ElevenLabs-Schlüssel liegt als Network-Secret der Umgebung (Host api.elevenlabs.io, Header `xi-api-key`);
im Code steht nur der Platzhalter `placeholder`, der Proxy setzt den echten Wert ein.
Nur der Ton geändert? Dann nicht neu rendern, sondern die Tonspur mit `-c:v copy` neu einsetzen.

### Bausteine
- `quer.py`: Zeitachse aus Stimmlängen (LEAD + Stimme + TAIL je Abschnitt), 0,5-s-Überblendung, Kopfzeile mit
  Kapitel-Fortschritt, Textfeld links, Bühne 1100×820 rechts (Ursprung 760/185).
- **Wort-Cues:** `c('wort')` liefert den Zeitpunkt, an dem das Wort gesprochen wird (`c('wort', 1)` = 2. Vorkommen,
  `end=True` = Wortende). Damit hängen Animationen und Geräusche an der Sprache.
- `qhelp.py`: panel, chip, strike, bust, ring, waves, clock, phone_frame, house, bubble, typed, stamp_mark (Stempel
  mit Aufschlag), hbars (Balken), linechart, paper, arrow.
- Szenen je Kapitel in `k1.py` … `k7.py` (`ANIM = {abschnitt: funktion}`); Motive werden kapitelübergreifend
  importiert (factory, tower, bank, envelope, tractor, newspaper …).
- `sfxlist.py`: Ereignis-Geräusche als (Abschnitt, Stichwort, Versatz, Geräusch), Lautstärke je Geräuschart.

### Was dem Nutzer gefällt
- Sehr professioneller YouTube-Look, jede Szene mit eigener, individueller Animation statt Text-Folien.
- Klangfläche je Kapitel plus passende Geräusche zu den Bildereignissen (ElevenLabs Sound Effects) –
  aber **subtil**: Effekte und Whooshes dürfen die Stimme nie überdecken. Erste Fassung (Effekt-Spitzen etwa auf
  Sprachpegel, Whoosh-Spitzen 10 dB darüber) war deutlich zu laut, v. a. Glitch/Rauschen, Papier, Kreide.
  Jetzt: Effekt-Spitzen etwa auf Sprach-RMS, Effekt-RMS ~22 dB unter der Stimme, unter Sprache zusätzlich −60 %.
- Sprechtext auf natürliche Formulierungen prüfen (z. B. „Hamsterkäufe sind nicht nötig“ statt „kaufen Sie keine Vorräte“).
- Diagramme mit Zahlen immer als „(fiktiv)“ kennzeichnen, keine echten Marken.

### Stolpersteine
- `from icons import *` übernimmt keine Namen mit `_` → `_st` explizit importieren.
- `pop()` liefert im ersten Bild 0 → `ctx.scale(0, 0)` wirft „invalid matrix“ und bricht den Render ab;
  `qhelp.py` fängt das jetzt zentral ab.
- Testbilder kurz vor Abschnittsende landen in der Überblendung – Stichwort + ~1 s wählen.
- ElevenLabs-Zeichenzähler in `/v1/user/subscription` hinkt hinterher.

Gerenderte Videos, Audio (wav) und `work/` werden nicht committet (`.gitignore`).
