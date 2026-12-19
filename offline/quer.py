"""OFFLINE im Querformat (1920×1080, 30 fps) mit Sprecherstimme.

Zeitplan: Jeder Abschnitt aus film.STORY dauert so lang wie seine Sprachaufnahme (voice/v_NNN.*) plus Vor- und
Nachlauf. Animationen (k1.py, k2.py, …) bekommen ihre Lokalzeit t und ein Cue-Objekt, mit dem sie Ereignisse auf
gesprochene Wörter legen: c('rot') = Zeitpunkt, an dem das Wort „Rot“ beginnt.

    python3 quer.py info
    python3 quer.py stills stills 4@3 4@c:rot+1      # Abschnitt@Sekunde oder Abschnitt@c:wort(+versatz)
    python3 quer.py render out.mp4 START ENDE        # Zeitbereich (Sekunden, global) als Zwischen-MP4
"""
import sys, os, json, subprocess
import film
from qhelp import *
from base import W as _PW  # noqa: F401  (Hochformat-Konstanten bleiben in base)

W, H, FPS = 1920, 1080, 30
HERE = os.path.dirname(os.path.abspath(__file__))
STORY = film.STORY
XF = 0.5                      # Überblendung zwischen Abschnitten (s)
SX, SY = 760, 185             # Bühnen-Ursprung im Bild
TEXT_X = 110

LEAD = {'title': 0.8, 'chapter': 1.0, 'scene': 0.5, 'end': 0.6}
TAIL = {'title': 1.4, 'chapter': 1.3, 'scene': 0.9, 'end': 4.0}


def _norm(w): return ''.join(ch for ch in w.lower() if ch.isalnum())


VOICE = []
for i in range(len(STORY)):
    d = json.load(open(os.path.join(HERE, 'voice', f'v_{i:03d}.json')))
    VOICE.append(d['words'])
DUR, VOFF, START = [], [], []
_acc = 0.0
for i, sc in enumerate(STORY):
    k = sc['kind']
    vlen = VOICE[i][-1][2]
    START.append(_acc); VOFF.append(LEAD[k])
    DUR.append(round(LEAD[k] + vlen + TAIL[k], 3)); _acc += DUR[-1]
TOTAL = _acc
CH_SHORT = ['Tag 0', 'Woche 1', 'Monat 1', 'Monat 2–6', 'Jahr 1', 'Jahr 2–5', 'Epilog']
CH_START = [START[i] for i, sc in enumerate(STORY) if sc['kind'] == 'chapter']


class Cue:
    def __init__(self, i):
        self.i, self.off, self.dur = i, VOFF[i], DUR[i]
        self.w = [(_norm(w), s, e) for w, s, e in VOICE[i]]

    def __call__(self, key, k=0, end=False):
        key, n = _norm(key), 0
        for w, s, e in self.w:
            if w.startswith(key):
                if n == k: return self.off + (e if end else s)
                n += 1
        raise KeyError(f'Abschnitt {self.i}: Wort {key!r} Nr. {k} nicht im Sprechtext')


CUES = [Cue(i) for i in range(len(STORY))]
ANIM = {}
import k1  # noqa: E402
ANIM.update(k1.ANIM)
for _m in ('k2', 'k3', 'k4', 'k5', 'k6', 'k7'):
    if os.path.exists(os.path.join(HERE, _m + '.py')):
        ANIM.update(__import__(_m).ANIM)

# ---------------------------------------------------------------- Rahmen

_BG = None


def bg():
    global _BG
    if _BG is None:
        _BG = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        c = cairo.Context(_BG)
        g = cairo.LinearGradient(0, 0, 0, H)
        g.add_color_stop_rgb(0, *hx('#10131a')[:3]); g.add_color_stop_rgb(1, *hx('#07080c')[:3])
        c.set_source(g); c.paint()
        v = cairo.RadialGradient(SX + STW / 2, SY + STH / 2, 150, SX + STW / 2, SY + STH / 2, 1100)
        v.add_color_stop_rgba(0, *hx('#1b2130', 0.85)); v.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.set_source(v); c.paint()
    return _BG


def chapter_of(i):
    ch, title = 0, ''
    for sc in STORY[:i + 1]:
        if sc['kind'] == 'chapter': ch, title = sc['num'], sc['title']
    return ch, title


def header(ctx, i, T):
    ch, title = chapter_of(i)
    lab = 'OFFLINE · EIN SZENARIO' if ch == 0 else f'OFFLINE · KAPITEL {ch} · {title.upper()}'
    text(ctx, lab, TEXT_X, 74, 22, DIM, 1, bold=True, spacing=4)
    g = T / TOTAL
    x0, x1, y = TEXT_X, W - TEXT_X, 104
    seg(ctx, x0, y, x1, y, '#262d3a', 1, 5)
    seg(ctx, x0, y, x0 + (x1 - x0) * g, y, AMBER, 1, 5)
    for cs in CH_START:
        x = x0 + (x1 - x0) * cs / TOTAL
        circle(ctx, x, y, 6, AMBER if cs <= T else '#3a4352')
    text(ctx, 'Fiktives Szenario · keine Prognose', W - TEXT_X, H - 40, 20, DIM, 0.8, align='right')


def text_panel(ctx, i, t):
    sc = STORY[i]
    a = appear(t, 0.1, 0.5)
    seg(ctx, TEXT_X, 300, TEXT_X + 70 * a, 300, sc['acc'], a, 6)
    text(ctx, sc['stamp'], TEXT_X - (1 - a) * 30, 370, 52, sc['acc'], a, bold=True, spacing=2)
    a = appear(t, 0.35, 0.6)
    hl = wrap(ctx, sc['h'], 66, True, 590)
    for k, ln in enumerate(hl):
        text(ctx, ln, TEXT_X, 470 + k * 78 + (1 - a) * 20, 66, '#f2f5f8', a, bold=True)


def chapter_card(ctx, i, t):
    sc = STORY[i]
    cx = W / 2
    text(ctx, str(sc['num']), cx, 690, 520, '#161b26', appear(t, 0.0, 1.0), bold=True, align='center')
    a = appear(t, 0.3, 0.6)
    text(ctx, f'KAPITEL {sc["num"]}', cx, 380, 40, AMBER, a, bold=True, align='center', spacing=10)
    seg(ctx, cx - 130 * a, 415, cx + 130 * a, 415, AMBER, a, 4)
    a2 = appear(t, 0.7, 0.7)
    text(ctx, sc['title'], cx, 560 + (1 - a2) * 30, 120, '#f2f5f8', a2, bold=True, align='center')
    text(ctx, sc['sub'], cx, 650, 46, GRAY, appear(t, 1.2, 0.6), align='center')
    # Kapitel-Zeitleiste
    chs = [s for s in STORY if s['kind'] == 'chapter']
    x0, x1, y = 360, W - 360, 860
    a3 = appear(t, 1.0, 0.6)
    seg(ctx, x0, y, x1, y, '#262d3a', a3, 4)
    for k, c in enumerate(chs):
        x = lerp(x0, x1, k / (len(chs) - 1))
        cur = c['num'] == sc['num']
        done = c['num'] < sc['num']
        col = AMBER if cur else (GRAY if done else '#3a4352')
        if cur: glow(ctx, x, y, 50, AMBER, 0.5 * a3)
        circle(ctx, x, y, 14 if cur else 9, col, a3)
        text(ctx, CH_SHORT[k], x, y + 52, 26, col, a3 * (1 if cur else 0.8), bold=cur, align='center')


def draw_section(ctx, i, t):
    k = STORY[i]['kind']
    c = CUES[i]
    if k == 'chapter':
        chapter_card(ctx, i, t)
    elif k in ('title', 'end'):
        ANIM[i](ctx, t, c)
    else:
        text_panel(ctx, i, t)
        ctx.save(); ctx.translate(SX, SY)
        if i in ANIM:
            ANIM[i](ctx, t, c)
        else:
            text(ctx, f'[Animation {i} folgt]', STW / 2, STH / 2, 40, DIM, 1, align='center')
        ctx.restore()


def section_at(T):
    i = 0
    while i + 1 < len(STORY) and START[i + 1] <= T: i += 1
    return i


def draw(ctx, T):
    ctx.set_source_surface(bg()); ctx.paint()
    ctx.set_antialias(cairo.ANTIALIAS_BEST)
    i = section_at(T)
    t = T - START[i]
    # Überblendung zur Nachbar-Szene
    pair = None
    if i + 1 < len(STORY) and START[i + 1] - T < XF / 2:
        pair = (i, i + 1)
    elif i > 0 and T - START[i] < XF / 2:
        pair = (i - 1, i)
    hi = i
    if pair is None:
        draw_section(ctx, i, t)
    else:
        a, b = pair
        p = ease((T - (START[b] - XF / 2)) / XF)       # Deckkraft des späteren Abschnitts
        for j, al in ((a, 1 - p), (b, p)):
            if al <= 0.001: continue
            ctx.push_group(); draw_section(ctx, j, max(0.0, T - START[j])); ctx.pop_group_to_source()
            ctx.paint_with_alpha(al)
        hi = b if p >= 0.5 else a
    if STORY[hi]['kind'] not in ('title', 'end'):
        header(ctx, hi, T)
    else:
        text(ctx, 'Fiktives Szenario · keine Prognose', W - TEXT_X, H - 40, 20, DIM, 0.8, align='right')
    # Anfang/Ende aus Schwarz
    f = min(clamp(T / 0.8), clamp((TOTAL - T) / 1.5))
    if f < 1:
        ctx.set_source_rgba(0, 0, 0, 1 - ease(f)); ctx.paint()


def parse_time(spec):
    i, ts = spec.split('@')
    i = int(i)
    if ts.startswith('c:'):
        w, _, off = ts[2:].partition('+')
        t = CUES[i](w) + (float(off) if off else 0.0)
    else:
        t = float(ts)
    return i, t


def still(i, t, path):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    draw(cairo.Context(s), START[i] + t); s.write_to_png(path)


def render(out, t0, t1):
    f0, f1 = int(round(t0 * FPS)), int(round(t1 * FPS))
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra',
                          '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '10',
                          '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), out + '.tmp.mp4'],
                         stdin=subprocess.PIPE)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(s)
    for f in range(f0, f1):
        draw(ctx, f / FPS); s.flush()
        p.stdin.write(bytes(s.get_data()))
    p.stdin.close()
    if p.wait() != 0: raise SystemExit('ffmpeg-Fehler')
    os.replace(out + '.tmp.mp4', out)


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'info':
        print(len(STORY), 'Abschnitte, gesamt', round(TOTAL, 1), 's =', round(TOTAL / 60, 2), 'min')
        for i, sc in enumerate(STORY):
            print(f'{i:3d} {START[i]:7.1f} {DUR[i]:6.1f}  {sc.get("stamp", sc["kind"])}  {sc.get("h", sc.get("title", ""))}'
                  f'{"" if i in ANIM or sc["kind"] == "chapter" else "   (ohne Animation)"}')
    elif mode == 'stills':
        out = sys.argv[2]; os.makedirs(out, exist_ok=True)
        for spec in sys.argv[3:]:
            i, t = parse_time(spec)
            still(i, t, os.path.join(out, f'q{i:03d}_{t:05.1f}.png'))
    elif mode == 'render':
        render(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
