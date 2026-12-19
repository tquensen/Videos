from base import *

FG = '#e8edf3'
BGC = '#0d1016'

def _st(ctx, col, a, w=10):
    setc(ctx, col, a); ctx.set_line_width(w)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)

def poly(ctx, pts):
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path()

def icon(ctx, name, x, y, s, col=FG, a=1.0, t=0.0):
    if a <= 0 or s <= 0: return
    ctx.new_path(); ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.push_group()
    a0 = 1.0
    _st(ctx, col, a0)
    c = ctx
    if name == 'globe':
        c.arc(0, 0, 90, 0, 2 * math.pi); c.stroke()
        c.save(); c.scale(0.45, 1); c.arc(0, 0, 90, 0, 2 * math.pi); c.restore(); c.stroke()
        for yy in (-45, 0, 45):
            hw = math.sqrt(90 ** 2 - yy ** 2)
            c.move_to(-hw, yy); c.line_to(hw, yy); c.stroke()
        c.move_to(0, -90); c.line_to(0, 90); c.stroke()
    elif name == 'server':
        for k in range(3):
            rrect(c, -85, -95 + k * 65, 170, 52, 10); c.stroke()
            circle(c, -55, -69 + k * 65, 8, col, a0)
            c.move_to(-20, -69 + k * 65); c.line_to(55, -69 + k * 65); _st(c, col, a0, 6); c.stroke(); _st(c, col, a0)
    elif name == 'laptop':
        rrect(c, -80, -80, 160, 110, 10); c.stroke()
        rrect(c, -108, 40, 216, 20, 8); c.fill()
    elif name == 'cloud':
        for cx_, cy_, r in ((-45, 20, 42), (5, -10, 58), (60, 22, 38)):
            c.arc(cx_, cy_, r, 0, 2 * math.pi); c.fill()
        c.rectangle(-45, 20, 105, 42); c.fill()
    elif name == 'letter':
        rrect(c, -95, -62, 190, 124, 10); c.stroke()
        c.move_to(-90, -55); c.line_to(0, 15); c.line_to(90, -55); c.stroke()
    elif name == 'train':
        rrect(c, -70, -95, 140, 155, 26); c.stroke()
        rrect(c, -48, -70, 96, 50, 8); c.stroke()
        circle(c, -38, 30, 11, col, a0); circle(c, 38, 30, 11, col, a0)
        c.move_to(-40, 72); c.line_to(-72, 100); c.stroke()
        c.move_to(40, 72); c.line_to(72, 100); c.stroke()
    elif name == 'plane':
        c.set_line_width(24); c.move_to(0, -95); c.line_to(0, 80); c.stroke()
        poly(c, [(-100, 15), (0, -30), (100, 15), (100, 32), (0, 8), (-100, 32)]); c.fill()
        poly(c, [(-38, 92), (0, 66), (38, 92), (38, 100), (-38, 100)]); c.fill()
    elif name == 'house':
        poly(c, [(-95, 0), (0, -85), (95, 0)]); c.stroke()
        c.rectangle(-70, 0, 140, 90); c.stroke()
        c.rectangle(-8, 40, 16, 42); c.fill()
        fl = 1 + 0.12 * math.sin(t * 13) + 0.06 * math.sin(t * 31)
        glow(c, 0, 26, 60, AMBER, 0.5)
        c.save(); c.translate(0, 28); c.scale(0.55, fl); c.arc(0, 0, 14, 0, 2 * math.pi); c.restore()
        setc(c, AMBER, a0); c.fill()
    elif name == 'phone':
        rrect(c, -58, -98, 116, 196, 18); c.stroke()
        circle(c, 0, 78, 7, col, a0)
        c.move_to(-20, -80); c.line_to(20, -80); c.stroke()
    elif name == 'phone_old':
        poly(c, [(-72, -2), (72, -2), (96, 82), (-96, 82)]); c.fill()
        c.rectangle(-62, -22, 22, 24); c.fill(); c.rectangle(40, -22, 22, 24); c.fill()
        _st(c, col, a0, 30); c.move_to(-72, -40); c.curve_to(-40, -78, 40, -78, 72, -40); c.stroke()
        rrect(c, -108, -55, 56, 34, 14); c.fill(); rrect(c, 52, -55, 56, 34, 14); c.fill()
        setc(c, BGC, 1); c.arc(0, 42, 30, 0, 2 * math.pi); c.fill()
        for k in range(8):
            ang = k / 8 * 2 * math.pi
            circle(c, math.cos(ang) * 19, 42 + math.sin(ang) * 19, 4.5, col, a0)
    elif name == 'truck':
        c.rectangle(-100, -60, 120, 100); c.stroke()
        rrect(c, 25, -25, 72, 65, 10); c.stroke()
        for wx in (-62, 58):
            setc(c, BGC, 1); c.arc(wx, 55, 20, 0, 2 * math.pi); c.fill()
            _st(c, col, a0); c.arc(wx, 55, 18, 0, 2 * math.pi); c.stroke()
    elif name == 'fuel':
        rrect(c, -70, -92, 95, 184, 12); c.stroke()
        c.rectangle(-50, -70, 55, 38); c.fill()
        c.move_to(25, -45); c.line_to(65, -45); c.line_to(65, 50); c.curve_to(65, 75, 40, 75, 40, 50); c.stroke()
    elif name == 'hospital':
        rrect(c, -92, -92, 184, 184, 30); c.stroke()
        c.rectangle(-20, -60, 40, 120); c.fill(); c.rectangle(-60, -20, 120, 40); c.fill()
    elif name == 'bolt':
        poly(c, [(22, -98), (-58, 12), (-6, 12), (-26, 98), (58, -18), (6, -18)]); c.fill()
    elif name == 'drop':
        c.move_to(0, -95); c.curve_to(30, -50, 65, -10, 65, 30)
        c.arc(0, 30, 65, 0, math.pi); c.curve_to(-65, -10, -30, -50, 0, -95); c.close_path(); c.fill()
    elif name == 'siren':
        c.arc(0, 25, 58, math.pi, 2 * math.pi); c.close_path(); c.fill()
        rrect(c, -82, 25, 164, 40, 10); c.fill()
        for ang in (-150, -120, -90, -60, -30):
            r = math.radians(ang)
            c.move_to(math.cos(r) * 78, 15 + math.sin(r) * 78)
            c.line_to(math.cos(r) * 108, 15 + math.sin(r) * 108); c.stroke()
    elif name == 'board':
        rrect(c, -105, -80, 210, 135, 8); c.stroke()
        c.move_to(-60, 55); c.line_to(-80, 100); c.stroke(); c.move_to(60, 55); c.line_to(80, 100); c.stroke()
        text(c, 'A B C', 0, -2, 46, col, a0, bold=True, align='center')
    elif name == 'basket':
        poly(c, [(-95, -5), (95, -5), (72, 85), (-72, 85)]); c.stroke()
        c.arc(0, -5, 62, math.pi, 2 * math.pi); c.stroke()
        for bx, by, bc in ((-40, -20, '#e9c46a'), (0, -28, '#e76f51'), (40, -20, '#8ab17d')):
            circle(c, bx, by, 20, bc, a0)
    elif name == 'shield':
        c.move_to(0, -96); c.line_to(82, -62); c.line_to(72, 20); c.curve_to(60, 60, 30, 80, 0, 96)
        c.curve_to(-30, 80, -60, 60, -72, 20); c.line_to(-82, -62); c.close_path(); c.stroke()
        c.move_to(-35, 0); c.line_to(-8, 28); c.line_to(40, -30); c.stroke()
    elif name == 'chartlock':
        c.move_to(-95, -90); c.line_to(-95, 80); c.line_to(95, 80); c.stroke()
        for k, h in enumerate((60, 100, 80, 130)):
            c.rectangle(-75 + k * 38, 70 - h, 24, h); c.fill()
        setc(c, BGC, 1); rrect(c, 25, -10, 85, 75, 10); c.fill()
        _st(c, AMBER, a0, 9); c.arc(67, -15, 22, math.pi, 2 * math.pi); c.stroke()
        rrect(c, 32, -15, 70, 62, 9); setc(c, AMBER, a0); c.fill()
    elif name == 'newspaper':
        rrect(c, -92, -85, 184, 170, 8); c.stroke()
        c.rectangle(-70, -65, 140, 26); c.fill()
        for k in range(4):
            c.move_to(-70, -15 + k * 25); c.line_to(-5, -15 + k * 25); _st(c, col, a0, 7); c.stroke()
        c.rectangle(10, -20, 60, 70); c.fill()
    elif name == 'wrench':
        c.rotate(-math.pi / 4)
        rrect(c, -16, -30, 32, 130, 14); c.fill()
        c.arc(0, -55, 42, 0, 2 * math.pi); c.fill()
        setc(c, BGC, 1); c.rectangle(-15, -105, 30, 50); c.fill()
    elif name == 'book':
        poly(c, [(-98, -62), (0, -42), (0, 82), (-98, 62)]); c.stroke()
        poly(c, [(98, -62), (0, -42), (0, 82), (98, 62)]); c.stroke()
        for k in range(3):
            _st(c, col, a0, 6)
            c.move_to(-78, -30 + k * 28); c.line_to(-20, -18 + k * 28); c.stroke()
            c.move_to(78, -30 + k * 28); c.line_to(20, -18 + k * 28); c.stroke()
    elif name == 'ballot':
        off = 40 * (1 - ease(((t % 3.0) - 0.5) / 1.2))
        c.rectangle(-36, -100 + 40 - off, 72, 85); c.stroke()
        _st(c, col, a0, 7)
        c.move_to(-14, -78 + 40 - off); c.line_to(14, -50 + 40 - off); c.stroke()
        c.move_to(14, -78 + 40 - off); c.line_to(-14, -50 + 40 - off); c.stroke()
        setc(c, BGC, 1); c.rectangle(-90, -8, 180, 108); c.fill()
        _st(c, col, a0); rrect(c, -88, -5, 176, 100, 10); c.stroke()
        c.move_to(-45, -5); c.line_to(45, -5); _st(c, BGC, 1, 14); c.stroke()
    elif name == 'music':
        c.move_to(-35, -70); c.line_to(-35, 50); c.stroke()
        c.move_to(60, -90); c.line_to(60, 30); c.stroke()
        poly(c, [(-40, -70), (65, -95), (65, -65), (-40, -40)]); c.fill()
        for hx_, hy in ((-58, 52), (37, 32)):
            c.save(); c.translate(hx_, hy); c.rotate(-0.4); c.scale(1.3, 0.95); c.arc(0, 0, 22, 0, 2 * math.pi); c.restore(); c.fill()
    elif name == 'heart':
        c.move_to(0, 85); c.curve_to(-125, 0, -70, -100, 0, -40); c.curve_to(70, -100, 125, 0, 0, 85); c.close_path(); c.fill()
    elif name == 'cash':
        rrect(c, -105, -58, 210, 116, 12); c.stroke()
        c.arc(0, 0, 32, 0, 2 * math.pi); c.stroke()
        text(c, '€', 0, 16, 46, col, a0, bold=True, align='center')
    elif name == 'notebook':
        rrect(c, -68, -92, 150, 184, 8); c.stroke()
        for k in range(5):
            circle(c, -68, -70 + k * 35, 9, col, a0)
        _st(c, col, a0, 6)
        for k in range(4):
            c.move_to(-35, -40 + k * 32); c.line_to(55, -40 + k * 32); c.stroke()
        text(c, 'Tel.', 10, -55, 30, col, a0, bold=True, align='center')
    elif name == 'radio':
        rrect(c, -100, -40, 200, 115, 16); c.stroke()
        c.arc(-45, 18, 32, 0, 2 * math.pi); c.stroke()
        c.rectangle(15, -15, 60, 20); c.fill()
        circle(c, 30, 40, 12, col, a0); circle(c, 62, 40, 12, col, a0)
        c.move_to(70, -40); c.line_to(100, -100); c.stroke()
    elif name == 'map':
        pts = [(-98, -70), (-33, -92), (33, -70), (98, -92), (98, 70), (33, 92), (-33, 70), (-98, 92)]
        poly(c, pts); c.stroke()
        c.move_to(-33, -92); c.line_to(-33, 70); c.stroke(); c.move_to(33, -70); c.line_to(33, 92); c.stroke()
        c.set_dash([10, 10]); _st(c, AMBER, a0, 6)
        c.move_to(-75, 50); c.curve_to(-40, -40, 20, 60, 70, -40); c.stroke(); c.set_dash([])
    elif name == 'pin':
        c.arc(0, -30, 60, math.pi * 0.8, math.pi * 2.2); c.line_to(0, 90); c.close_path(); c.fill()
        setc(c, BGC, 1); c.arc(0, -30, 24, 0, 2 * math.pi); c.fill()
    elif name == 'document':
        rrect(c, -72, -95, 144, 190, 8); c.stroke()
        _st(c, col, a0, 7)
        for k in range(5):
            c.move_to(-48, -60 + k * 28); c.line_to(48 - (k % 2) * 30, -60 + k * 28); c.stroke()
        _st(c, RED, a0, 7); c.arc(30, 55, 30, 0, 2 * math.pi); c.stroke()
    elif name == 'wheat':
        c.move_to(0, 95); c.curve_to(0, 30, 5, -30, 0, -95); c.stroke()
        for k in range(5):
            yy = -70 + k * 30
            for sgn in (-1, 1):
                c.save(); c.translate(sgn * 22, yy); c.rotate(sgn * 0.6); c.scale(0.55, 1)
                c.arc(0, 0, 24, 0, 2 * math.pi); c.restore(); c.fill()
    elif name == 'bike':
        for wx in (-58, 58):
            c.arc(wx, 35, 42, 0, 2 * math.pi); c.stroke()
        poly(c, [(-58, 35), (-12, -30), (40, -30), (0, 35)]); c.stroke()
        c.move_to(40, -30); c.line_to(58, 35); c.stroke()
        c.move_to(-25, -50); c.line_to(0, -50); c.stroke(); c.move_to(30, -50); c.line_to(55, -55); c.stroke()
    elif name == 'car':
        poly(c, [(-60, -5), (-35, -55), (40, -55), (65, -5)]); c.stroke()
        rrect(c, -105, -8, 210, 58, 18); c.fill()
        for wx in (-58, 58):
            setc(c, BGC, 1); c.arc(wx, 52, 26, 0, 2 * math.pi); c.fill()
            setc(c, col, a0); c.arc(wx, 52, 18, 0, 2 * math.pi); c.fill()
    elif name == 'chip':
        rrect(c, -58, -58, 116, 116, 12); c.stroke()
        rrect(c, -28, -28, 56, 56, 6); c.fill()
        _st(c, col, a0, 7)
        for k in range(-2, 3):
            for (x1, y1, x2, y2) in ((k * 22, -60, k * 22, -88), (k * 22, 60, k * 22, 88),
                                     (-60, k * 22, -88, k * 22), (60, k * 22, 88, k * 22)):
                c.move_to(x1, y1); c.line_to(x2, y2); c.stroke()
    elif name == 'cheque':
        rrect(c, -105, -55, 210, 110, 8); c.stroke()
        _st(c, col, a0, 6)
        c.move_to(-80, -25); c.line_to(20, -25); c.stroke()
        c.move_to(-80, 0); c.line_to(80, 0); c.stroke()
        c.move_to(20, 32); c.curve_to(35, 5, 45, 50, 58, 25); c.curve_to(65, 15, 75, 40, 85, 28); c.stroke()
        c.rectangle(45, -38, 42, 24); c.stroke()
    elif name == 'antenna':
        c.move_to(0, -90); c.line_to(-45, 95); c.stroke(); c.move_to(0, -90); c.line_to(45, 95); c.stroke()
        _st(c, col, a0, 6)
        for k in range(1, 5):
            f = k / 5
            yy = -90 + 185 * f
            c.move_to(-45 * f, yy); c.line_to(45 * f, yy); c.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()

def badge(ctx, kind, x, y, s=1.0, a=1.0):
    if a <= 0 or s <= 0 or not kind: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    col = {'x': RED, 'down': RED, '!': AMBER, '?': AMBER, 'ok': TEAL, 'up': TEAL}[kind]
    glow(ctx, 0, 0, 70, col, 0.35 * a)
    circle(ctx, 0, 0, 40, col, a)
    _st(ctx, BGC, a, 9)
    if kind == 'x':
        ctx.move_to(-15, -15); ctx.line_to(15, 15); ctx.stroke(); ctx.move_to(15, -15); ctx.line_to(-15, 15); ctx.stroke()
    elif kind == 'ok':
        ctx.move_to(-17, 2); ctx.line_to(-5, 15); ctx.line_to(18, -12); ctx.stroke()
    elif kind in ('!', '?'):
        text(ctx, kind, 0, 17, 50, BGC, a, bold=True, align='center')
    elif kind in ('up', 'down'):
        sg = -1 if kind == 'up' else 1
        ctx.move_to(0, -16 * sg); ctx.line_to(0, 17 * sg); ctx.stroke()
        ctx.move_to(-13, 3 * sg); ctx.line_to(0, 17 * sg); ctx.line_to(13, 3 * sg); ctx.stroke()
    ctx.restore()

def pop(t, s, d=0.5): return back((t - s) / d) if t > s else 0.0

# ---------------- motifs ----------------

def m_icon(ctx, t, ic, st=None, cap=None, col=FG):
    p = pop(t, 0.2, 0.6)
    fl = math.sin(t * 1.3) * 8
    icon(ctx, ic, 540, 820 + fl, 2.0 * p, col, clamp(p), t)
    badge(ctx, st, 540 + 170, 820 - 170 + fl, pop(t, 1.3, 0.45), clamp((t - 1.3) / 0.2))
    if cap:
        text(ctx, cap, 540, 1130, 36, DIM, appear(t, 1.6, 0.5), bold=True, align='center', spacing=3)

def m_row(ctx, t, items):
    n = len(items)
    xs = [540 + (k - (n - 1) / 2) * (300 if n == 3 else 380 if n == 2 else 230) for k in range(n)]
    sc = 1.15 if n == 3 else 1.4 if n == 2 else 0.9
    for k, (ic, st, lab) in enumerate(items):
        s0 = 0.3 + k * 0.45
        p = pop(t, s0, 0.55)
        y = 810 + math.sin(t * 1.2 + k) * 6
        icon(ctx, ic, xs[k], y, sc * p, FG, clamp(p), t)
        badge(ctx, st, xs[k] + 95 * sc, y - 95 * sc, 0.8 * pop(t, s0 + 1.4, 0.4), clamp((t - s0 - 1.4) / 0.2))
        text(ctx, lab, xs[k], y + 175 * sc / 1.15 + 20, 34, GRAY, appear(t, s0 + 0.4, 0.5), bold=True, align='center')

def m_pair(ctx, t, a, b, la, lb):
    pa = pop(t, 0.2, 0.55)
    fade = 1 - 0.55 * appear(t, 1.6, 0.6)
    icon(ctx, a, 270, 800, 1.35 * pa, FG, clamp(pa) * fade, t)
    badge(ctx, 'x', 270 + 120, 800 - 120, 0.8 * pop(t, 1.4, 0.4), clamp((t - 1.4) / 0.2))
    text(ctx, la, 270, 1040, 34, DIM, appear(t, 0.5, 0.5), bold=True, align='center')
    p = ease((t - 2.0) / 0.6)
    if p > 0:
        x1, x2 = 420, 420 + 240 * p
        seg(ctx, x1, 800, x2, 800, AMBER, 1, 10)
        if p > 0.9:
            _st(ctx, AMBER, 1, 10); ctx.move_to(x2 - 28, 772); ctx.line_to(x2 + 2, 800); ctx.line_to(x2 - 28, 828); ctx.stroke()
    pb = pop(t, 2.6, 0.55)
    icon(ctx, b, 810, 800 + math.sin(t * 1.3) * 7, 1.35 * pb, TEAL, clamp(pb), t)
    text(ctx, lb, 810, 1040, 34, TEAL, appear(t, 2.9, 0.5), bold=True, align='center')

def m_queue(ctx, t, label='BANK', n=26):
    # building
    bx, by = 860, 640
    poly(ctx, [(bx - 140, by), (bx, by - 80), (bx + 140, by)]); setc(ctx, '#9aa4b2'); ctx.fill()
    for k in range(4):
        ctx.rectangle(bx - 110 + k * 66, by + 15, 26, 150); ctx.fill()
    ctx.rectangle(bx - 140, by + 165, 280, 18); ctx.fill()
    text(ctx, label, bx, by - 15, 30, BGC, 1, bold=True, align='center', spacing=3)
    path = []
    x, y, d = bx - 170, by + 150, -1
    for i in range(n):
        path.append((x, y))
        x += d * 78
        if x < 140 or x > bx - 120:
            x -= d * 78; y += 115; d = -d
    for i, (px_, py_) in enumerate(path):
        s0 = 0.2 + i * 0.22
        a = appear(t, s0, 0.35)
        if a <= 0: continue
        dy = (1 - a) * -30 + math.sin(t * 2 + i) * 2
        person(ctx, px_, py_ + dy, '#e8edf3' if i % 5 else AMBER, a)
    cnt = sum(1 for i in range(len(path)) if t > 0.2 + i * 0.22)
    text(ctx, f'Wartende: {cnt}', 80, 600, 36, GRAY, appear(t, 0.5, 0.4), bold=True)

def m_bars(ctx, t, title, items, col):
    text(ctx, title, 80, 560, 32, GRAY, appear(t, 0.2, 0.4))
    for k, (lab, v) in enumerate(items):
        y = 620 + k * 96
        s0 = 0.5 + k * 0.3
        a = appear(t, s0, 0.4)
        text(ctx, lab, 80, y + 30, 34, '#e8edf3', a, bold=True)
        p = ease((t - s0 - 0.2) / 1.0)
        wmax = 760
        w = wmax * abs(v) / 100 * p
        rrect(ctx, 80, y + 45, max(w, 1), 30, 8); setc(ctx, col, 0.9 * a); ctx.fill()
        if p > 0.05:
            sgn = '+' if v > 0 else '−'
            text(ctx, f'{sgn}{abs(v) * p:.0f} %', 80 + w + 16, y + 72, 32, col, a, bold=True)

def m_line(ctx, t, title, data, col, mark=None, l0='', l1='', ymax=None):
    x0, x1, y0, y1 = 120, 900, 620, 1050
    text(ctx, title, x0, 575, 32, GRAY, 1)
    ymax = ymax or max(data) * 1.15
    for k in range(1, 5):
        y = y1 - (y1 - y0) * k / 4.4
        seg(ctx, x0, y, x1, y, '#262d3a', 1, 2, cairo.LINE_CAP_BUTT)
    seg(ctx, x0, y1, x1, y1, LINE, 1, 3, cairo.LINE_CAP_BUTT)
    px = lambda i: x0 + (x1 - x0) * i / (len(data) - 1)
    py = lambda v: y1 - (y1 - y0) * v / ymax
    if mark is not None:
        ctx.set_dash([10, 8]); seg(ctx, px(mark), y0 - 10, px(mark), y1, AMBER, 0.8, 3, cairo.LINE_CAP_BUTT); ctx.set_dash([])
    text(ctx, l0, x0, y1 + 48, 30, GRAY, 1)
    text(ctx, l1, x1, y1 + 48, 30, GRAY, appear(t, 3.6, 0.4), align='right')
    prog = ease((t - 0.4) / 3.6) * (len(data) - 1)
    n = int(prog); fr = prog - n
    pts = [(px(i), py(data[i])) for i in range(n + 1)]
    if n < len(data) - 1:
        pts.append((px(n + fr), py(data[n] + (data[n + 1] - data[n]) * fr)))
    # area
    ctx.move_to(pts[0][0], y1)
    for p_ in pts: ctx.line_to(*p_)
    ctx.line_to(pts[-1][0], y1); ctx.close_path(); setc(ctx, col, 0.12); ctx.fill()
    for i in range(len(pts) - 1):
        seg(ctx, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], col, 1, 8)
    glow(ctx, pts[-1][0], pts[-1][1], 50, col, 0.5); circle(ctx, pts[-1][0], pts[-1][1], 12, col)

def m_spokes(ctx, t, center, labels, fail_at=3.0):
    cx, cy = 540, 820
    n = len(labels)
    f = appear(t, fail_at, 0.6)
    for k, lab in enumerate(labels):
        ang = -math.pi / 2 + k * 2 * math.pi / n
        x, y = cx + math.cos(ang) * 330, cy + math.sin(ang) * 230
        a = appear(t, 0.3 + k * 0.2, 0.4)
        if f > 0: ctx.set_dash([12, 12])
        seg(ctx, cx, cy, cx + (x - cx) * a, cy + (y - cy) * a, TEAL if f < 0.5 else RED, 0.7 * (1 - 0.6 * f), 5)
        ctx.set_dash([])
        if f < 1 and a > 0:
            ph = (t * 0.8 + k * 0.17) % 1
            circle(ctx, cx + (x - cx) * ph, cy + (y - cy) * ph, 6, '#ffffff', 0.8 * (1 - f) * a)
        rrect(ctx, x - 105, y - 34, 210, 68, 34); setc(ctx, PANEL, a); ctx.fill_preserve()
        setc(ctx, LINE, a); ctx.set_line_width(3); ctx.stroke()
        text(ctx, lab, x, y + 12, 31, '#e8edf3', a, bold=True, align='center')
    col = TEAL if f < 0.5 else RED
    glow(ctx, cx, cy, 160, col, 0.35)
    circle(ctx, cx, cy, 82, col)
    text(ctx, center, cx, cy + 14, 38, BGC, 1, bold=True, align='center')

def m_apps(ctx, t):
    x, y, w, h = 390, 540, 300, 560
    rrect(ctx, x, y, w, h, 40); setc(ctx, PANEL); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    rrect(ctx, x + 18, y + 50, w - 36, h - 100, 18); setc(ctx, '#0e1218'); ctx.fill()
    cols_ = ['#e76f51', '#2a9d8f', '#6d8ed4', '#e9c46a', '#c77dff', '#8ab17d', '#ef476f', '#f4a261', '#4cc9f0', '#90be6d', '#f9844a', '#577590']
    for k in range(12):
        r, c = divmod(k, 3)
        tx, ty = x + 45 + c * 75, y + 80 + r * 85
        dead = appear(t, 1.0 + k * 0.28, 0.4)
        rrect(ctx, tx, ty, 58, 58, 14)
        cr, cg, cb, _ = hx(cols_[k]); gr, gg, gb, _ = hx('#3a4352')
        ctx.set_source_rgba(cr + (gr - cr) * dead, cg + (gg - cg) * dead, cb + (gb - cb) * dead, 1); ctx.fill()
        if dead > 0.5:
            text(ctx, '!', tx + 29, ty + 42, 34, RED, dead, bold=True, align='center')
    sp = t * 5
    setc(ctx, GRAY, 0.9); ctx.set_line_width(6)
    ctx.arc(x + w / 2, y + h - 95, 18, sp, sp + 4.2); ctx.stroke()
    text(ctx, 'Keine Verbindung', x + w / 2, y + h - 30 - 20, 26, RED, appear(t, 2.5, 0.4), bold=True, align='center')

RUMORS = [('Angriff?', 260, 640), ('Sonnensturm?', 760, 600), ('Hacker?', 300, 860), ('Sabotage?', 780, 840),
          ('Absicht?', 540, 740), ('Ein Test?', 240, 1040), ('Virus?', 820, 1060), ('Satelliten?', 540, 970)]

def m_rumors(ctx, t):
    for k, (w, x, y) in enumerate(RUMORS):
        p = pop(t, 0.3 + k * 0.45, 0.45)
        if p <= 0: continue
        dy = math.sin(t * 1.5 + k) * 6
        font(ctx, 38, True); tw = ctx.text_extents(w)[4]
        ctx.save(); ctx.translate(x, y + dy); ctx.scale(p, p)
        col = AMBER if k % 3 == 0 else ('#e8edf3' if k % 3 == 1 else TEAL)
        rrect(ctx, -tw / 2 - 28, -40, tw + 56, 80, 26); setc(ctx, PANEL); ctx.fill_preserve()
        setc(ctx, col); ctx.set_line_width(4); ctx.stroke()
        poly(ctx, [(-20, 38), (-5, 38), (-30, 64)]); setc(ctx, col); ctx.fill()
        text(ctx, w, 0, 13, 38, col, 1, bold=True, align='center')
        ctx.restore()

def m_calendar(ctx, t):
    day = min(7, 1 + int(max(0, t - 0.4) / 0.5))
    x, y = 540, 790
    rrect(ctx, x - 170, y - 190, 340, 360, 28); setc(ctx, '#e8edf3'); ctx.fill()
    rrect(ctx, x - 170, y - 190, 340, 90, 28); setc(ctx, RED); ctx.fill()
    ctx.rectangle(x - 170, y - 130, 340, 30); ctx.fill()
    text(ctx, 'TAG', x, y - 128, 40, '#ffffff', 1, bold=True, align='center', spacing=6)
    ph = ((t - 0.4) % 0.5) / 0.5 if t < 3.9 and t > 0.4 else 1
    sc = 0.85 + 0.15 * ease(ph * 3)
    ctx.save(); ctx.translate(x, y + 60); ctx.scale(1, sc)
    text(ctx, str(day), 0, 60, 200, BGC, 1, bold=True, align='center'); ctx.restore()
    for k in (-90, 90):
        circle(ctx, x + k, y - 195, 14, '#9aa4b2')
    text(ctx, 'Rückkehr: nicht absehbar', 540, 1120, 38, RED, appear(t, 4.2, 0.5), bold=True, align='center')

def m_generations(ctx, t, lo, ly, items=('book', 'letter', 'map')):
    def fig(x, y, s, col, cane=False):
        circle(ctx, x, y - 120 * s, 34 * s, col)
        setc(ctx, col); ctx.arc(x, y + 10 * s, 70 * s, math.pi, 2 * math.pi); ctx.close_path(); ctx.fill()
        rrect(ctx, x - 70 * s, y + 5 * s, 140 * s, 90 * s, 20 * s); ctx.fill()
        if cane:
            seg(ctx, x + 85 * s, y - 20 * s, x + 95 * s, y + 100 * s, col, 1, 9)
    a1 = appear(t, 0.2, 0.5); a2 = appear(t, 0.6, 0.5)
    ctx.push_group(); fig(270, 900, 1.15, '#9aa4b2', True); ctx.pop_group_to_source(); ctx.paint_with_alpha(a1)
    ctx.push_group(); fig(810, 930, 0.85, TEAL); ctx.pop_group_to_source(); ctx.paint_with_alpha(a2)
    text(ctx, lo, 270, 1080, 34, GRAY, a1, bold=True, align='center')
    text(ctx, ly, 810, 1080, 34, TEAL, a2, bold=True, align='center')
    for k, ic in enumerate(items):
        s0 = 1.3 + k * 1.1
        ph = clamp((t - s0) / 1.6)
        if ph <= 0: continue
        x = 330 + (760 - 330) * ease(ph)
        y = 700 - math.sin(ph * math.pi) * 120
        icon(ctx, ic, x, y, 0.45, AMBER, 1 - 0.0 * ph, t)

def m_distance(ctx, t, mid='Wochen'):
    for x, col in ((150, '#e8edf3'), (930, TEAL)):
        ctx.save(); ctx.translate(x, 860); ctx.scale(2.2, 2.2); ctx.translate(-x, -860); person(ctx, x, 860, col, 1); ctx.restore()
    ctx.set_dash([4, 18]); seg(ctx, 230, 830, 850, 830, DIM, 0.8, 6); ctx.set_dash([])
    ph = clamp((t - 0.6) / 7.0)
    x = 230 + 620 * ph
    icon(ctx, 'letter', x, 790, 0.45, AMBER, 1, t)
    text(ctx, mid, 540, 990, 40, AMBER, appear(t, 1.0, 0.5), bold=True, align='center')
    seg(ctx, 230, 940, 850, 940, '#262d3a', 1, 8)
    seg(ctx, 230, 940, 230 + 620 * ph, 940, AMBER, 1, 8)

_rg = random.Random(21)
GATHER = []
for i in range(27):
    g = i % 3
    gx, gy = [(300, 760), (780, 760), (540, 1000)][g]
    ang = _rg.uniform(0, 2 * math.pi); r = _rg.uniform(20, 95)
    GATHER.append(((_rg.uniform(60, 1020), _rg.uniform(520, 1120)), (gx + math.cos(ang) * r, gy + math.sin(ang) * r), g))

def m_gather(ctx, t, labels=('Verein', 'Nachbarn', 'Markt')):
    p = ease((t - 0.8) / 2.5)
    for g, (gx, gy) in enumerate([(300, 760), (780, 760), (540, 1000)]):
        a = appear(t, 3.0 + g * 0.3, 0.6)
        glow(ctx, gx, gy, 190, TEAL, 0.22 * a)
        text(ctx, labels[g], gx, gy - 130 if g < 2 else gy + 160, 34, TEAL, a, bold=True, align='center')
    for (sx, sy), (ex, ey), g in GATHER:
        x = sx + (ex - sx) * p; y = sy + (ey - sy) * p
        circle(ctx, x, y, 15, '#e8edf3' if p < 0.95 else TEAL, appear(t, 0.1, 0.5))

def m_globe_routes(ctx, t):
    cx, cy = 540, 820
    for k in range(10):
        ang = k / 10 * 2 * math.pi + 0.2
        ex, ey = cx + math.cos(ang) * 470, cy + math.sin(ang) * 330
        f = 1 - appear(t, 1.0 + k * 0.25, 0.6) if k % 4 else 1 - 0.6 * appear(t, 3.0, 0.6)
        mx, my = (cx + ex) / 2 + math.sin(ang) * 80, (cy + ey) / 2 - math.cos(ang) * 80
        ctx.set_dash([12, 10]); setc(ctx, AMBER, 0.7 * f); ctx.set_line_width(4)
        ctx.move_to(cx, cy); ctx.curve_to(mx, my, mx, my, ex, ey); ctx.stroke(); ctx.set_dash([])
        circle(ctx, ex, ey, 12, AMBER, f)
        if f > 0.05:
            ph = (t * 0.35 + k * 0.13) % 1
            bx = (1 - ph) ** 2 * cx + 2 * (1 - ph) * ph * mx + ph ** 2 * ex
            by = (1 - ph) ** 2 * cy + 2 * (1 - ph) * ph * my + ph ** 2 * ey
            ctx.rectangle(bx - 9, by - 7, 18, 14); setc(ctx, '#ffffff', 0.9 * f); ctx.fill()
    circle(ctx, cx, cy, 128, BGC)
    icon(ctx, 'globe', cx, cy, 1.35, '#e8edf3', 1, t)

def m_relay(ctx, t):
    xs = [200, 540, 880]
    for k, x in enumerate(xs):
        icon(ctx, 'antenna', x, 880, 1.2, '#9aa4b2', appear(t, 0.2 + k * 0.3, 0.4), t)
    for k in range(2):
        s0 = 1.2 + k * 1.8
        for j in range(3):
            ph = ((t - s0) * 0.7 + j / 3) % 1 if t > s0 else -1
            if ph < 0: continue
            setc(ctx, AMBER, (1 - ph) * 0.8); ctx.set_line_width(5)
            ctx.arc(xs[k], 770, 20 + ph * 150, -math.pi * 0.35, math.pi * 0.0 - 0.1); ctx.stroke()
        pm = clamp((t - s0) / 1.5)
        if pm > 0:
            x = xs[k] + (xs[k + 1] - xs[k]) * pm
            y = 770 - math.sin(pm * math.pi) * 90
            icon(ctx, 'letter', x, y, 0.32, AMBER, 1, t)
    for k, x in enumerate(xs):
        circle(ctx, x, 770, 12, RED if (t * 2 + k) % 1 < 0.5 else '#702020')
    text(ctx, 'Stadt A', 200, 1110, 32, GRAY, 1, bold=True, align='center')
    text(ctx, 'Funkamateur', 540, 1110, 32, AMBER, 1, bold=True, align='center')
    text(ctx, 'Stadt B', 880, 1110, 32, GRAY, 1, bold=True, align='center')
