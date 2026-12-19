"""Kapitel 4: Die ersten Monate (Abschnitte 35–43). Bühne 1100×820."""
from qhelp import *
from k1 import R, globe, banknote
from k2 import bank
from k3 import cardbox, envelope, paper as _p  # noqa: F401

FIKTIV = '(fiktiv)'


# ------------------------------------------------------------ 35 Wirtschaft stürzt ab
GDP = [100, 101, 100.5, 99, 92, 81, 72, 66, 63, 61.5, 61]


def s035(ctx, t, c):
    tz = c('ausmaß')
    ca = appear(t, tz - 0.6, 0.4)
    prog = ease((t - tz + 0.3) / 3.2)
    linechart(ctx, 60, 110, 660, 400, GDP, prog, RED, f'Wirtschaftsleistung {FIKTIV}', 'Monat 0', 'Monat 3', 115, ca)
    tg = c('generationen')
    ga = pop(t, tg - 0.3, 0.45)
    if ga > 0:
        ctx.save(); ctx.translate(360, 350); ctx.scale(ga, ga)
        chip(ctx, 0, 0, 'tiefster Einbruch seit Generationen', AMBER, clamp(ga), 24)
        ctx.restore()
    tv = c('verschwinden')
    for k, (lab, key) in enumerate((('Onlinehandel', 'onlinehandel'), ('Plattformen', 'plattformen'), ('IT-Dienstleister', 'itdienst'))):
        y = 140 + k * 95
        a = appear(t, c(key) - 0.2, 0.3)
        q = ease((t - tv - k * 0.18) / 0.7)
        if a <= 0 or q >= 1: continue
        ctx.save(); ctx.translate(890, y + q * 40)
        panel(ctx, -160, -36, 320, 72, 16, PANEL, LINE, a * (1 - q))
        text(ctx, lab, 0, 11, 30, '#e8edf3', a * (1 - q), bold=True, align='center')
        ctx.restore()
    tv2 = appear(t, tv + 0.6, 0.4)
    text(ctx, 'über Nacht verschwunden', 890, 260, 28, RED, tv2, bold=True, align='center')
    tm, ta = c('millionen'), c('arbeit')
    rows, cols = 3, 14
    for r_ in range(rows):
        for k in range(cols):
            idx = r_ * cols + k
            a = appear(t, tm - 0.3 + idx * 0.012, 0.3)
            lost = (idx * 7) % 10 < 4
            col = '#6b7585'
            if lost and t > ta:
                f = ease((t - ta - (idx % 9) * 0.05) / 0.4)
                col = RED if f > 0.5 else col
            bust(ctx, 80 + k * 72, 560 + r_ * 80, 0.85, col, a)
    lab_a = appear(t, ta + 0.3, 0.4)
    text(ctx, 'Millionen verlieren ihre Arbeit', 550, 800, 30, RED, lab_a, bold=True, align='center')


# ------------------------------------------------------------ 36 Wer jetzt verliert
LOSERS = [('Softwarefirmen', -85, 'softwarefirmen'), ('Onlinehändler', -90, 'onlinehändler'),
          ('Callcenter', -80, 'callcenter'), ('Werbeagenturen', -60, 'werbeagenturen'),
          ('Streamingdienste', -95, 'streamingdienste')]


def s036(ctx, t, c):
    times = [c(k) for _, _, k in LOSERS]
    hbars(ctx, 40, 110, [(l, v) for l, v, _ in LOSERS], times, t, RED, f'Beschäftigung {FIKTIV}', 340, 520, 96)
    te, tn = c('existiert'), c('neues')
    ea = appear(t, te - 0.2, 0.3)
    if ea > 0:
        panel(ctx, 40, 620, 470, 160, 20, PANEL, LINE, ea)
        text(ctx, 'Geschäftsmodell', 275, 690, 32, '#e8edf3', ea, bold=True, align='center')
        text(ctx, 'digital', 275, 735, 28, GRAY, ea, bold=True, align='center')
        strike(ctx, 70, 760, 480, 640, ease((t - te - 0.1) / 0.35), RED, ea, 8)
    na = appear(t, tn - 0.5, 0.4)
    if na > 0:
        arrow(ctx, 560, 700, 680, 700, GRAY, na, 6, ease((t - tn + 0.5) / 0.5))
        bust(ctx, 800, 770, 2.0, '#9aa4b2', na)
        badge(ctx, '?', 860, 615, 0.6 * pop(t, tn, 0.4), clamp((t - tn) / 0.2))
        chip(ctx, 960, 700, 'etwas Neues', AMBER, appear(t, tn + 0.2, 0.3), 26)


# ------------------------------------------------------------ 37 Wer gebraucht wird
WINNERS = [('Handwerker', 70, 'handwerker', 'wrench'), ('Landwirte', 60, 'landwirte', 'wheat'),
           ('Buchhalter', 45, 'buchhalter', 'notebook'), ('Funker', 65, 'funker', 'radio'),
           ('Fahrer', 55, 'fahrer', 'truck'), ('Lehrkräfte', 40, 'lehrkräfte', 'book')]


def s037(ctx, t, c):
    times = [c(k) for _, _, k, _ in WINNERS]
    th, tan = c('händen'), c('analoge')
    chip(ctx, 260, 40, 'mit den Händen', TEAL, appear(t, th - 0.1, 0.3), 26)
    chip(ctx, 600, 40, 'analoge Abläufe', TEAL, appear(t, tan - 0.1, 0.3), 26)
    hbars(ctx, 120, 175, [(l, v) for l, v, _, _ in WINNERS], times, t, TEAL, f'Nachfrage {FIKTIV}', 300, 560, 100)
    for k, (_, _, _, ic) in enumerate(WINNERS):
        icon(ctx, ic, 60, 175 + k * 100 + 26, 0.38 * pop(t, times[k] - 0.2, 0.4), '#e8edf3', appear(t, times[k] - 0.2, 0.3), t)
    tp = c('papierakten')
    pa = appear(t, tp - 0.2, 0.3)
    if pa > 0:
        for k in range(3): paper(ctx, 1000 + k * 8, 380 - k * 8, 80, 100, pa, 0.05 * k)
        text(ctx, 'Papierakten', 1010, 460, 22, GRAY, pa, bold=True, align='center')


# ------------------------------------------------------------ 38 Ältere als Lehrmeister
def slide_rule(ctx, x, y, s, a):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.15)
    rrect(ctx, -110, -26, 220, 52, 4); setc(ctx, '#f2ecd9', a); ctx.fill()
    rrect(ctx, -110, -8, 220, 16, 2); setc(ctx, '#d8cfb4', a); ctx.fill()
    for k in range(23):
        hh = 10 if k % 5 == 0 else 5
        seg(ctx, -100 + k * 9, -26, -100 + k * 9, -26 + hh, '#33363c', a, 2, cairo.LINE_CAP_BUTT)
        seg(ctx, -100 + k * 9, 26, -100 + k * 9, 26 - hh, '#33363c', a, 2, cairo.LINE_CAP_BUTT)
    rrect(ctx, -12, -34, 24, 68, 3); setc(ctx, '#9fd3ff', 0.4 * a); ctx.fill()
    ctx.restore()


def phonebook(ctx, x, y, s, a):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -70, -50, 140, 100, 6); setc(ctx, '#e9c46a', a); ctx.fill()
    rrect(ctx, -70, 30, 140, 20, 4); setc(ctx, '#f2ecd9', a); ctx.fill()
    for k in range(5): seg(ctx, -62, 34 + k * 3.2, 62, 34 + k * 3.2, '#c9b98a', a, 1, cairo.LINE_CAP_BUTT)
    text(ctx, 'TELEFON', 0, -8, 22, '#2a1d05', a, bold=True, align='center', spacing=2)
    text(ctx, 'BUCH', 0, 18, 22, '#2a1d05', a, bold=True, align='center', spacing=2)
    ctx.restore()


def elder(ctx, x, y, s, a):
    bust(ctx, x, y, s, '#9aa4b2', a)
    hy = y - 47 * s
    setc(ctx, '#e8edf3', a); ctx.set_line_width(7 * s); ctx.new_path(); ctx.arc(x, hy - 3 * s, 17 * s, math.pi * 1.05, math.pi * 1.95); ctx.stroke()
    setc(ctx, '#33363c', a); ctx.set_line_width(2.2 * s)
    for sx in (-1, 1):
        ctx.new_path(); ctx.arc(x + sx * 7 * s, hy + 3 * s, 5 * s, 0, 2 * math.pi); ctx.stroke()
    seg(ctx, x - 2 * s, hy + 3 * s, x + 2 * s, hy + 3 * s, '#33363c', a, 2 * s)


COURSES = [('Buchführung', 'buchführung'), ('Kartenlesen', 'kartenlesen'), ('Briefeschreiben', 'briefeschreiben')]


def s038(ctx, t, c):
    tg = c('generation')
    ea = appear(t, tg - 0.3, 0.4)
    elder(ctx, 190, 480, 3.2, ea)
    tb = c('belächelt')
    if t > tb:
        sm = appear(t, tb, 0.3) * (1 - appear(t, tb + 1.6, 0.4))
        bubble(ctx, 280, 120, 170, 70, GRAY, sm, 'left')
        text(ctx, '„Opa…“', 365, 165, 28, GRAY, sm, bold=True, align='center')
    t9 = c('neunzehnhundertneunzig')
    chip(ctx, 190, 560, 'Berufserfahrung vor 1990', AMBER, appear(t, t9, 0.3), 24)
    for k, (key, lab) in enumerate((('karteikarten', 'Karteikarten'), ('rechenschieber', 'Rechenschieber'), ('telefonbücher', 'Telefonbücher'))):
        x = 520 + k * 210
        tk = c(key)
        p = pop(t, tk - 0.15, 0.45)
        if p <= 0: continue
        if k == 0: cardbox(ctx, x, 160, 0.7 * p, clamp(p))
        elif k == 1: slide_rule(ctx, x, 150, 0.85 * p, clamp(p))
        else: phonebook(ctx, x, 150, 0.95 * p, clamp(p))
        text(ctx, lab, x, 260, 24, GRAY, clamp(p), bold=True, align='center')
    tr = c('rentnerinnen')
    ba = appear(t, tr - 0.3, 0.4)
    if ba > 0:
        panel(ctx, 420, 330, 640, 340, 14, '#1f3a2e', '#6b4f33', ba, 12)
        text(ctx, 'KURSE', 740, 390, 32, '#e8edf3', ba, bold=True, align='center', spacing=6)
        for k, (lab, key) in enumerate(COURSES):
            tk = c(key)
            a = appear(t, tk - 0.15, 0.3)
            y = 460 + k * 70
            text(ctx, typed(lab, clamp((t - tk + 0.15) / 0.6)), 500, y, 38, '#e8edf3', a * ba)
            if t > tk + 0.5:
                setc(ctx, AMBER, ba * appear(t, tk + 0.5, 0.3)); ctx.set_line_width(5); ctx.new_path()
                ctx.move_to(960, y - 14); ctx.line_to(975, y); ctx.line_to(1005, y - 32); ctx.stroke()
        for k in range(5):
            bust(ctx, 480 + k * 130, 790, 1.15, '#6b7585', appear(t, tr + k * 0.12, 0.3))


# ------------------------------------------------------------ 39 Comeback der Zeitung
CIRC = [30, 29, 28, 27, 27, 26, 42, 61, 74, 82, 86]


def newspaper(ctx, x, y, s, a, rot=0.0, title='TAGESBLATT'):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -180, -220, 360, 440, 4); setc(ctx, '#efe9dc', a); ctx.fill()
    text(ctx, title, 0, -160, 44, '#1d1f24', a, bold=True, align='center', spacing=2)
    seg(ctx, -150, -140, 150, -140, '#1d1f24', a, 3, cairo.LINE_CAP_BUTT)
    text(ctx, 'Lokalausgabe · ' + FIKTIV, 0, -112, 18, '#555555', a, align='center')
    text(ctx, 'Hilfe kommt', -150, -60, 34, '#1d1f24', a, bold=True)
    text(ctx, 'per Funk', -150, -22, 34, '#1d1f24', a, bold=True)
    rrect(ctx, -150, 0, 140, 110, 2); setc(ctx, '#c7bfae', a); ctx.fill()
    for k in range(7):
        seg(ctx, 10, 8 + k * 16, 150, 8 + k * 16, '#9a9488', a, 3, cairo.LINE_CAP_BUTT)
    for k in range(5):
        seg(ctx, -150, 135 + k * 16, 150, 135 + k * 16, '#9a9488', a, 3, cairo.LINE_CAP_BUTT)
    ctx.restore()


def s039(ctx, t, c):
    tz = c('zeitung')
    p = pop(t, tz - 0.4, 0.6)
    if p > 0:
        ang = (1 - clamp(p)) * 3.0 - 0.06
        newspaper(ctx, 230, 260, 0.85 * p, clamp(p), ang)
    tc = c('comeback')
    badge(ctx, 'up', 370, 70, 0.6 * pop(t, tc, 0.4), clamp((t - tc) / 0.2))
    tau = c('auflagen')
    ca = appear(t, tau - 0.4, 0.4)
    linechart(ctx, 520, 110, 1060, 380, CIRC, ease((t - tau + 0.2) / 2.2), TEAL, f'Auflage {FIKTIV}', 'vorher', 'Monat 5', 100, ca, 5)
    ts, tl = c('sieben'), c('leer')
    ka = appear(t, ts - 0.6, 0.4)
    if ka > 0:
        panel(ctx, 40, 500, 470, 290, 14, '#232a38', '#3a4352', ka)
        poly(ctx, [(30, 500), (520, 500), (490, 455), (60, 455)]); setc(ctx, '#b84a3a', ka); ctx.fill()
        text(ctx, 'KIOSK', 275, 492, 30, '#ffffff', ka, bold=True, align='center', spacing=6)
        for k in range(3):
            seg(ctx, 70, 600 + k * 70, 330, 600 + k * 70, '#4a5363', ka, 6)
            for j in range(5):
                q = clamp((t - ts - 0.3 - (k * 5 + j) * 0.05) / 0.2)
                if q < 1: paper(ctx, 95 + j * 52, 575 + k * 70, 40, 46, ka * (1 - q), 0, '#efe9dc')
        clock(ctx, 430, 600, 55, 7 + 0.0 * t, '#e8edf3', ka)
        text(ctx, '7:00', 430, 700, 30, AMBER, ka, bold=True, align='center')
        stamp_mark(ctx, 195, 670, 'LEER GEKAUFT', t, tl, RED, -0.14, 38)
    tlo = c('lokale')
    for k, lab in enumerate(('Kreisblatt', 'Stadtbote', 'Dorfanzeiger')):
        a = pop(t, tlo + k * 0.2, 0.45)
        if a <= 0: continue
        ctx.save(); ctx.translate(820, 520 + k * 95); ctx.scale(a, a)
        chip(ctx, 0, 0, lab, AMBER, clamp(a), 28)
        ctx.restore()
    tb = c('blütezeit')
    text(ctx, 'Blütezeit der Lokalblätter', 820, 800, 28, TEAL, appear(t, tb - 0.1, 0.4), bold=True, align='center')


# ------------------------------------------------------------ 40 Welthandel schrumpft
ROUTES = [((-0.2, -0.95), (0.55, 0.25)), ((0.15, -0.6), (-0.5, 0.55)), ((-0.65, 0.1), (0.7, -0.35)),
          ((0.4, -0.75), (0.1, 0.75)), ((-0.75, -0.45), (0.35, 0.6))]


def s040(ctx, t, c):
    gx, gy, r = 290, 330, 240
    ga = appear(t, 0.1, 0.5)
    globe(ctx, gx, gy, r, t * 0.15, '#9aa4b2', ga)
    tb = c('brechen')
    for k, ((ax, ay), (bx, by)) in enumerate(ROUTES):
        x1, y1, x2, y2 = gx + ax * r, gy + ay * r, gx + bx * r, gy + by * r
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = mx - gx, my - gy
        d = math.hypot(dx, dy) or 1
        cx_, cy_ = mx + dx / d * 150, my + dy / d * 150
        brk = ease((t - tb - k * 0.2) / 0.5)
        a = ga * appear(t, 0.4 + k * 0.15, 0.4)
        col = RED if brk > 0 else TEAL
        n = 40
        pts = []
        for j in range(n + 1):
            q = j / n
            pts.append(((1 - q) ** 2 * x1 + 2 * (1 - q) * q * cx_ + q * q * x2, (1 - q) ** 2 * y1 + 2 * (1 - q) * q * cy_ + q * q * y2))
        gap = 0.08 + 0.2 * brk
        for j in range(n):
            q = j / n
            if brk > 0 and abs(q - 0.5) < gap: continue
            seg(ctx, *pts[j], *pts[j + 1], col, a * (1 - 0.5 * brk), 4)
        circle(ctx, x1, y1, 8, col, a); circle(ctx, x2, y2, 8, col, a)
        if brk <= 0:
            q = (t * 0.35 + k * 0.23) % 1
            j = int(q * n)
            circle(ctx, *pts[j], 7, '#e8edf3', a)
        else:
            badge(ctx, 'x', pts[n // 2][0] - 18, pts[n // 2][1] - 18, 0.4 * pop(t, tb + k * 0.2, 0.4), a)
    for k, (lab, key) in enumerate((('Bestellungen', 'bestellungen'), ('Zahlungen', 'zahlungen'), ('Zollabwicklung', 'zollabwicklung'))):
        y = 110 + k * 100
        tk = c(key)
        a = appear(t, tk - 0.2, 0.3)
        panel(ctx, 640, y - 40, 400, 80, 18, PANEL, LINE, a)
        icon(ctx, 'cloud', 690, y, 0.32, '#9aa4b2', a, t)
        text(ctx, lab, 740, y + 11, 30, '#e8edf3', a, bold=True)
        tn = c('netz')
        badge(ctx, 'x', 1010, y - 38, 0.42 * pop(t, tn + k * 0.15, 0.4), clamp((t - tn - k * 0.15) / 0.2))
    text(ctx, 'lief alles übers Netz', 840, 450, 26, RED, appear(t, c('netz') + 0.4, 0.3), bold=True, align='center')
    tm, te, tt = c('medikamenten'), c('elektronik'), c('teile')
    for k, (lab, tk) in enumerate((('Medikamente', tm), ('Elektronik', te))):
        cx_ = 220 + k * 520
        a = appear(t, tk - 0.3, 0.4)
        if a <= 0: continue
        panel(ctx, cx_ - 180, 610, 360, 190, 20, PANEL, LINE, a)
        if k == 0:
            ctx.save(); ctx.translate(cx_, 680); ctx.rotate(-0.6)
            rrect(ctx, -50, -20, 100, 40, 20); setc(ctx, '#e8edf3', a); ctx.fill()
            rrect(ctx, 0, -20, 50, 40, 20); setc(ctx, RED, a); ctx.fill(); ctx.rectangle(0, -20, 20, 40); ctx.fill()
            ctx.restore()
        else:
            icon(ctx, 'chip', cx_, 680, 0.55, '#e8edf3', a, t)
        text(ctx, lab, cx_, 775, 28, '#e8edf3', a, bold=True, align='center')
        # Teile aus aller Welt
        for j, (dx, dy) in enumerate(((-230, -70), (-200, 120), (200, -80), (230, 100))):
            q = clamp((t - tt - j * 0.12) / 1.0)
            if t < tt - 0.5: continue
            sx, sy = cx_ + dx, 690 + dy * 0.6
            fade = appear(t, tt - 0.5, 0.3)
            arrow(ctx, sx, sy, lerp(sx, cx_ + dx * 0.45, 1), lerp(sy, 690 + dy * 0.25, 1), AMBER, fade * a * 0.8, 4, ease(q), 12)


# ------------------------------------------------------------ 41 Ersatzteile werden Gold
def chain(ctx, x0, x1, y, n, t, tbreak, a):
    step = (x1 - x0) / n
    brk = ease((t - tbreak) / 0.8)
    mid = n // 2
    for k in range(n):
        side = -1 if k < mid else 1
        dx = side * brk * 60
        dy = brk * 40 * abs(k - mid + 0.5) / n * 2
        rot = side * brk * 0.15
        x = x0 + step * (k + 0.5) + dx
        ctx.save(); ctx.translate(x, y + dy); ctx.rotate(rot)
        w, h = step * 1.15, 54 if k % 2 == 0 else 34
        rrect(ctx, -w / 2, -h / 2, w, h, h / 2)
        setc(ctx, '#e9c46a' if brk <= 0 else '#b8a46a', a); ctx.set_line_width(10); ctx.stroke()
        ctx.restore()
    if brk > 0:
        glow(ctx, x0 + step * mid, y, 70, RED, 0.6 * a * (1 - brk * 0.5))


def s041(ctx, t, c):
    tg = c('gebaut')
    for k, (ic, key) in enumerate((('chip', 'chips'), ('phone', 'smartphones'), ('laptop', 'computer'))):
        x = 180 + k * 220
        tk = c(key)
        a = appear(t, tk - 0.2, 0.3)
        icon(ctx, ic, x, 100, 0.6, '#e8edf3', a, t)
        badge(ctx, 'down', x + 55, 40, 0.45 * pop(t, tg + k * 0.1, 0.4), clamp((t - tg - k * 0.1) / 0.2))
    text(ctx, 'Produktion', 400, 200, 26, GRAY, appear(t, tg, 0.3), bold=True, align='center')
    tw, tr = c('welt'), c('gerissen')
    wa = appear(t, tw - 0.4, 0.4)
    if wa > 0:
        for k, lab in enumerate(('Rohstoffe', 'Chips', 'Montage', 'Versand')):
            x = 110 + k * 290
            text(ctx, lab, x, 450, 24, GRAY, wa, bold=True, align='center')
        chain(ctx, 60, 1040, 350, 13, t, tr, wa)
        stamp_mark(ctx, 550, 268, 'KETTE GERISSEN', t, tr + 0.3, RED, -0.08, 34)
    ts = c('schatz')
    sa = appear(t, ts - 0.4, 0.4)
    if sa > 0:
        glow(ctx, 270, 620, 200, AMBER, 0.35 * sa)
        poly(ctx, [(170, 790), (370, 790), (340, 730), (200, 730)]); setc(ctx, '#3a4352', sa); ctx.fill()
        icon(ctx, 'phone', 270, 640, 0.9 * (0.9 + 0.1 * pop(t, ts, 0.5)), '#ffe2a0', sa, t)
        for k in range(4):
            an = t * 1.3 + k * 1.57
            x, y = 270 + math.cos(an) * 120, 620 + math.sin(an) * 80
            s_ = 6 + 4 * math.sin(t * 5 + k)
            seg(ctx, x - s_, y, x + s_, y, '#ffe2a0', sa, 3); seg(ctx, x, y - s_, x, y + s_, '#ffe2a0', sa, 3)
        chip(ctx, 270, 500, 'ein Schatz', AMBER, appear(t, ts, 0.3), 26)
    tw2, trep = c('wegwerfen') if False else c('wirft'), c('reparieren')
    ra = appear(t, tw2 - 0.3, 0.4)
    if ra > 0:
        # Mülleimer durchgestrichen
        poly(ctx, [(560, 620), (660, 620), (650, 760), (570, 760)]); setc(ctx, '#4a5363', ra); ctx.fill()
        rrect(ctx, 550, 600, 120, 18, 4); setc(ctx, '#6b7585', ra); ctx.fill()
        strike(ctx, 540, 780, 680, 590, ease((t - tw2 - 0.4) / 0.3), RED, ra, 8)
        arrow(ctx, 700, 690, 790, 690, GRAY, appear(t, trep - 0.4, 0.3), 6)
        rp = appear(t, trep - 0.2, 0.3)
        icon(ctx, 'phone', 900, 690, 0.65, '#e8edf3', rp, t)
        ctx.save(); ctx.translate(960, 650); ctx.rotate(math.sin(t * 5) * 0.4 * rp)
        icon(ctx, 'wrench', 0, 0, 0.45, AMBER, rp, t)
        ctx.restore()
        chip(ctx, 900, 800, 'reparieren', TEAL, rp, 26)


# ------------------------------------------------------------ 42 Geld auf Papier
def s042(ctx, t, c):
    tk = c('konto')
    ka = appear(t, tk - 0.3, 0.4)
    if ka > 0:
        panel(ctx, 40, 40, 500, 250, 22, PANEL, LINE, ka)
        text(ctx, 'Kontostand', 80, 100, 28, GRAY, ka, bold=True)
        text(ctx, '4.250,00 €', 80, 175, 64, '#e8edf3', ka, bold=True)
        tv = c('verschwunden')
        badge(ctx, 'ok', 470, 50, 0.55 * pop(t, tv, 0.4), clamp((t - tv) / 0.2))
        text(ctx, 'noch da', 80, 245, 30, TEAL, appear(t, tv, 0.3), bold=True)
    tr = c('rechnern')
    ra = appear(t, tr - 0.3, 0.4)
    if ra > 0:
        ctx.set_dash([8, 8]); seg(ctx, 560, 165, 720, 165, GRAY, ra, 4); ctx.set_dash([])
        icon(ctx, 'server', 830, 165, 0.8, '#9aa4b2', ra, t)
        text(ctx, 'Rechner der Bank', 830, 290, 24, GRAY, ra, bold=True, align='center')
    to, tt = c('überweisung'), c('tage')
    oa = appear(t, to - 0.3, 0.4)
    if oa > 0:
        bank(ctx, 120, 400, oa, 0.5)
        bank(ctx, 980, 400, oa, 0.5)
        seg(ctx, 220, 480, 880, 480, '#3a4352', oa, 6)
        p = clamp((t - to) / 3.5)
        x = lerp(220, 880, p)
        envelope(ctx, x, 440, 0.5, AMBER, oa)
        for k, lab in enumerate(('Tag 1', 'Tag 2', 'Tag 3')):
            xx = lerp(220, 880, (k + 1) / 4)
            circle(ctx, xx, 480, 10, AMBER if p > (k + 1) / 4 else '#3a4352', oa)
            text(ctx, lab, xx, 530, 24, GRAY, oa * appear(t, tt - 0.2 + k * 0.4, 0.3), bold=True, align='center')
    ts, tu = c('schecks'), c('überweisungsträger')
    sa = pop(t, ts - 0.1, 0.5)
    if sa > 0:
        ctx.save(); ctx.translate(290, 680); ctx.rotate(-0.06); ctx.scale(sa, sa)
        rrect(ctx, -230, -90, 460, 180, 6); setc(ctx, '#dfeadf', clamp(sa)); ctx.fill()
        text(ctx, 'SCHECK', -200, -45, 30, '#2a4c2a', clamp(sa), bold=True, spacing=4)
        text(ctx, '€  120,–', 200, -45, 28, '#2a4c2a', clamp(sa), bold=True, align='right')
        seg(ctx, -200, 10, 200, 10, '#7a9a7a', clamp(sa), 2, cairo.LINE_CAP_BUTT)
        seg(ctx, -200, 55, 40, 55, '#7a9a7a', clamp(sa), 2, cairo.LINE_CAP_BUTT)
        setc(ctx, '#1d3a6b', clamp(sa)); ctx.set_line_width(3); ctx.new_path(); ctx.move_to(70, 55)
        for j in range(12): ctx.line_to(80 + j * 10, 45 + (j % 2) * 14 - j)
        ctx.stroke()
        ctx.restore()
    ua = pop(t, tu - 0.1, 0.5)
    if ua > 0:
        ctx.save(); ctx.translate(800, 680); ctx.rotate(0.05); ctx.scale(ua, ua)
        rrect(ctx, -230, -100, 460, 200, 6); setc(ctx, '#f6e4e4', clamp(ua)); ctx.fill()
        text(ctx, 'Überweisung', -200, -55, 28, '#8a2a2a', clamp(ua), bold=True)
        for j in range(4):
            for i in range(14):
                ctx.rectangle(-200 + i * 28, -35 + j * 34, 24, 26)
            setc(ctx, '#d9a8a8', clamp(ua)); ctx.set_line_width(1.5); ctx.stroke()
        ctx.restore()


# ------------------------------------------------------------ 43 Die Preise steigen
PRICE = [100, 101, 103, 106, 110, 116, 123, 131, 140, 148, 155]


def egg(ctx, x, y, s, a):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * 0.8, s)
    circle(ctx, 0, 0, 30, '#f2e6cf', a); ctx.restore()


def logs(ctx, x, y, s, a):
    for k, (dx, dy) in enumerate(((-40, 20), (40, 20), (0, -18))):
        rrect(ctx, x + dx * s - 45 * s, y + dy * s - 18 * s, 90 * s, 36 * s, 18 * s); setc(ctx, '#8a5a32', a); ctx.fill()
        circle(ctx, x + dx * s + 40 * s, y + dy * s, 16 * s, '#d9a86a', a)


def s043(ctx, t, c):
    tp = c('preise')
    ca = appear(t, tp - 0.4, 0.4)
    end = linechart(ctx, 60, 110, 620, 420, PRICE, ease((t - tp + 0.2) / 4.0), RED, f'Preisindex {FIKTIV}', 'Monat 0', 'Monat 6', 175, ca)
    if end and ca > 0:
        v = 100 + 55 * clamp(ease((t - tp + 0.2) / 4.0))
        text(ctx, f'{v:.0f}', end[0] + 20, end[1] - 20, 34, RED, ca, bold=True)
    for k, (ic, lab, key) in enumerate((('basket', 'Waren knapp', 'knapp'), ('cash', 'Bargeld begrenzt', 'bargeld'))):
        y = 150 + k * 130
        tk = c(key)
        a = appear(t, tk - 0.2, 0.3)
        panel(ctx, 700, y - 50, 380, 100, 18, PANEL, LINE, a)
        icon(ctx, ic, 755, y, 0.42, '#e8edf3', a, t)
        text(ctx, lab, 825, y + 11, 28, '#e8edf3', a, bold=True)
    tt = c('getauscht')
    text(ctx, 'Tauschhandel', 550, 520, 32, AMBER, appear(t, tt - 0.2, 0.3), bold=True, align='center')
    rows = (('eier', 'reparatur', 'Eier', 'Reparatur'), ('brennholz', 'arbeitsstunden', 'Brennholz', '3 Arbeitsstunden'))
    for k, (ka_, kb_, la, lb) in enumerate(rows):
        y = 620 + k * 120
        ta, tb = c(ka_), c(kb_)
        aa, ab = appear(t, ta - 0.2, 0.3), appear(t, tb - 0.2, 0.3)
        if aa > 0:
            panel(ctx, 120, y - 50, 330, 100, 18, PANEL, LINE, aa)
            if k == 0:
                for j in range(3): egg(ctx, 180 + j * 45, y, 0.8, aa)
            else: logs(ctx, 195, y, 0.6, aa)
            text(ctx, la, 300 if k == 0 else 280, y + 11, 28, '#e8edf3', aa, bold=True)
        if ab > 0:
            sw = math.sin(t * 2.5 + k) * 6
            arrow(ctx, 480, y - 14 + sw * 0, 620, y - 14, AMBER, ab, 5)
            arrow(ctx, 620, y + 14, 480, y + 14, AMBER, ab, 5)
            panel(ctx, 650, y - 50, 360, 100, 18, PANEL, LINE, ab)
            if k == 0: icon(ctx, 'wrench', 710, y, 0.4, '#e8edf3', ab, t)
            else: clock(ctx, 710, y, 32, 3, '#e8edf3', ab)
            text(ctx, lb, 760, y + 11, 28, '#e8edf3', ab, bold=True)


ANIM = {35: s035, 36: s036, 37: s037, 38: s038, 39: s039, 40: s040, 41: s041, 42: s042, 43: s043}
