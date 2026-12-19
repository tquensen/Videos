import math, random, sys, os, subprocess
import cairocffi as cairo

W, H, FPS = 1080, 1920, 30
FONT = "Inter"

def hx(h, a=1.0):
    h = h.lstrip('#')
    return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)

RED, AMBER, TEAL = '#ff5252', '#ffb020', '#2ec4b6'
GRAY, DIM, LINE = '#b8c0cc', '#6b7585', '#3a4352'
PANEL = '#1e2430'

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x):
    x = clamp(x); return x * x * (3 - 2 * x)
def appear(t, s, d=0.6): return ease((t - s) / d)
def back(x):
    x = clamp(x); c = 1.7
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

def setc(ctx, h, a=1.0):
    r, g, b, aa = hx(h, a); ctx.set_source_rgba(r, g, b, aa)

def font(ctx, size, bold=False):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)

def text(ctx, s, x, y, size, col, a=1.0, bold=False, align='left', spacing=0):
    if a <= 0: return
    font(ctx, size, bold)
    if spacing:
        widths = [ctx.text_extents(ch)[4] + spacing for ch in s]
        tot = sum(widths) - spacing
        if align == 'center': x -= tot / 2
        elif align == 'right': x -= tot
        setc(ctx, col, a)
        for ch, w in zip(s, widths):
            ctx.move_to(x, y); ctx.show_text(ch); x += w
        ctx.new_path()
        return
    adv = ctx.text_extents(s)[4]
    if align == 'center': x -= adv / 2
    elif align == 'right': x -= adv
    setc(ctx, col, a); ctx.move_to(x, y); ctx.show_text(s); ctx.new_path()

def wrap(ctx, s, size, bold, maxw):
    font(ctx, size, bold)
    lines, cur = [], ''
    for w in s.split():
        test = (cur + ' ' + w).strip()
        if ctx.text_extents(test)[4] > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = test
    if cur: lines.append(cur)
    return lines

def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()

def circle(ctx, x, y, r, col, a=1.0):
    ctx.new_path(); setc(ctx, col, a); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.fill()

def seg(ctx, x1, y1, x2, y2, col, a, w, cap=cairo.LINE_CAP_ROUND):
    setc(ctx, col, a); ctx.set_line_width(w); ctx.set_line_cap(cap)
    ctx.move_to(x1, y1); ctx.line_to(x2, y2); ctx.stroke()

def glow(ctx, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *hx(col, a)); g.add_color_stop_rgba(1, *hx(col, 0))
    ctx.new_path(); ctx.set_source(g); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.fill()

# ---------------- illustrations ----------------

def ill_title(ctx, t):
    cx, cy = 540, 900
    rnd = random.Random(int(t * 30))
    if t < 1.6:
        a = 0.35 + 0.65 * (1 if rnd.random() > 0.25 else 0.2) if t > 0.4 else appear(t, 0, 0.4)
    else:
        a = 1 - 0.7 * appear(t, 1.6, 0.6)
    col = '#e8edf3'
    setc(ctx, col, a); ctx.set_line_width(34); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for r in (90, 170, 250):
        ctx.arc(cx, cy, r, -3 * math.pi / 4, -math.pi / 4); ctx.stroke()
    circle(ctx, cx, cy, 26, col, a)
    p = appear(t, 1.7, 0.5)
    if p > 0:
        x1, y1, x2, y2 = cx - 260, cy - 300, cx + 260, cy + 60
        glow(ctx, cx, cy - 120, 380, RED, 0.18 * p)
        seg(ctx, x1, y1, x1 + (x2 - x1) * p, y1 + (y2 - y1) * p, '#0b0d12', 1, 70)
        seg(ctx, x1, y1, x1 + (x2 - x1) * p, y1 + (y2 - y1) * p, RED, 1, 38)

def ill_router(ctx, t):
    cx, cy = 540, 820
    seg(ctx, cx - 200, cy - 80, cx - 250, cy - 250, LINE, 1, 16)
    seg(ctx, cx + 200, cy - 80, cx + 250, cy - 250, LINE, 1, 16)
    rrect(ctx, cx - 300, cy - 80, 600, 160, 34); setc(ctx, PANEL); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    failed = 0
    for i in range(5):
        x = cx - 160 + i * 80
        ft = 1.0 + 0.35 * i
        if t < ft:
            on = math.sin(t * 19 + i * 2.3) > -0.2
            a = 1.0 if on else 0.25
            glow(ctx, x, cy, 42, '#3ddc84', 0.35 * a)
            circle(ctx, x, cy, 16, '#3ddc84', a)
        else:
            failed += 1
            a = 0.75 + 0.25 * math.sin(t * 3 + i)
            glow(ctx, x, cy, 46, RED, 0.45 * a)
            circle(ctx, x, cy, 16, RED, a)
    if t < 3.0:
        dots = '.' * (int(t * 3) % 4)
        text(ctx, 'Verbindung wird gesucht' + dots, cx - 230, cy + 170, 36, DIM, appear(t, 0.3, 0.4))
    else:
        text(ctx, 'Keine Verbindung', cx, cy + 170, 40, RED, appear(t, 3.0, 0.3), bold=True, align='center')

def ill_payment(ctx, t):
    x, y = 250, 600
    rrect(ctx, x, y, 260, 470, 30); setc(ctx, PANEL); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    rrect(ctx, x + 22, y + 26, 216, 140, 14); setc(ctx, '#0e1218'); ctx.fill()
    if t < 1.8:
        text(ctx, 'VERBINDE', x + 130, y + 105, 30, GRAY, 1, align='center', bold=True)
        n = int(t * 4) % 4
        for k in range(3):
            circle(ctx, x + 105 + k * 25, y + 135, 6, GRAY, 1 if k < n else 0.2)
    else:
        blink = 1 if int((t - 1.8) * 2.5) % 2 == 0 or t > 3.2 else 0.35
        text(ctx, 'ABGELEHNT', x + 130, y + 112, 33, RED, blink, align='center', bold=True)
    for r in range(4):
        for c in range(3):
            rrect(ctx, x + 38 + c * 66, y + 200 + r * 62, 52, 44, 10)
            setc(ctx, '#2c3442'); ctx.fill()
    # sign
    p = back((t - 2.6) / 0.45)
    if t > 2.6:
        ctx.save(); ctx.translate(760, 780); ctx.rotate(-0.14); ctx.scale(p, p)
        rrect(ctx, -170, -110, 340, 220, 22); setc(ctx, AMBER); ctx.fill()
        rrect(ctx, -156, -96, 312, 192, 14); setc(ctx, '#0b0d12'); ctx.set_line_width(4); ctx.stroke()
        text(ctx, 'NUR', 0, -18, 52, '#0b0d12', 1, bold=True, align='center')
        text(ctx, 'BARGELD', 0, 56, 68, '#0b0d12', 1, bold=True, align='center')
        ctx.restore()
    for k in range(4):
        a = appear(t, 3.4 + k * 0.2, 0.3)
        if a > 0:
            yy = 1030 - k * 22 + (1 - a) * -40
            ctx.save(); ctx.translate(780, yy); ctx.scale(1, 0.35)
            setc(ctx, '#c98f1c', a); ctx.arc(0, 0, 70, 0, 2 * math.pi); ctx.fill_preserve()
            setc(ctx, '#ffcf66', a); ctx.set_line_width(8); ctx.stroke()
            ctx.restore()

def ill_radio(ctx, t):
    # phone
    x, y = 200, 600
    rrect(ctx, x, y, 230, 440, 36); setc(ctx, PANEL); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    rrect(ctx, x + 18, y + 50, 194, 350, 16); setc(ctx, '#0e1218'); ctx.fill()
    for i in range(4):
        dead = t > 0.5 + 0.25 * (3 - i)
        h = 14 + i * 11
        rrect(ctx, x + 40 + i * 22, y + 110 - h, 14, h, 3)
        setc(ctx, DIM if dead else '#e8edf3', 0.35 if dead else 1); ctx.fill()
    a = appear(t, 1.7, 0.4)
    text(ctx, 'Kein Netz', x + 115, y + 250, 34, RED, a, bold=True, align='center')
    seg(ctx, x + 75, y + 300, x + 155, y + 300, RED, a * 0.6, 4)
    # radio
    rx, ry = 520, 800
    seg(ctx, rx + 300, ry, rx + 360, ry - 170, '#4a5363', 1, 7)
    tipx, tipy = rx + 360, ry - 170
    w_on = appear(t, 1.2, 0.8)
    for k in range(4):
        ph = (t * 0.55 + k / 4) % 1
        r = 25 + ph * 170
        setc(ctx, AMBER, (1 - ph) * 0.8 * w_on); ctx.set_line_width(6)
        ctx.arc(tipx, tipy, r, -math.pi * 0.95, -math.pi * 0.05); ctx.stroke()
    glow(ctx, tipx, tipy, 30, AMBER, 0.8 * w_on)
    rrect(ctx, rx, ry, 360, 230, 32); setc(ctx, '#2a2f3a'); ctx.fill_preserve()
    setc(ctx, '#4a5363'); ctx.set_line_width(4); ctx.stroke()
    circle(ctx, rx + 100, ry + 115, 78, '#1a1e26')
    pulse = 1 + 0.06 * math.sin(t * 14) * w_on
    for gx in range(-3, 4):
        for gy in range(-3, 4):
            if gx * gx + gy * gy <= 10:
                circle(ctx, rx + 100 + gx * 19 * pulse, ry + 115 + gy * 19 * pulse, 4.5, '#4a5363')
    rrect(ctx, rx + 200, ry + 40, 130, 50, 8); setc(ctx, '#0e1218'); ctx.fill()
    for k in range(7):
        seg(ctx, rx + 212 + k * 17, ry + 75, rx + 212 + k * 17, ry + 84, DIM, 1, 2)
    nx = rx + 225 + 80 * ease(t / 2.5)
    seg(ctx, nx, ry + 48, nx, ry + 84, AMBER, 1, 4)
    circle(ctx, rx + 230, ry + 160, 24, '#4a5363'); circle(ctx, rx + 300, ry + 160, 24, '#4a5363')

_rs = random.Random(7)
SHELF = []
cols = ['#e76f51', '#f4a261', '#e9c46a', '#2a9d8f', '#8ab17d', '#6d8ed4', '#c77dff', '#ef476f']
for s in range(4):
    for i in range(8):
        SHELF.append((s, i, _rs.randint(60, 105), _rs.choice(cols), _rs.uniform(0.6, 5.6)))
for k in (5, 18, 27):
    s, i, h, c, _ = SHELF[k]; SHELF[k] = (s, i, h, c, 99)

def ill_shelves(ctx, t):
    ys = [650, 790, 930, 1070]
    seg(ctx, 196, 520, 196, 1080, LINE, 1, 10, cairo.LINE_CAP_BUTT)
    seg(ctx, 884, 520, 884, 1080, LINE, 1, 10, cairo.LINE_CAP_BUTT)
    left = 0
    for s, i, h, c, dt in SHELF:
        p = ease((t - dt) / 0.35)
        if p < 1:
            left += 1
            x = 214 + i * 82
            yb = ys[s] - 5 - p * 30
            rrect(ctx, x, yb - h, 64, h, 8); setc(ctx, c, 1 - p); ctx.fill()
            rrect(ctx, x + 8, yb - h + 14, 48, 16, 4); setc(ctx, '#ffffff', 0.25 * (1 - p)); ctx.fill()
    for y in ys:
        seg(ctx, 190, y, 890, y, '#4a5363', 1, 10, cairo.LINE_CAP_BUTT)
    pct = round(100 * left / len(SHELF))
    col = GRAY if pct > 50 else (AMBER if pct > 25 else RED)
    text(ctx, f'Bestand: {pct} %', 884, 500, 38, col, 1, bold=True, align='right')

COUPONS = ['Brot', 'Milch', 'Mehl', 'Zucker', 'Fett', 'Reis', 'Kerzen', 'Benzin', 'Seife']

def ill_ration(ctx, t):
    p = ease(t / 0.8)
    ctx.save(); ctx.translate(540, 840 + (1 - p) * 300); ctx.rotate(-0.04)
    ctx.push_group()
    rrect(ctx, -230, -270, 460, 540, 10); setc(ctx, '#ece5d3'); ctx.fill()
    text(ctx, 'BEZUGSSCHEIN', 0, -200, 46, '#2a2a2a', 1, bold=True, align='center', spacing=2)
    seg(ctx, -180, -170, 180, -170, '#2a2a2a', 1, 3, cairo.LINE_CAP_BUTT)
    text(ctx, 'Haushalt Nr.', -180, -125, 26, '#555555', 1)
    seg(ctx, -20, -125, 180, -125, '#999999', 1, 2, cairo.LINE_CAP_BUTT)
    for k, name in enumerate(COUPONS):
        r, c = divmod(k, 3)
        x, y = -195 + c * 135, -90 + r * 115
        torn = k == 0 and t > 4.6
        if torn:
            off = ease((t - 4.6) / 0.6)
            ctx.save(); ctx.translate(off * 60, -off * 90); ctx.rotate(-0.3 * off)
            a = 1 - off
        else:
            a = 1
        ctx.set_dash([8, 6]); setc(ctx, '#777777', a); ctx.set_line_width(2)
        ctx.rectangle(x, y, 120, 95); ctx.stroke(); ctx.set_dash([])
        text(ctx, name, x + 60, y + 58, 26, '#2a2a2a', a, bold=True, align='center')
        if torn: ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(p)
    if t > 2.0:
        s = 1.8 - 0.8 * ease((t - 2.0) / 0.22)
        a = 0.88 * ease((t - 2.0) / 0.15)
        ctx.save(); ctx.translate(70, 150); ctx.rotate(-0.24); ctx.scale(s, s)
        rrect(ctx, -170, -62, 340, 124, 14); setc(ctx, '#d63a3a', a); ctx.set_line_width(9); ctx.stroke()
        text(ctx, 'AUSGEGEBEN', 0, 8, 46, '#d63a3a', a, bold=True, align='center')
        text(ctx, 'WOCHE 2', 0, 46, 26, '#d63a3a', a, bold=True, align='center', spacing=3)
        ctx.restore()
    ctx.restore()

DATA = [100, 101, 100, 101, 100, 78, 61, 52, 47, 44, 43, 42]

def ill_chart(ctx, t):
    x0, x1, y0, y1 = 190, 890, 620, 1060
    text(ctx, 'Wirtschaftsleistung (fiktiv)', x0, 575, 32, GRAY, 1)
    for k in range(1, 5):
        y = y1 - (y1 - y0) * k / 4.4
        seg(ctx, x0, y, x1, y, '#262d3a', 1, 2, cairo.LINE_CAP_BUTT)
    seg(ctx, x0, y1, x1, y1, LINE, 1, 3, cairo.LINE_CAP_BUTT)
    px = lambda i: x0 + (x1 - x0) * i / (len(DATA) - 1)
    py = lambda v: y1 - (y1 - y0) * v / 110
    ox = px(4)
    ctx.set_dash([10, 8]); seg(ctx, ox, y0 - 10, ox, y1, AMBER, 0.8, 3, cairo.LINE_CAP_BUTT); ctx.set_dash([])
    text(ctx, 'Tag 0', ox, y1 + 48, 30, AMBER, 1, bold=True, align='center')
    text(ctx, 'Monat 3', x1, y1 + 48, 30, GRAY, appear(t, 3.6, 0.4), align='right')
    prog = ease((t - 0.4) / 3.6) * (len(DATA) - 1)
    n = int(prog); fr = prog - n
    pts = [(px(i), py(DATA[i])) for i in range(n + 1)]
    if n < len(DATA) - 1:
        a, b = DATA[n], DATA[n + 1]
        pts.append((px(n + fr), py(a + (b - a) * fr)))
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for i in range(len(pts) - 1):
        c = '#dfe5ec' if i < 4 else RED
        seg(ctx, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], c, 1, 9)
    hx_, hy = pts[-1]
    hc = '#dfe5ec' if prog <= 4 else RED
    glow(ctx, hx_, hy, 50, hc, 0.5); circle(ctx, hx_, hy, 13, hc)
    if prog > 4.2:
        v = DATA[n] + ((DATA[n + 1] - DATA[n]) * fr if n < len(DATA) - 1 else 0)
        text(ctx, f'−{100 - v:.0f} %', min(hx_ + 24, x1 - 10), hy - 30, 44, RED, 1, bold=True,
             align='right' if hx_ > 760 else 'left')

_rl = random.Random(11)
LOCAL = []
for i in range(13):
    ang = i / 13 * 2 * math.pi + _rl.uniform(-0.2, 0.2)
    r = _rl.uniform(120, 250)
    LOCAL.append((540 + math.cos(ang) * r, 830 + math.sin(ang) * r * 0.95))
EDGES = []
for i, (ax, ay) in enumerate(LOCAL):
    d = sorted(range(len(LOCAL)), key=lambda j: (LOCAL[j][0] - ax) ** 2 + (LOCAL[j][1] - ay) ** 2)
    for j in d[1:3]:
        if (j, i) not in EDGES: EDGES.append((i, j))
    if i % 2 == 0: EDGES.append((i, -1))
_rl.shuffle(EDGES)
LABELS = {0: 'Werkstatt', 3: 'Markt', 7: 'Verein', 10: 'Nachbarn'}

def ill_local(ctx, t):
    cx, cy = 540, 830
    fa = 1 - appear(t, 0.5, 1.4)
    for k in range(8):
        ang = k / 8 * 2 * math.pi + 0.3
        ex, ey = cx + math.cos(ang) * 900, cy + math.sin(ang) * 900
        ctx.set_dash([14, 12]); seg(ctx, cx, cy, ex, ey, DIM, 0.7 * fa, 3, cairo.LINE_CAP_BUTT); ctx.set_dash([])
    for e, (i, j) in enumerate(EDGES):
        s = 1.8 + e * 0.09
        p = ease((t - s) / 0.4)
        if p <= 0: continue
        ax, ay = LOCAL[i]
        bx, by = (cx, cy) if j == -1 else LOCAL[j]
        seg(ctx, ax, ay, ax + (bx - ax) * p, ay + (by - ay) * p, TEAL, 0.75, 5)
    glow(ctx, cx, cy, 90, TEAL, 0.35)
    circle(ctx, cx, cy, 26, TEAL)
    for i, (x, y) in enumerate(LOCAL):
        a = appear(t, 1.0 + i * 0.1, 0.35)
        if a <= 0: continue
        circle(ctx, x, y, 14 * a, '#e8edf3', a)
        if i in LABELS:
            la = appear(t, 4.0 + 0.2 * list(LABELS).index(i), 0.4)
            al = 'left' if x >= cx else 'right'
            text(ctx, LABELS[i], x + (24 if al == 'left' else -24), y + 10, 32, '#e8edf3', la, bold=True, align=al)

_rb = random.Random(5)
PEOPLE = [(270 + c * 90, 930 + r * 70) for r in range(3) for c in range(7)]
PAIRS = []
while len(PAIRS) < 34:
    a, b = _rb.sample(range(len(PEOPLE)), 2)
    PAIRS.append((a, b, _rb.uniform(0.2, 1.2)))

def person(ctx, x, y, col, a):
    circle(ctx, x, y - 14, 11, col, a)
    setc(ctx, col, a); ctx.arc(x, y + 18, 20, math.pi, 2 * math.pi); ctx.fill()

def ill_broadcast(ctx, t):
    tx, top, base = 540, 560, 790
    fade_a = 1 - appear(t, 2.0, 0.8)
    for a_, b_, s in PAIRS:
        p = appear(t, s, 0.4) * fade_a
        if p > 0:
            (ax, ay), (bx, by) = PEOPLE[a_], PEOPLE[b_]
            ctx.set_line_width(3); setc(ctx, TEAL, 0.45 * p)
            mx, my = (ax + bx) / 2, min(ay, by) - 60
            ctx.move_to(ax, ay - 14); ctx.curve_to(mx, my, mx, my, bx, by - 14); ctx.stroke()
    pb = appear(t, 2.6, 0.6)
    if pb > 0:
        for i, (x, y) in enumerate(PEOPLE):
            seg(ctx, tx, base, x, y - 30, AMBER, 0.22 * pb, 2)
            ph = (t * 0.7 + i * 0.137) % 1
            if t > 2.8:
                circle(ctx, tx + (x - tx) * ph, base + (y - 30 - base) * ph, 5, AMBER, 0.9 * pb)
    # tower
    seg(ctx, tx, top, tx - 70, base, '#9aa4b2', 1, 7)
    seg(ctx, tx, top, tx + 70, base, '#9aa4b2', 1, 7)
    for k in range(1, 5):
        f = k / 5
        y = top + (base - top) * f
        seg(ctx, tx - 70 * f, y, tx + 70 * f, y, '#9aa4b2', 1, 4)
    wa = appear(t, 2.4, 0.5)
    for k in range(3):
        ph = (t * 0.6 + k / 3) % 1
        setc(ctx, AMBER, (1 - ph) * 0.7 * wa); ctx.set_line_width(5)
        ctx.arc(tx, top, 20 + ph * 130, -math.pi * 0.85, -math.pi * 0.15); ctx.stroke()
    blink = 0.5 + 0.5 * math.sin(t * 5)
    glow(ctx, tx, top, 34, RED, 0.6 * blink); circle(ctx, tx, top, 10, RED)
    for i, (x, y) in enumerate(PEOPLE):
        col = TEAL if t < 2.4 else '#e8edf3'
        person(ctx, x, y, col, 1)
    text(ctx, 'vorher: alle mit allen', 540, 1150, 34, TEAL, appear(t, 0.3, 0.4) * fade_a, bold=True, align='center')
    text(ctx, 'jetzt: einer an alle', 540, 1150, 34, AMBER, appear(t, 2.8, 0.4), bold=True, align='center')

NODES = [(240, 830, 0.3), (840, 830, 0.7), (420, 650, 3.6), (680, 670, 4.0), (380, 1010, 4.4),
         (720, 1000, 4.8), (540, 840, 5.2), (230, 1020, 5.6), (850, 640, 6.0)]
LINKS = [(0, 1, 1.4, 1.6), (0, 2, 3.8, 0.5), (2, 3, 4.2, 0.5), (3, 1, 4.5, 0.5), (0, 4, 4.7, 0.5),
         (4, 5, 5.0, 0.5), (5, 1, 5.3, 0.5), (6, 2, 5.5, 0.5), (6, 5, 5.8, 0.5), (7, 4, 6.0, 0.5), (8, 1, 6.3, 0.5)]

def ill_newnet(ctx, t):
    for i, j, s, d in LINKS:
        p = ease((t - s) / d)
        if p <= 0: continue
        (ax, ay, _), (bx, by, _) = NODES[i], NODES[j]
        col = AMBER if (i, j) == (0, 1) else TEAL
        seg(ctx, ax, ay, ax + (bx - ax) * p, ay + (by - ay) * p, col, 0.85, 6 if col == AMBER else 4)
        if p >= 1:
            ph = (t * 0.5 + i * 0.3) % 1
            circle(ctx, ax + (bx - ax) * ph, ay + (by - ay) * ph, 7, '#ffffff', 0.9)
    for x, y, s in NODES:
        a = appear(t, s, 0.4)
        if a <= 0: continue
        glow(ctx, x, y, 60, AMBER, 0.35 * a)
        circle(ctx, x, y, 18 * back((t - s) / 0.4), '#e8edf3', a)
    text(ctx, 'Kabel Nr. 1', 540, 800, 32, AMBER, appear(t, 2.6, 0.4) * (1 - appear(t, 5.0, 0.4)),
         bold=True, align='center')


BG = None
def background():
    global BG
    if BG is None:
        BG = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        c = cairo.Context(BG)
        g = cairo.LinearGradient(0, 0, 0, H)
        g.add_color_stop_rgb(0, *hx('#10131a')[:3]); g.add_color_stop_rgb(1, *hx('#07080c')[:3])
        c.set_source(g); c.paint()
        v = cairo.RadialGradient(W / 2, H * 0.43, 200, W / 2, H * 0.43, 1300)
        v.add_color_stop_rgba(0, *hx('#1b2130', 0.9)); v.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.set_source(v); c.paint()
    return BG
