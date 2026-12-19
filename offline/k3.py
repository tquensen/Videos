"""Kapitel 3: Der erste Monat (Abschnitte 25–33). Bühne 1100×820."""
from qhelp import *
from k1 import factory, R, globe
from k2 import tower, bank

COUP = ['Brot', 'Milch', 'Benzin', 'Mehl', 'Zucker', 'Reis', 'Kerzen', 'Seife', 'Öl']


# ------------------------------------------------------------ 25 Notstand und Bezugsscheine
def s025(ctx, t, c):
    tn, tb, tt, tg = c('notstand'), c('bezugsscheine'), c('treibstoff'), c('güter')
    p = pop(t, tn - 0.1, 0.5)
    if p > 0:
        ctx.save(); ctx.translate(550, 70); ctx.scale(p, p)
        rrect(ctx, -230, -42, 460, 84, 12); setc(ctx, RED, clamp(p)); ctx.fill()
        text(ctx, 'NOTSTAND', 0, 18, 52, '#ffffff', clamp(p), bold=True, align='center', spacing=8)
        ctx.restore()
    sa = appear(t, tb - 0.4, 0.5)
    if sa > 0:
        ctx.save(); ctx.translate(290, 470 + (1 - sa) * 60); ctx.rotate(-0.03)
        rrect(ctx, -230, -300, 460, 600, 10); setc(ctx, '#ece5d3', sa); ctx.fill()
        text(ctx, 'BEZUGSSCHEIN', 0, -240, 40, '#2a2a2a', sa, bold=True, align='center', spacing=2)
        seg(ctx, -190, -215, 190, -215, '#2a2a2a', sa, 3, cairo.LINE_CAP_BUTT)
        text(ctx, 'Haushalt Nr. 4711', -190, -175, 24, '#555555', sa)
        for k, name in enumerate(COUP):
            r_, c_ = divmod(k, 3)
            x, y = -195 + c_ * 135, -140 + r_ * 135
            hl = (name == 'Benzin' and t > tt) or (name != 'Benzin' and t > tg + k * 0.05)
            if hl:
                rrect(ctx, x, y, 120, 110, 6); setc(ctx, AMBER, 0.35 * sa); ctx.fill()
            ctx.set_dash([8, 6]); setc(ctx, '#777777', sa); ctx.set_line_width(2)
            ctx.new_path(); ctx.rectangle(x, y, 120, 110); ctx.stroke(); ctx.set_dash([])
            text(ctx, name, x + 60, y + 65, 26, '#2a2a2a', sa, bold=True, align='center')
        ctx.restore()
        stamp_mark(ctx, 340, 720, 'GENEHMIGT', t, c('stempeln'), '#d63a3a', -0.22, 44, 'WOCHE 2')
    # Vorrang
    tk, tw = c('krankenhäuser'), c('wasserwerke')
    va = appear(t, tk - 0.4, 0.4)
    text(ctx, 'Zuerst versorgt:', 620, 200, 30, GRAY, va, bold=True)
    for k, (ic, lab, tk_) in enumerate((('hospital', 'Krankenhäuser', tk), ('drop', 'Wasserwerke', tw))):
        y = 270 + k * 120
        a = appear(t, tk_ - 0.15, 0.3)
        panel(ctx, 610, y - 50, 450, 100, 18, PANEL, LINE, a)
        text(ctx, str(k + 1), 655, y + 18, 50, AMBER, a, bold=True, align='center')
        icon(ctx, ic, 730, y, 0.4, '#e8edf3', a, t)
        text(ctx, lab, 790, y + 12, 32, '#e8edf3', a, bold=True)
        badge(ctx, 'ok', 1035, y - 45, 0.45 * pop(t, tk_ + 0.3, 0.4), clamp((t - tk_ - 0.3) / 0.2))
    for k, (ic, lab, key) in enumerate((('document', 'Papier', 'papier'), ('bike', 'Boten', 'boten'), (None, 'Stempel', 'stempeln'))):
        x = 680 + k * 150
        p = pop(t, c(key) - 0.15, 0.45)
        if ic: icon(ctx, ic, x, 640, 0.5 * p, '#e8edf3', clamp(p), t)
        else:
            if p > 0:
                rrect(ctx, x - 30, 590, 60, 40, 8); setc(ctx, '#9aa4b2', clamp(p)); ctx.fill()
                rrect(ctx, x - 50, 630, 100, 30, 6); setc(ctx, '#d63a3a', clamp(p)); ctx.fill()
                circle(ctx, x, 580, 22, '#9aa4b2', clamp(p))
        text(ctx, lab, x, 730, 26, GRAY, clamp(p), bold=True, align='center')


# ------------------------------------------------------------ 26 Rückkehr des Papiers
def typewriter(ctx, x, y, s, t, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    paper(ctx, 0, -95, 150, 120, a)
    for k in range(3): seg(ctx, -55, -125 + k * 20, -55 + (90 if k < 2 else 90 * clamp((t % 3) / 3)), -125 + k * 20, '#9aa4b2', a, 3)
    rrect(ctx, -110, -50, 220, 26, 10); setc(ctx, '#4a5363', a); ctx.fill()
    poly(ctx, [(-130, -25), (130, -25), (150, 60), (-150, 60)]); setc(ctx, '#2f3848', a); ctx.fill()
    for r_ in range(3):
        for k in range(9 - r_):
            circle(ctx, -110 + r_ * 12 + k * 27, -5 + r_ * 22, 9, '#9aa4b2', a)
    ctx.restore()


def cardbox(ctx, x, y, s, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(6):
        paper(ctx, -40 + k * 16, -40 - (k % 2) * 8, 110, 80, a, -0.05 + k * 0.02, '#f2f0ea' if k % 2 else '#dfe8f2')
    rrect(ctx, -110, -10, 220, 80, 8); setc(ctx, '#8a6a48', a); ctx.fill()
    rrect(ctx, -30, 15, 60, 18, 4); setc(ctx, '#c9a66b', a); ctx.fill()
    ctx.restore()


def formstack(ctx, x, y, s, n, a=1.0, lab='Formular'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(n):
        ox, oy = k * 14, -k * 14
        rrect(ctx, -80 + ox, -100 + oy, 160, 200, 4); setc(ctx, '#f2f0ea', a); ctx.fill_preserve()
        setc(ctx, '#9aa4b2', a); ctx.set_line_width(2); ctx.stroke()
    ox, oy = (n - 1) * 14, -(n - 1) * 14
    text(ctx, lab, ox, -60 + oy, 22, '#2a2a2a', a, bold=True, align='center')
    for j in range(5): seg(ctx, -55 + ox, -25 + oy + j * 24, 55 + ox, -25 + oy + j * 24, '#b0b6c0', a, 3)
    ctx.restore()


def s026(ctx, t, c):
    for k, (fn, lab, key) in enumerate(((typewriter, 'Schreibmaschinen', 'schreibmaschinen'), (cardbox, 'Karteikarten', 'karteikarten'),
                                        (None, 'Formulare', 'formulare'))):
        x = 180 + k * 370
        p = pop(t, c(key) - 0.2, 0.5)
        if p <= 0: continue
        if fn is typewriter: typewriter(ctx, x, 200, 0.9 * p, t, clamp(p))
        elif fn is cardbox: cardbox(ctx, x, 200, 0.9 * p, clamp(p))
        else: formstack(ctx, x, 190, 0.75 * p, 4, clamp(p))
        text(ctx, lab, x, 330, 28, GRAY, clamp(p), bold=True, align='center')
    to, td, tw = c('onlineantrag'), c('dreifacher'), c('wochen')
    oa = appear(t, to - 0.2, 0.4)
    if oa > 0:
        panel(ctx, 40, 400, 480, 200, 20, PANEL, TEAL, oa)
        icon(ctx, 'laptop', 140, 495, 0.6, '#e8edf3', oa, t)
        text(ctx, 'Online-Antrag', 250, 480, 32, '#e8edf3', oa, bold=True)
        text(ctx, '5 Minuten', 250, 530, 32, TEAL, oa, bold=True)
    da = appear(t, td - 0.3, 0.4)
    if da > 0:
        panel(ctx, 580, 400, 480, 200, 20, PANEL, AMBER, da)
        n = 1 + int(2 * clamp((t - td) / 0.6))
        formstack(ctx, 680, 510, 0.5, n, da)
        text(ctx, 'Formular', 800, 480, 32, '#e8edf3', da, bold=True)
        text(ctx, 'dreifach', 800, 530, 32, AMBER, da, bold=True)
    ba = appear(t, tw - 0.6, 0.4)
    if ba > 0:
        text(ctx, 'Bearbeitungszeit', 40, 670, 26, GRAY, ba, bold=True)
        rrect(ctx, 300, 650, 12, 28, 5); setc(ctx, TEAL, ba); ctx.fill()
        text(ctx, '5 Min.', 325, 673, 24, TEAL, ba, bold=True)
        p = ease((t - tw + 0.2) / 1.0)
        rrect(ctx, 40, 710, max(10, 760 * p), 40, 10); setc(ctx, RED, 0.9 * ba); ctx.fill()
        text(ctx, '3 Wochen', 40 + 760 * p + 20, 740, 30, RED, ba * clamp(p * 2), bold=True)


# ------------------------------------------------------------ 27 Boten und Briefe
def mailbox(ctx, x, y, s, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    seg(ctx, 0, 80, 0, 200, '#4a5363', a, 14)
    rrect(ctx, -80, -90, 160, 170, 30); setc(ctx, AMBER, a); ctx.fill()
    rrect(ctx, -50, -45, 100, 14, 7); setc(ctx, '#2a1d05', a); ctx.fill()
    text(ctx, 'POST', 0, 40, 30, '#2a1d05', a, bold=True, align='center', spacing=4)
    ctx.restore()


def envelope(ctx, x, y, s, col='#f2f0ea', a=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -60, -40, 120, 80, 6); setc(ctx, col, a); ctx.fill()
    setc(ctx, '#9aa4b2', a); ctx.set_line_width(3); ctx.new_path(); ctx.move_to(-58, -36); ctx.line_to(0, 8); ctx.line_to(58, -36); ctx.stroke()
    ctx.restore()


def s027(ctx, t, c):
    tp = c('post')
    ma = appear(t, tp - 0.2, 0.4)
    mailbox(ctx, 150, 230, 1.0, ma)
    for k in range(3):
        q = ((t - tp) * 0.5 + k / 3) % 1
        if t > tp: envelope(ctx, 150, 60 + q * 90, 0.45, '#f2f0ea', ma * (1 - q) * appear(t, tp, 0.4))
    tk = c('kuriere')
    q = ease((t - tk + 0.2) / 2.5)
    if t > tk - 0.4:
        x = lerp(330, 940, q)
        icon(ctx, 'bike', x, 330, 0.75, '#e8edf3', appear(t, tk - 0.4, 0.3), t)
        envelope(ctx, x + 10, 255, 0.35, AMBER, appear(t, tk - 0.4, 0.3))
        chip(ctx, 660, 420, 'eigene Kuriere', GRAY, appear(t, tk, 0.3), 24)
        seg(ctx, 300, 390, 1060, 390, '#3a4352', appear(t, tk - 0.4, 0.3), 5)
    tsk, tb = c('sekunden'), c('brief')
    ca = appear(t, tsk - 0.3, 0.3)
    if ca > 0:
        bubble(ctx, 560, 60, 220, 80, TEAL, ca, 'left')
        text(ctx, 'in Sekunden', 670, 110, 28, TEAL, ca, bold=True, align='center')
        strike(ctx, 570, 120, 770, 70, ease((t - tb) / 0.3), RED, ca, 7)
        arrow(ctx, 800, 100, 870, 100, GRAY, appear(t, tb - 0.1, 0.3), 5)
        envelope(ctx, 960, 100, 0.8, '#f2f0ea', appear(t, tb, 0.3))
    # Strecke quer durchs Land
    tq, tt = c('quer'), c('tage')
    ra = appear(t, tq - 0.5, 0.4)
    if ra > 0:
        x0, x1, y = 120, 980, 640
        seg(ctx, x0, y, x1, y, '#3a4352', ra, 6)
        for k, lab in enumerate(('Mo', 'Di', 'Mi', 'Do')):
            x = lerp(x0, x1, k / 3)
            circle(ctx, x, y, 12, AMBER if t > tq + k * 0.8 else '#3a4352', ra)
            text(ctx, lab, x, y + 55, 28, GRAY, ra, bold=True, align='center')
        p = clamp((t - tq) / 2.6)
        envelope(ctx, lerp(x0, x1, p), y - 60, 0.6, '#f2f0ea', ra)
        text(ctx, f'Tag {1 + int(p * 3)}', 550, 780, 32, AMBER, appear(t, tt - 0.2, 0.3), bold=True, align='center')


# ------------------------------------------------------------ 28 Navigation wie früher
def foldmap(ctx, x, y, w, h, p, a=1.0):
    n = 4
    pw = w / n
    for k in range(n):
        f = clamp(p * n - k)
        if f <= 0 and k > 0: continue
        sx = abs(math.cos((1 - f) * math.pi / 2)) if k > 0 else 1
        px = x + k * pw
        ctx.save(); ctx.translate(px, y)
        ctx.scale(max(0.02, sx), 1)
        rrect(ctx, 0, 0, pw, h, 3); setc(ctx, '#e9e2cf' if k % 2 else '#f2ecd9', a); ctx.fill()
        setc(ctx, '#e76f51', a); ctx.set_line_width(5); ctx.new_path(); ctx.move_to(0, h * (0.3 + 0.1 * k)); ctx.line_to(pw, h * (0.4 + 0.1 * k)); ctx.stroke()
        setc(ctx, '#f4a261', a); ctx.set_line_width(3); ctx.new_path(); ctx.move_to(pw * 0.3, 0); ctx.line_to(pw * 0.6, h); ctx.stroke()
        setc(ctx, '#8ab17d', 0.5 * a); ctx.new_path(); ctx.arc(pw * 0.6, h * 0.7, 20, 0, 6.3); ctx.fill()
        ctx.restore()


def s028(ctx, t, c):
    tn = c('navi')
    panel(ctx, 40, 40, 420, 270, 22, '#1b202a', '#4a5363')
    rrect(ctx, 58, 58, 384, 234, 12); setc(ctx, '#0e1218', 1); ctx.fill()
    for k in range(7):
        seg(ctx, 58 + k * 64, 58, 58 + k * 64, 292, '#1b2130', 1, 2); seg(ctx, 58, 58 + k * 40, 442, 58 + k * 40, '#1b2130', 1, 2)
    if t < tn:
        spinner(ctx, 250, 175, 34, t, GRAY, 1, 6)
    else:
        text(ctx, 'Keine Kartendaten', 250, 185, 30, RED, appear(t, tn, 0.3), bold=True, align='center')
    chip(ctx, 250, 350, 'Kartendienste', RED, appear(t, c('kartendienste') - 0.1, 0.3), 24)
    ts = c('straßenkarten')
    foldmap(ctx, 540, 40, 520, 300, ease((t - ts + 0.2) / 1.2), appear(t, ts - 0.3, 0.3))
    text(ctx, 'Straßenkarte', 800, 380, 28, GRAY, appear(t, ts, 0.3), bold=True, align='center')
    ta = c('ausverkauft')
    ra = appear(t, ta - 0.6, 0.4)
    if ra > 0:
        panel(ctx, 40, 460, 420, 320, 14, '#232a38', '#3a4352', ra)
        text(ctx, 'Karten & Stadtpläne', 250, 510, 26, GRAY, ra, bold=True, align='center')
        for k in range(3):
            seg(ctx, 70, 590 + k * 70, 430, 590 + k * 70, '#4a5363', ra, 6)
        stamp_mark(ctx, 250, 650, 'AUSVERKAUFT', t, ta, RED, -0.15, 42)
    tat, tg = c('autoatlas'), c('gefragt')
    aa = appear(t, tat - 0.3, 0.4)
    if aa > 0:
        glow(ctx, 800, 640, 220, AMBER, 0.25 * aa)
        rrect(ctx, 680, 560, 240, 170, 10); setc(ctx, '#2a4c8a', aa); ctx.fill()
        rrect(ctx, 680, 560, 28, 170, 6); setc(ctx, '#1e3866', aa); ctx.fill()
        text(ctx, 'AUTOATLAS', 815, 640, 30, '#ffffff', aa, bold=True, align='center', spacing=2)
        text(ctx, '1998', 815, 690, 26, '#cfd6e0', aa, bold=True, align='center')
        badge(ctx, 'up', 915, 555, 0.55 * pop(t, tg - 0.1, 0.4), clamp((t - tg + 0.1) / 0.2))
        chip(ctx, 800, 780, 'plötzlich gefragt', TEAL, appear(t, tg - 0.1, 0.3), 24)


# ------------------------------------------------------------ 29 Funkamateure
def headset_op(ctx, x, y, s, a=1.0):
    bust(ctx, x, y, s, '#9aa4b2', a)
    setc(ctx, '#e8edf3', a); ctx.set_line_width(6 * s); ctx.new_path(); ctx.arc(x, y - 36 * s, 17 * s, math.pi, 2 * math.pi); ctx.stroke()
    circle(ctx, x - 17 * s, y - 34 * s, 6 * s, '#e8edf3', a); circle(ctx, x + 17 * s, y - 34 * s, 6 * s, '#e8edf3', a)


def s029(ctx, t, c):
    ta = appear(t, 0.2, 0.4)
    headset_op(ctx, 170, 330, 3.0, ta)
    rrect(ctx, 260, 250, 240, 110, 12); setc(ctx, '#2f3848', ta); ctx.fill()
    rrect(ctx, 280, 268, 120, 40, 6); setc(ctx, '#0e1218', ta); ctx.fill()
    text(ctx, '14.230', 340, 298, 26, AMBER, ta, bold=True, align='center')
    for k in range(2): circle(ctx, 440 + k * 0, 290 + k * 40, 16, '#9aa4b2', ta)
    chip(ctx, 300, 410, 'Funkamateure', AMBER, appear(t, c('funkamateure') - 0.1, 0.3), 26)
    chip(ctx, 300, 470, 'ganz ohne Netz', TEAL, appear(t, c('netz') - 0.1, 0.3), 24)
    # Städtekette
    cities = [(80, 770), (300, 720), (540, 780), (780, 710), (1010, 770)]
    ts0 = c('stadt')
    ts1 = c('stadt', 1) + 1.2
    for k, (x, y) in enumerate(cities):
        a = appear(t, c('strecken') - 0.5 + k * 0.1, 0.3)
        for j in range(3):
            setc(ctx, '#2a3140', a); ctx.rectangle(x - 45 + j * 30, y - 40 - (j % 2) * 30, 26, 60 + (j % 2) * 30); ctx.fill()
        seg(ctx, x, y - 70, x, y - 140, '#9aa4b2', a, 4)
        circle(ctx, x, y - 140, 7, AMBER, a)
    for k in range(4):
        (ax, ay), (bx, by) = cities[k], cities[k + 1]
        tk = ts0 + (ts1 - ts0) * k / 4
        p = ease((t - tk) / ((ts1 - ts0) / 4))
        if p > 0:
            mx, my = (ax + bx) / 2, min(ay, by) - 200
            setc(ctx, AMBER, 0.6); ctx.set_line_width(3); ctx.set_dash([8, 8]); ctx.new_path()
            ctx.move_to(ax, ay - 140); ctx.curve_to(mx, my, mx, my, bx, by - 140); ctx.stroke(); ctx.set_dash([])
            if p < 1:
                q = p
                qx = (1 - q) ** 3 * ax + 3 * (1 - q) ** 2 * q * mx + 3 * (1 - q) * q * q * mx + q ** 3 * bx
                qy = (1 - q) ** 3 * (ay - 140) + 3 * (1 - q) ** 2 * q * my + 3 * (1 - q) * q * q * my + q ** 3 * (by - 140)
                envelope(ctx, qx, qy, 0.35, AMBER, 1)
    tb, th = c('behörden'), c('hilfe')
    ba = appear(t, tb - 0.2, 0.4)
    if ba > 0:
        ctx.save(); ctx.translate(850, 210); ctx.rotate(0.05)
        rrect(ctx, -150, -150, 300, 280, 6); setc(ctx, '#f2f0ea', ba); ctx.fill()
        text(ctx, 'Landesamt', -120, -105, 22, '#33363c', ba, bold=True)
        text(ctx, 'Bitte um Unterstützung', -120, -65, 20, '#33363c', ba)
        for j in range(4): seg(ctx, -120, -30 + j * 26, 120, -30 + j * 26, '#b0b6c0', ba, 3)
        ctx.restore()
        stamp_mark(ctx, 880, 320, 'OFFIZIELL', t, th - 0.3, '#2a4c8a', -0.2, 34)


# ------------------------------------------------------------ 30 Lebensmittel
def bread(ctx, x, y, s, a):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s * 0.6)
    circle(ctx, 0, 0, 60, '#c98f4c', a); ctx.restore()
    for k in range(3): seg(ctx, x - 25 * s + k * 25 * s, y - 20 * s, x - 10 * s + k * 25 * s, y + 5 * s, '#8a5a28', a, 4 * s)


def bag(ctx, x, y, s, col, lab, a):
    poly(ctx, [(x - 45 * s, y - 60 * s), (x + 45 * s, y - 60 * s), (x + 55 * s, y + 60 * s), (x - 55 * s, y + 60 * s)])
    setc(ctx, col, a); ctx.fill()
    text(ctx, lab, x, y + 10 * s, 20 * s, '#2a2a2a', a, bold=True, align='center')


def can(ctx, x, y, s, a):
    rrect(ctx, x - 35 * s, y - 50 * s, 70 * s, 100 * s, 10 * s); setc(ctx, '#9aa4b2', a); ctx.fill()
    rrect(ctx, x - 35 * s, y - 20 * s, 70 * s, 40 * s, 2); setc(ctx, RED, a); ctx.fill()


def s030(ctx, t, c):
    tp = c('plänen')
    pa = appear(t, tp - 0.5, 0.4)
    if pa > 0:
        panel(ctx, 30, 30, 480, 330, 18, '#141924', '#2c3442', pa)
        text(ctx, 'Lieferplan Supermarkt', 60, 80, 26, GRAY, pa, bold=True)
        for k, d in enumerate(('Mo', 'Mi', 'Fr')):
            y = 140 + k * 75
            text(ctx, d, 70, y + 12, 34, '#e8edf3', pa, bold=True)
            icon(ctx, 'truck', 220, y, 0.35, '#e8edf3', pa * appear(t, tp + k * 0.25, 0.3), t)
            text(ctx, '06:00', 320, y + 12, 30, AMBER, pa * appear(t, tp + k * 0.25, 0.3), bold=True)
    tb = c('bauern')
    ba = appear(t, tb - 0.3, 0.4)
    if ba > 0:
        house(ctx, 640, 330, 220, 160, '#8a3b2b', '#5a2a20', ba)
        rrect(ctx, 715, 230, 70, 100, 4); setc(ctx, '#5a2a20', ba); ctx.fill()
        for k in range(6):
            x = 900 + k * 28
            seg(ctx, x, 330, x, 250 + (k % 2) * 10, '#e9c46a', ba, 5)
            circle(ctx, x, 245 + (k % 2) * 10, 9, '#e9c46a', ba)
        th = c('hof')
        sa = pop(t, th - 0.1, 0.4)
        if sa > 0:
            ctx.save(); ctx.translate(780, 100); ctx.scale(sa, sa); ctx.rotate(-0.04)
            rrect(ctx, -110, -32, 220, 64, 8); setc(ctx, '#e8edf3', clamp(sa)); ctx.fill()
            text(ctx, 'HOFLADEN', 0, 12, 32, '#2a4c2a', clamp(sa), bold=True, align='center', spacing=3)
            ctx.restore()
    tf = c('freiwillige')
    fa = appear(t, tf - 0.3, 0.4)
    if fa > 0:
        for k in range(4): bust(ctx, 200 + k * 230, 620, 1.3, '#9aa4b2', fa)
        rrect(ctx, 60, 620, 980, 40, 8); setc(ctx, '#5a3e2b', fa); ctx.fill()
        seg(ctx, 100, 660, 100, 780, '#5a3e2b', fa, 12); seg(ctx, 1000, 660, 1000, 780, '#5a3e2b', fa, 12)
        chip(ctx, 550, 470, 'Ausgabestelle', GRAY, fa, 24)
    for k, key in enumerate(('brot', 'nudeln', 'reis', 'konserven')):
        x = 200 + k * 230
        p = pop(t, c(key) - 0.1, 0.45)
        if p <= 0: continue
        if key == 'brot': bread(ctx, x, 585, p, clamp(p))
        elif key == 'nudeln': bag(ctx, x, 560, 0.6 * p, '#f4d58d', 'Nudeln', clamp(p))
        elif key == 'reis': bag(ctx, x, 560, 0.6 * p, '#e8edf3', 'Reis', clamp(p))
        else: can(ctx, x - 25, 575, 0.6 * p, clamp(p)); can(ctx, x + 25, 575, 0.6 * p, clamp(p))


# ------------------------------------------------------------ 31 Schulen
def s031(ctx, t, c):
    ba = appear(t, 0.1, 0.4)
    panel(ctx, 140, 40, 820, 400, 14, '#1f3a2e', '#6b4f33', ba, 14)
    tk = c('kreide')
    lines = ['Mathe:  3/4 + 1/8 = 7/8', 'Deutsch: Brief an Oma', 'Erdkunde: Karte lesen']
    for k, ln in enumerate(lines):
        p = clamp((t - tk - k * 0.9) / 0.9)
        text(ctx, typed(ln, p), 190, 140 + k * 90, 46, '#e8edf3', 0.85, bold=False)
    rrect(ctx, 760, 420, 80, 14, 4); setc(ctx, '#e8edf3', ba); ctx.fill()
    tl, tt = c('lernplattformen'), c('tablets')
    for k, (lab, tk_) in enumerate((('Lernplattform', tl), ('Tablet', tt))):
        x = 180 + k * 260
        a = appear(t, tk_ - 0.2, 0.3) * (1 - 0.6 * appear(t, tk + 0.5, 0.5))
        if k == 1: icon(ctx, 'phone', x, 560, 0.55, '#9aa4b2', a, t)
        else: icon(ctx, 'cloud', x, 560, 0.55, '#9aa4b2', a, t)
        text(ctx, lab, x, 650, 24, GRAY, a, bold=True, align='center')
        badge(ctx, 'x', x + 60, 510, 0.45 * pop(t, tk_ + 0.3, 0.4), clamp((t - tk_ - 0.3) / 0.2) * (a > 0.1))
    tsb = c('schulbücher')
    for k in range(5):
        p = ease((t - tsb + 0.3 - k * 0.15) / 0.5)
        if p > 0:
            col = ('#e76f51', '#2a9d8f', '#e9c46a', '#6d8ed4', '#c77dff')[k]
            rrect(ctx, 760 + (1 - p) * 300, 740 - k * 40, 260, 36, 4); setc(ctx, col, p); ctx.fill()
            rrect(ctx, 760 + (1 - p) * 300, 740 - k * 40, 18, 36, 2); setc(ctx, '#ffffff', 0.3 * p); ctx.fill()
    chip(ctx, 890, 520, 'alte Schulbücher', TEAL, appear(t, tsb, 0.3), 24)
    for k in range(4):
        bust(ctx, 120 + k * 150, 790, 1.0, '#6b7585', appear(t, 0.3 + k * 0.1, 0.3))


# ------------------------------------------------------------ 32 Sicherheit
def cctv(ctx, x, y, s, a):
    seg(ctx, x, y, x, y - 60 * s, '#6b7585', a, 6)
    ctx.save(); ctx.translate(x, y - 60 * s); ctx.rotate(0.3)
    rrect(ctx, -10 * s, -25 * s, 110 * s, 50 * s, 10 * s); setc(ctx, '#9aa4b2', a); ctx.fill()
    circle(ctx, 100 * s, 0, 14 * s, '#2a3140', a)
    ctx.restore()


def s032(ctx, t, c):
    tf = c('funken')
    fa = appear(t, tf - 0.4, 0.4)
    if fa > 0:
        from k2 import walkie
        walkie(ctx, 150, 220, fa)
        wa = 0.9 * fa
        ctx.new_path()
        for j in range(60):
            x = 240 + j * 5
            y = 180 + math.sin(j * 0.35 + t * 6) * 30
            (ctx.move_to if j == 0 else ctx.line_to)(x, y)
        setc(ctx, TEAL, wa); ctx.set_line_width(4); ctx.stroke()
        chip(ctx, 390, 270, 'analog wie früher', TEAL, appear(t, c('früher') - 0.2, 0.3), 24)
    tk = c('kameras')
    ka = appear(t, c('daten') - 0.3, 0.4)
    if ka > 0:
        cctv(ctx, 760, 220, 1.3, ka)
        chip(ctx, 660, 270, 'Daten', RED, ka, 24)
        badge(ctx, 'x', 900, 110, 0.5 * pop(t, tk, 0.4), clamp((t - tk) / 0.2))
        badge(ctx, 'x', 720, 240, 0.4 * pop(t, c('daten'), 0.4), clamp((t - c('daten')) / 0.2))
    # Viertel mit Streife
    ts, tn = c('streifen'), c('nachtwachen')
    ga = appear(t, c('präsenz') - 0.5, 0.4)
    if ga > 0:
        for r_ in range(2):
            for k in range(4):
                rrect(ctx, 80 + k * 245, 380 + r_ * 210, 190, 150, 10); setc(ctx, '#1b2130', ga); ctx.fill()
                for j in range(3):
                    setc(ctx, '#ffcf66', 0.35 * ga); ctx.rectangle(100 + k * 245 + j * 55, 410 + r_ * 210, 30, 26); ctx.fill()
        path = [(50, 555), (1060, 555), (1060, 765), (50, 765)]
        L = 2 * (1010 + 210)
        if t > ts - 0.3:
            d = ((t - ts + 0.3) * 260) % L
            if d < 1010: x, y, ang = 50 + d, 555, 0
            elif d < 1220: x, y, ang = 1060, 555 + d - 1010, math.pi / 2
            elif d < 2230: x, y, ang = 1060 - (d - 1220), 765, math.pi
            else: x, y, ang = 50, 765 - (d - 2230), -math.pi / 2
            glow(ctx, x, y, 70, '#4da3ff' if int(t * 4) % 2 else RED, 0.5 * ga)
            ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
            rrect(ctx, -45, -24, 90, 48, 12); setc(ctx, '#e8edf3', ga); ctx.fill()
            rrect(ctx, -12, -24, 24, 48, 2); setc(ctx, '#2a4c8a', ga); ctx.fill()
            ctx.restore()
        na = appear(t, tn - 0.2, 0.4)
        if na > 0:
            for (x, y, an) in ((290, 545, -0.6), (780, 775, -2.4)):
                bust(ctx, x, y, 0.9, '#e8edf3', na)
                setc(ctx, '#ffe2a0', 0.25 * na); ctx.new_path(); ctx.move_to(x + 15, y - 25)
                ctx.arc(x + 15, y - 25, 170, an - 0.25, an + 0.25); ctx.close_path(); ctx.fill()
            chip(ctx, 550, 470, 'Nachtwache', AMBER, na, 24)


# ------------------------------------------------------------ 33 Börsen
_r = R(33)
STOCK = [100]
for _ in range(40): STOCK.append(max(40, STOCK[-1] + _r.uniform(-6, 5.5)))


def snowflake(ctx, x, y, r, a):
    for k in range(3):
        an = k * math.pi / 3
        seg(ctx, x - math.cos(an) * r, y - math.sin(an) * r, x + math.cos(an) * r, y + math.sin(an) * r, '#bfe3ff', a, 3)


def s033(ctx, t, c):
    tg = c('geschlossen')
    x0, x1, y0, y1 = 60, 680, 80, 420
    ca = appear(t, 0.1, 0.4)
    panel(ctx, 30, 30, 680, 440, 18, '#141924', '#2c3442', ca)
    prog = clamp(t / max(1, tg)) if t < tg else 1
    n = int(len(STOCK) * prog)
    ymin, ymax = min(STOCK) - 8, max(STOCK) + 8
    ctx.new_path()
    for k in range(max(2, n)):
        x = lerp(x0, x1, k / (len(STOCK) - 1)); y = lerp(y1, y0, (STOCK[k] - ymin) / (ymax - ymin))
        (ctx.move_to if k == 0 else ctx.line_to)(x, y)
    setc(ctx, '#9aa4b2' if t > tg else TEAL, ca); ctx.set_line_width(4); ctx.stroke()
    if t > tg:
        p = pop(t, tg, 0.45)
        ctx.save(); ctx.translate(370, 250); ctx.scale(p, p); ctx.rotate(-0.06)
        rrect(ctx, -270, -45, 540, 90, 12); setc(ctx, RED, clamp(p)); ctx.fill()
        text(ctx, 'HANDEL AUSGESETZT', 0, 15, 40, '#ffffff', clamp(p), bold=True, align='center', spacing=3)
        ctx.restore()
    for k, (lab, key) in enumerate((('KAUFEN', 'kaufen'), ('VERKAUFEN', 'verkaufen'))):
        x = 800 + 0 * k; y = 120 + k * 130
        a = appear(t, c(key) - 0.3, 0.3)
        panel(ctx, x - 20, y - 50, 280, 100, 18, '#1b2130', '#3a4352', a)
        text(ctx, lab, x + 120, y + 14, 34, '#6b7585', a, bold=True, align='center')
        badge(ctx, 'x', x + 250, y - 45, 0.45 * pop(t, c(key) + 0.1, 0.4), clamp((t - c(key) - 0.1) / 0.2))
    te = c('eingefroren')
    ea = appear(t, c('ersparnisse') - 0.3, 0.4)
    if ea > 0:
        panel(ctx, 60, 540, 300, 230, 20, '#2a3140', '#4a5363', ea)
        circle(ctx, 210, 655, 60, '#1b2130', ea); circle(ctx, 210, 655, 10, '#9aa4b2', ea)
        for k in range(6):
            an = k * math.pi / 3 + t * 0.2 * (t < te)
            seg(ctx, 210, 655, 210 + math.cos(an) * 50, 655 + math.sin(an) * 50, '#9aa4b2', ea, 4)
        text(ctx, 'Ersparnisse', 210, 800, 26, GRAY, ea, bold=True, align='center')
        fa = appear(t, te - 0.1, 0.6)
        if fa > 0:
            rrect(ctx, 50, 530, 320, 250, 22); setc(ctx, '#9fd3ff', 0.25 * fa); ctx.fill()
            rr = R(3)
            for k in range(10): snowflake(ctx, rr.uniform(70, 350), rr.uniform(545, 765), rr.uniform(8, 16), fa)
        chip(ctx, 210, 500, 'eingefroren', '#9fd3ff', fa, 26)
    tw = c('wert')
    wa = appear(t, c('unternehmen') - 0.2, 0.4)
    if wa > 0:
        icon(ctx, 'house', 590, 650, 0.8, '#9aa4b2', wa, t)
        ctx.save(); ctx.translate(850, 650); ctx.rotate(-0.1)
        poly(ctx, [(-120, -55), (130, -55), (170, 0), (130, 55), (-120, 55)]); setc(ctx, '#e9c46a', wa); ctx.fill()
        circle(ctx, 140, 0, 10, '#2a1d05', wa)
        text(ctx, 'Wert: ???' if t > tw else 'Wert:', 0, 14, 40, '#2a1d05', wa, bold=True, align='center')
        ctx.restore()


ANIM = {25: s025, 26: s026, 27: s027, 28: s028, 29: s029, 30: s030, 31: s031, 32: s032, 33: s033}
