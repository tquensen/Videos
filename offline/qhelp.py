"""Zeichen-Bausteine für das Querformat (OFFLINE). Koordinaten der Szenen-Animationen: Bühne 1100×820."""
from icons import *
from icons import _st as st

STW, STH = 1100, 820


def lerp(a, b, p): return a + (b - a) * p


def fin(t, s, d=0.4): return appear(t, s, d)


def fout(t, s, d=0.4): return 1 - appear(t, s, d)


def panel(ctx, x, y, w, h, r=18, fill=PANEL, stroke=LINE, a=1.0, lw=3):
    if a <= 0: return
    rrect(ctx, x, y, w, h, r)
    setc(ctx, fill, a); ctx.fill_preserve()
    if stroke:
        setc(ctx, stroke, a); ctx.set_line_width(lw); ctx.stroke()
    else:
        ctx.new_path()


def chip(ctx, x, y, txt, col, a=1.0, size=28, fill=None, align='center', pad=22):
    """Beschriftungs-Pille; (x, y) = Mitte (align center) bzw. linke Mitte."""
    if a <= 0: return
    font(ctx, size, True)
    w = ctx.text_extents(txt)[4] + 2 * pad
    h = size * 1.6
    x0 = x - w / 2 if align == 'center' else x
    rrect(ctx, x0, y - h / 2, w, h, h / 2)
    setc(ctx, fill or col, (0.16 if fill is None else 1) * a); ctx.fill_preserve()
    setc(ctx, col, 0.9 * a); ctx.set_line_width(2.5); ctx.stroke()
    text(ctx, txt, x0 + w / 2, y + size * 0.36, size, col if fill is None else BGC, a, bold=True, align='center')
    return w


def strike(ctx, x1, y1, x2, y2, p, col=RED, a=1.0, w=7):
    if p <= 0 or a <= 0: return
    seg(ctx, x1, y1, lerp(x1, x2, p), lerp(y1, y2, p), col, a, w)


def bust(ctx, x, y, s=1.0, col=FG, a=1.0):
    """Personen-Symbol; y = untere Kante der Schultern."""
    if a <= 0: return
    circle(ctx, x, y - 36 * s, 13 * s, col, a)
    setc(ctx, col, a); ctx.new_path()
    ctx.arc(x, y, 22 * s, math.pi, 2 * math.pi); ctx.close_path(); ctx.fill()


def ring(ctx, x, y, t, col, a=1.0, r0=20, r1=120, n=3, speed=0.6, w=4):
    if a <= 0: return
    for k in range(n):
        ph = (t * speed + k / n) % 1
        setc(ctx, col, (1 - ph) * 0.8 * a); ctx.set_line_width(w)
        ctx.new_path(); ctx.arc(x, y, r0 + ph * (r1 - r0), 0, 2 * math.pi); ctx.stroke()


def waves(ctx, x, y, t, col, a=1.0, r0=20, r1=140, ang=(-0.85, -0.15), n=3, speed=0.6, w=5):
    if a <= 0: return
    for k in range(n):
        ph = (t * speed + k / n) % 1
        setc(ctx, col, (1 - ph) * 0.8 * a); ctx.set_line_width(w)
        ctx.new_path(); ctx.arc(x, y, r0 + ph * (r1 - r0), math.pi * ang[0], math.pi * ang[1]); ctx.stroke()


def spinner(ctx, x, y, r, t, col=GRAY, a=1.0, w=6):
    if a <= 0: return
    st = t * 5
    setc(ctx, col, a); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.arc(x, y, r, st, st + 4.2); ctx.stroke()


def clock(ctx, x, y, r, hours, col=FG, a=1.0, face=PANEL):
    """Analoge Uhr, hours als Kommazahl (z. B. 11.5)."""
    if a <= 0: return
    circle(ctx, x, y, r, face, a)
    setc(ctx, col, a); ctx.set_line_width(max(3, r * 0.06)); ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.stroke()
    for k in range(12):
        an = k / 12 * 2 * math.pi
        seg(ctx, x + math.sin(an) * r * 0.78, y - math.cos(an) * r * 0.78,
            x + math.sin(an) * r * 0.88, y - math.cos(an) * r * 0.88, col, a * 0.7, max(2, r * 0.04))
    ah = (hours % 12) / 12 * 2 * math.pi
    am = (hours % 1) * 2 * math.pi
    seg(ctx, x, y, x + math.sin(ah) * r * 0.5, y - math.cos(ah) * r * 0.5, col, a, r * 0.08)
    seg(ctx, x, y, x + math.sin(am) * r * 0.75, y - math.cos(am) * r * 0.75, AMBER, a, r * 0.05)
    circle(ctx, x, y, r * 0.07, col, a)


def digits(ctx, x, y, s, size, col, a=1.0, box=True):
    """Digitalanzeige mit Kasten; (x, y) = Mitte."""
    if a <= 0: return
    font(ctx, size, True)
    w = ctx.text_extents(s)[4] + size * 0.8
    if box:
        panel(ctx, x - w / 2, y - size * 0.75, w, size * 1.5, size * 0.25, '#0a0c11', LINE, a)
    glow(ctx, x, y, w * 0.6, col, 0.12 * a)
    text(ctx, s, x, y + size * 0.36, size, col, a, bold=True, align='center')


def phone_frame(ctx, x, y, w, h, a=1.0):
    """Smartphone-Rahmen; gibt Bildschirm-Rechteck zurück."""
    panel(ctx, x, y, w, h, w * 0.14, '#1b202a', '#4a5363', a, 4)
    sx, sy, sw, sh = x + w * 0.06, y + h * 0.05, w * 0.88, h * 0.9
    rrect(ctx, sx, sy, sw, sh, w * 0.09); setc(ctx, '#0b0e14', a); ctx.fill()
    return sx, sy, sw, sh


def house(ctx, x, y, w, h, col='#1b2130', roof='#232a38', a=1.0):
    """Haus mit Dach, (x, y) = linke untere Ecke."""
    setc(ctx, col, a); ctx.rectangle(x, y - h, w, h); ctx.fill()
    setc(ctx, roof, a); poly(ctx, [(x - 14, y - h), (x + w / 2, y - h - w * 0.42), (x + w + 14, y - h)]); ctx.fill()


def bubble(ctx, x, y, w, h, col, a=1.0, tail='left', fill=None):
    if a <= 0: return
    rrect(ctx, x, y, w, h, 16)
    setc(ctx, fill or PANEL, a); ctx.fill_preserve(); setc(ctx, col, a * 0.9); ctx.set_line_width(3); ctx.stroke()
    tx = x + 30 if tail == 'left' else x + w - 30
    poly(ctx, [(tx - 12, y + h - 2), (tx + 12, y + h - 2), (tx - (18 if tail == 'left' else -18), y + h + 22)])
    setc(ctx, fill or PANEL, a); ctx.fill()


def typed(txt, p):
    n = int(len(txt) * clamp(p))
    return txt[:n]


def shake(t, s, d=0.5, amp=10):
    if t < s or t > s + d: return 0.0
    k = (t - s) / d
    return math.sin(k * 40) * amp * (1 - k)
