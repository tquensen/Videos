# Übergabe: Video „OFFLINE – Was passiert, wenn das Internet für immer ausfällt?“

## Auftrag an Claude Code
1. Abhängigkeiten prüfen bzw. installieren (siehe „Voraussetzungen“).
2. Zum Test ein paar Standbilder rendern und ansehen: `python3 film.py stills stills 0@3 8@7 40@7 67@4`.
   Prüfen, ob die Schrift Inter genutzt wird und kein Text über den Rand läuft.
3. `bash build.sh` ausführen. Ergebnis: `OFFLINE_Szenario.mp4` (ca. 16 min, erwartet ca. 40–50 MB).
4. Stichprobe im fertigen Video: `ffmpeg -ss 300 -i OFFLINE_Szenario.mp4 -frames:v 1 check.png`
5. Zusätzlich eine kleinere Version für Messenger erzeugen (Befehl unter „Mögliche nächste Schritte“, Punkt 3).

## Ziel
Ein animiertes Erklärvideo im Hochformat (1080×1920, 30 fps), mindestens 15 Minuten lang, auf Deutsch.
Es erzählt ein **fiktives Szenario**: Das Internet fällt weltweit und endgültig aus, Strom und Geräte funktionieren weiter.
Das Video begleitet die Gesellschaft von der ersten Nacht bis fünf Jahre danach.

Aktueller Stand: **68 Abschnitte, ca. 16 Minuten**, 7 Kapitel. Drehbuch, Grafiken und Skripte sind fertig,
Standbilder aller Szenen wurden geprüft. **Das Video selbst ist noch nicht gerendert**: Das erledigt `build.sh`.

## Dateien
| Datei | Inhalt |
|---|---|
| `film.py` | **Drehbuch** (`STORY`-Liste) + Layout, Kapitelkarten, Header mit Fortschrittsbalken, Render-Logik |
| `icons.py` | ca. 35 Vektor-Icons (`icon()`), Status-Badges (`badge()`) und wiederverwendbare Animations-Motive (`m_icon`, `m_row`, `m_pair`, `m_bars`, `m_line`, `m_spokes`, `m_queue`, `m_rumors`, `m_calendar`, `m_generations`, `m_distance`, `m_gather`, `m_globe_routes`, `m_relay`, `m_apps`) |
| `base.py` | Grundfunktionen (Farben, Text, Umbruch, Easing, Hintergrund) und Einzel-Illustrationen (`ill_router`, `ill_payment`, `ill_radio`, `ill_shelves`, `ill_ration`, `ill_chart`, `ill_local`, `ill_broadcast`, `ill_newnet`, `ill_title`) |
| `audio.py` | Erzeugt `loop.wav`, einen 60-Sekunden-Ambient-Loop (wird unter das ganze Video gelegt) |
| `build.sh` | Baut alles: Audio, Szenen (parallel), Zusammenfügen, Ton drunter → `OFFLINE_Szenario.mp4` |

## Voraussetzungen
- Python 3 mit `cairocffi`, `numpy` (und `Pillow` nur für Kontaktbögen)
- `ffmpeg` / `ffprobe`
- Schrift **Inter** (Google Fonts). Fehlt sie, nimmt Cairo eine Ersatzschrift; dann Zeilenumbrüche prüfen.
  - macOS: `brew install cairo` ist nötig, damit `cairocffi` läuft.

## Bauen
```bash
bash build.sh            # ca. 3–6 Minuten auf 2 Kernen
WORKERS=4 bash build.sh  # schneller auf mehr Kernen
```
Einzelne Szene neu rendern: `rm scenes/scene_017.mp4 && bash build.sh` (nur fehlende Szenen werden gerendert).

## Nützliche Befehle
```bash
python3 film.py info x                       # Liste aller Szenen mit Dauer + Gesamtlänge
python3 film.py stills stills 17@7 30@3.5    # Standbilder (Szene@Sekunde) als PNG nach stills/
```

## Inhalt ändern
- Texte und Reihenfolge stehen in `STORY` in `film.py`.
  - `S(stamp, farbe, überschrift, text, motiv)` = eine Szene; `C(nr, titel, untertitel)` = Kapitelkarte.
  - Motive werden mit `L(m_xxx, parameter…)` eingesetzt, z. B. `L(m_row, [('train','x','Bahn'), ('plane','x','Flug')])`.
  - Badges: `'x'` (rot), `'!'` / `'?'` (gelb), `'ok'` / `'up'` (türkis), `'down'` (rot).
- Die Dauer pro Szene berechnet sich aus der Wortzahl (`duration()` in `film.py`, mindestens 11 s).
- Text-Layout: Überschrift ab y=1265, Fließtext darunter. Mehr als ca. 45 Wörter pro Szene stoßen an die Fußzeile.

## Wichtige Leitplanken
- Alles ist als **fiktiv** gekennzeichnet (Fußzeile „Fiktives Szenario, keine Prognose“, Diagramme mit „(fiktiv)“). So beibehalten.
- Keine echten Personen, Marken oder Logos zeigen.

## Mögliche nächste Schritte
1. **Sprecherstimme**: Für jede Szene das Feld `b` als Sprechertext nehmen, per TTS vertonen und die Szenendauer an die Audiolänge koppeln.
2. **Querformat-Version** (1920×1080): Layout in `film.py`/`draw()` anpassen; Illustrationen sitzen im Bereich x 80–1000, y 520–1130.
3. **Kleinere Datei** für Messenger: `ffmpeg -i OFFLINE_Szenario.mp4 -vf scale=720:-2 -c:v libx264 -crf 26 -preset veryfast -c:a aac -b:a 96k OFFLINE_klein.mp4`
4. Musik/Soundeffekte pro Kapitel statt durchgehendem Drone-Loop.
