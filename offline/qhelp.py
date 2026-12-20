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


def stamp_mark(ctx, x, y, txt, t, ts, col=RED, rot=-0.18, size=46, sub=None):
    """Stempel, der bei ts aufschlägt."""
    if t < ts: return
    s = 1.8 - 0.8 * ease((t - ts) / 0.22)
    a = 0.9 * ease((t - ts) / 0.15)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    font(ctx, size, True); w = ctx.text_extents(txt)[4] + 60
    h = size * (2.2 if sub else 1.6)
    rrect(ctx, -w / 2, -h / 2, w, h, 14); setc(ctx, col, a); ctx.set_line_width(8); ctx.stroke()
    text(ctx, txt, 0, size * 0.36 - (size * 0.3 if sub else 0), size, col, a, bold=True, align='center')
    if sub: text(ctx, sub, 0, size * 0.85, size * 0.5, col, a, bold=True, align='center', spacing=3)
    ctx.restore()


def hbars(ctx, x, y, items, times, t, col, title=None, lab_w=330, bar_w=520, step=92, a=1.0):
    """Waagrechte Balken (Werte in %, negativ = Rückgang). times: Startzeit je Balken."""
    if title: text(ctx, title, x, y - 30, 28, GRAY, a * appear(t, times[0] - 0.4, 0.4))
    for k, ((lab, v), tk) in enumerate(zip(items, times)):
        yy = y + k * step
        aa = appear(t, tk - 0.2, 0.3) * a
        if aa <= 0: continue
        text(ctx, lab, x, yy + 34, 32, '#e8edf3', aa, bold=True)
        p = ease((t - tk) / 0.9)
        w = bar_w * abs(v) / 100 * p
        cc = col(v) if callable(col) else col
        rrect(ctx, x + lab_w, yy + 8, max(w, 2), 36, 9); setc(ctx, cc, 0.9 * aa); ctx.fill()
        if p > 0.05:
            sg = '+' if v > 0 else '−'
            text(ctx, f'{sg}{abs(v) * p:.0f} %', x + lab_w + w + 16, yy + 38, 30, cc, aa, bold=True)


def linechart(ctx, x0, y0, x1, y1, data, prog, col, title=None, l0='', l1='', ymax=None, a=1.0, mark=None):
    """Liniendiagramm; prog 0..1 = wie weit gezeichnet."""
    if a <= 0: return
    ymax = ymax or max(data) * 1.15
    if title: text(ctx, title, x0, y0 - 30, 28, GRAY, a)
    for k in range(1, 5):
        yy = y1 - (y1 - y0) * k / 4.4
        seg(ctx, x0, yy, x1, yy, '#262d3a', a, 2, cairo.LINE_CAP_BUTT)
    seg(ctx, x0, y1, x1, y1, LINE, a, 3, cairo.LINE_CAP_BUTT)
    text(ctx, l0, x0, y1 + 44, 26, GRAY, a)
    text(ctx, l1, x1, y1 + 44, 26, GRAY, a * clamp(prog * 3 - 2), align='right')
    px = lambda i: x0 + (x1 - x0) * i / (len(data) - 1)
    py = lambda v: y1 - (y1 - y0) * v / ymax
    if mark is not None:
        ctx.set_dash([10, 8]); seg(ctx, px(mark), y0, px(mark), y1, AMBER, 0.7 * a, 3, cairo.LINE_CAP_BUTT); ctx.set_dash([])
    pr = clamp(prog) * (len(data) - 1)
    n = int(pr); fr = pr - n
    pts = [(px(i), py(data[i])) for i in range(n + 1)]
    if n < len(data) - 1:
        pts.append((px(n + fr), py(data[n] + (data[n + 1] - data[n]) * fr)))
    ctx.new_path(); ctx.move_to(pts[0][0], y1)
    for p_ in pts: ctx.line_to(*p_)
    ctx.line_to(pts[-1][0], y1); ctx.close_path(); setc(ctx, col, 0.12 * a); ctx.fill()
    for i in range(len(pts) - 1):
        seg(ctx, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], col, a, 7)
    glow(ctx, pts[-1][0], pts[-1][1], 46, col, 0.5 * a); circle(ctx, pts[-1][0], pts[-1][1], 11, col, a)
    return pts[-1]


def paper(ctx, x, y, w, h, a=1.0, rot=0.0, col='#f2f0ea'):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rrect(ctx, -w / 2, -h / 2, w, h, 4); setc(ctx, col, a); ctx.fill()
    ctx.restore()


def arrow(ctx, x1, y1, x2, y2, col, a=1.0, w=6, p=1.0, head=18):
    if a <= 0 or p <= 0: return
    x2, y2 = lerp(x1, x2, p), lerp(y1, y2, p)
    seg(ctx, x1, y1, x2, y2, col, a, w)
    an = math.atan2(y2 - y1, x2 - x1)
    for s_ in (-1, 1):
        seg(ctx, x2, y2, x2 - math.cos(an + s_ * 0.5) * head, y2 - math.sin(an + s_ * 0.5) * head, col, a, w)


# Schutz: Skalierung 0 (z. B. pop() im ersten Bild) macht die Cairo-Matrix ungültig
_cairo_scale = cairo.Context.scale
cairo.Context.scale = lambda self, sx, sy=None: _cairo_scale(self, sx if abs(sx) > 1e-4 else 1e-4,
                                                            (sx if sy is None else sy) if abs(sx if sy is None else sy) > 1e-4 else 1e-4)
