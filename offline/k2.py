"""Kapitel 2: Die erste Woche (Abschnitte 14–23). Bühne 1100×820."""
from qhelp import *
from k1 import factory, atm, banknote, ambulance, STARS, R


def tower(ctx, x, y, h, col='#9aa4b2', a=1.0):
    seg(ctx, x, y - h, x - h * 0.28, y, col, a, 7)
    seg(ctx, x, y - h, x + h * 0.28, y, col, a, 7)
    for k in range(1, 5):
        f = k / 5
        yy = y - h + h * f
        seg(ctx, x - h * 0.28 * f, yy, x + h * 0.28 * f, yy, col, a, 4)


def sigbars(ctx, x, y, n_on, total=5, s=1.0, col=TEAL, a=1.0):
    for k in range(total):
        hh = (24 + k * 22) * s
        rrect(ctx, x + k * 40 * s, y - hh, 28 * s, hh, 5 * s)
        setc(ctx, col if k < n_on else '#2c3442', a); ctx.fill()


# ------------------------------------------------------------ 14 Telefon
def s014(ctx, t, c):
    tz = c('zusammen')
    dead = appear(t, tz, 0.3)
    tx, ty = 550, 380
    ta = appear(t, 0.2, 0.5)
    tower(ctx, tx, ty, 230, '#9aa4b2', ta)
    if dead < 1:
        waves(ctx, tx, ty - 230, t, TEAL, ta * (1 - dead), 20, 150, (-0.95, -0.05), 3, 0.6, 5)
    glow(ctx, tx, ty - 230, 26, RED if dead > 0.5 else TEAL, 0.8 * ta); circle(ctx, tx, ty - 230, 9, RED if dead > 0.5 else TEAL, ta)
    badge(ctx, 'x', tx + 80, ty - 250, 0.6 * pop(t, tz + 0.1, 0.4), clamp((t - tz - 0.1) / 0.2))
    tf, tm, ti = c('festnetz'), c('mobilfunk'), c('internettechnik')
    for (x, ic, lab, tk) in ((170, 'phone_old', 'Festnetz', tf), (930, 'phone', 'Mobilfunk', tm)):
        p = pop(t, tk - 0.15, 0.5)
        icon(ctx, ic, x, 250, 0.75 * p, '#e8edf3', clamp(p) * (1 - 0.5 * dead), t)
        text(ctx, lab, x, 380, 28, GRAY, clamp(p), bold=True, align='center')
        la = appear(t, ti - 0.1, 0.4)
        if la > 0:
            ctx.set_dash([10, 10]); seg(ctx, x + (90 if x < tx else -90), 250, tx + (-60 if x < tx else 60), 300,
                                       RED if dead > 0.5 else AMBER, la * 0.8, 4); ctx.set_dash([])
    chip(ctx, tx, 450, 'läuft über Internettechnik', AMBER, appear(t, ti - 0.1, 0.3), 26)
    # Signalstärke sinkt
    th = c('halten')
    n = 5
    if t > th:
        n = 5 - int(5 * clamp((t - th) / max(0.5, tz - th)))
    sa = appear(t, th - 0.4, 0.4)
    sigbars(ctx, 120, 720, n, 5, 1.2, AMBER if n < 3 else TEAL, sa)
    text(ctx, 'Netz' if n else 'kein Netz', 120, 770, 28, RED if n == 0 else GRAY, sa, bold=True)
    # Notruf, unregelmäßig
    tn = c('notrufe')
    na = appear(t, tn - 0.2, 0.3)
    if na > 0:
        on = R(int(t * 3)).random() < 0.4
        panel(ctx, 640, 600, 380, 150, 20, PANEL, RED if on else LINE, na)
        text(ctx, '112', 720, 700, 64, RED, na, bold=True, align='center')
        text(ctx, 'verbunden' if on else 'getrennt', 900, 690, 30, TEAL if on else DIM, na, bold=True, align='center')


# ------------------------------------------------------------ 15 Regale
_r = R(15)
SHELF2 = [(s, i, _r.randint(55, 95), _r.choice(['#e76f51', '#f4a261', '#e9c46a', '#2a9d8f', '#8ab17d', '#6d8ed4', '#c77dff', '#ef476f']),
           _r.random()) for s in range(4) for i in range(8)]


def s015(ctx, t, c):
    ta, tl, to, th, te = c('automatisch'), c('lager'), c('ohne'), c('hamsterkäufe'), c('erwartet')
    # Bestellkreislauf
    cut = appear(t, to, 0.3)
    icon(ctx, 'laptop', 100, 120, 0.6, '#e8edf3', appear(t, 0.2, 0.4), t)
    icon(ctx, 'truck', 330, 120, 0.6, '#e8edf3', appear(t, 0.4, 0.4) * (1 - 0.5 * cut), t)
    pa = ease((t - ta + 0.3) / 0.6)
    if pa > 0:
        seg(ctx, 170, 120, lerp(170, 255, pa), 120, RED if cut > 0.5 else AMBER, 1, 6)
        if pa >= 1: seg(ctx, 240, 105, 257, 120, RED if cut > 0.5 else AMBER, 1, 6); seg(ctx, 240, 135, 257, 120, RED if cut > 0.5 else AMBER, 1, 6)
    chip(ctx, 215, 225, 'bestellt automatisch', AMBER, appear(t, ta - 0.1, 0.3), 24)
    badge(ctx, 'x', 215, 120, 0.55 * pop(t, to, 0.4), clamp((t - to) / 0.2))
    la = appear(t, tl - 0.2, 0.4)
    if la > 0:
        house(ctx, 120, 480, 190, 120, '#232a38', '#2c3442', la)
        text(ctx, 'LAGER', 215, 445, 26, GRAY, la, bold=True, align='center', spacing=3)
        for k in range(2):
            rrect(ctx, 150 + k * 70, 452, 50, 26, 4); setc(ctx, '#c98f1c', la); ctx.fill()
        chip(ctx, 215, 540, 'kaum Vorrat', RED, la, 24)
    # Regal
    x0, x1 = 440, 1060
    ys = [250, 390, 530, 670]
    seg(ctx, x0, 130, x0, 690, LINE, 1, 10, cairo.LINE_CAP_BUTT); seg(ctx, x1, 130, x1, 690, LINE, 1, 10, cairo.LINE_CAP_BUTT)
    left = 0
    t0, t1 = th - 1.5, te + 0.8
    for s, i, h, col, r in SHELF2:
        dt = t0 + r * (t1 - t0) if r < 0.92 else 9e9
        p = ease((t - dt) / 0.3)
        if p < 1:
            left += 1
            x = x0 + 18 + i * 75
            rrect(ctx, x, ys[s] - 5 - h - p * 25, 58, h, 8); setc(ctx, col, 1 - p); ctx.fill()
    for y in ys: seg(ctx, x0 - 6, y, x1 + 6, y, '#4a5363', 1, 10, cairo.LINE_CAP_BUTT)
    pct = round(100 * left / len(SHELF2))
    text(ctx, f'Bestand: {pct} %', x1, 100, 34, GRAY if pct > 50 else (AMBER if pct > 25 else RED), 1, bold=True, align='right')
    for k in range(3):
        q = ((t - th) * 0.35 + k / 3) % 1
        if t > th - 0.3:
            icon(ctx, 'basket', lerp(1100, 380, q), 760, 0.5, '#9aa4b2', appear(t, th - 0.3, 0.4) * math.sin(q * math.pi), t)


# ------------------------------------------------------------ 16 Bargeld knapp
def bank(ctx, x, y, a=1.0, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    poly(ctx, [(-170, 0), (0, -90), (170, 0)]); setc(ctx, '#9aa4b2', a); ctx.fill()
    for k in range(5):
        ctx.rectangle(-140 + k * 62, 20, 30, 170); ctx.fill()
    ctx.rectangle(-170, 190, 340, 22); ctx.fill()
    text(ctx, 'BANK', 0, -18, 36, BGC, a, bold=True, align='center', spacing=4)
    ctx.restore()


def s016(ctx, t, c):
    tp = c('problem')
    # Geldbörse
    wa = appear(t, 0.2, 0.4)
    n = 3 - int(3 * clamp((t - 1.0) / max(0.5, tp - 1.0)))
    for k in range(n):
        banknote(ctx, 170 + k * 6, 150 - k * 10, 170, 90, wa, -0.1 + k * 0.08)
    panel(ctx, 60, 150, 230, 150, 26, '#5a3e2b', '#7a5a40', wa)
    circle(ctx, 250, 225, 14, '#c98f1c', wa)
    chip(ctx, 175, 350, 'leer', RED, appear(t, tp - 0.2, 0.3), 26)
    # Bank
    bx, by = 800, 200
    ba = appear(t, c('banken') - 0.3, 0.4)
    bank(ctx, bx, by, ba, 1.0)
    tn = c('notbetrieb')
    na = pop(t, tn - 0.1, 0.5)
    if na > 0:
        ctx.save(); ctx.translate(bx, by + 110); ctx.rotate(-0.05); ctx.scale(na, na)
        rrect(ctx, -150, -32, 300, 64, 10); setc(ctx, AMBER, clamp(na)); ctx.fill()
        text(ctx, 'NOTBETRIEB', 0, 12, 34, BGC, clamp(na), bold=True, align='center', spacing=3)
        ctx.restore()
    chip(ctx, bx, by + 250, 'max. 200 € pro Person', AMBER, appear(t, c('begrenzte') - 0.1, 0.3), 26)
    # Schlange bis auf die Straße
    tq0, tq1 = c('schaltern') - 0.3, c('straße') + 1.0
    path = []
    for k in range(26):
        if k < 9: path.append((bx - 80 - k * 52, 560))
        elif k < 11: path.append((bx - 80 - 8 * 52, 560 + (k - 8) * 52))
        else: path.append((bx - 80 - 8 * 52 + (k - 10) * 52, 664))
    path = [(x, y) for x, y in path]
    for k, (x, y) in enumerate(path):
        a = appear(t, tq0 + (tq1 - tq0) * k / len(path), 0.25)
        bust(ctx, x, y, 0.9, '#e8edf3' if k == 0 else '#9aa4b2', a)
    sa = appear(t, c('straße') - 0.2, 0.4)
    seg(ctx, 40, 740, 1080, 740, '#3a4352', sa, 6)
    text(ctx, 'Straße', 60, 790, 26, DIM, sa, bold=True)


# ------------------------------------------------------------ 17 Lieferketten
def warehouse(ctx, x, y, w, h, fill, a=1.0):
    house(ctx, x, y, w, h, '#232a38', '#2c3442', a)
    rr = R(17)
    nb = int(fill * 18)
    for k in range(nb):
        cx_ = x + 14 + (k % 6) * (w - 28) / 6
        cy_ = y - 10 - (k // 6) * 34
        rrect(ctx, cx_, cy_ - 30, (w - 28) / 6 - 6, 30, 4); setc(ctx, '#c98f1c', a * (0.8 + 0.2 * rr.random())); ctx.fill()


def s017(ctx, t, c):
    # Autobahn-Stau
    ra = appear(t, 0.1, 0.4)
    setc(ctx, '#1b2130', ra); ctx.rectangle(0, 170, 1100, 150); ctx.fill()
    ctx.set_dash([40, 30]); seg(ctx, 0, 245, 1100, 245, '#4a5363', ra, 5, cairo.LINE_CAP_BUTT); ctx.set_dash([])
    tw = c('wohin')
    for k in range(4):
        x = 140 + k * 260
        p = ease((t - 0.3 - k * 0.2) / 0.8)
        icon(ctx, 'truck', x - (1 - p) * 200, 215 if k % 2 else 280, 0.55, '#e8edf3', clamp(p * 2), t)
        badge(ctx, '?', x + 70, 160 if k % 2 else 225, 0.45 * pop(t, tw - 0.2 + k * 0.12, 0.4), clamp((t - tw + 0.2 - k * 0.12) / 0.2))
    # digitale Unterlagen
    for k, (ic, lab, key) in enumerate((('document', 'Bestellungen', 'bestellungen'), ('letter', 'Frachtpapiere', 'frachtpapiere'),
                                        ('pin', 'Routen', 'routen'))):
        x = 120 + k * 170
        p = pop(t, c(key) - 0.15, 0.45)
        panel(ctx, x - 70, 400, 140, 150, 16, PANEL, LINE, clamp(p))
        icon(ctx, ic, x, 460, 0.45 * p, '#e8edf3', clamp(p), t)
        text(ctx, lab, x, 590, 22, GRAY, clamp(p), bold=True, align='center')
        badge(ctx, 'x', x + 60, 405, 0.45 * pop(t, c('digital') + k * 0.12, 0.4), clamp((t - c('digital') - k * 0.12) / 0.2))
    chip(ctx, 290, 660, 'war alles digital', RED, appear(t, c('digital'), 0.3), 24)
    # volles Lager, unbekannte Ziele
    tl = c('lager')
    la = appear(t, tl - 0.2, 0.4)
    if la > 0:
        warehouse(ctx, 640, 760, 220, 170, 1.0, la)
        chip(ctx, 750, 800, 'voll', TEAL, la, 24)
    tn = c('niemand')
    for k, (ex, ey) in enumerate(((1010, 420), (1030, 560), (980, 700))):
        a = appear(t, tn - 0.1 + k * 0.2, 0.3)
        if a > 0:
            ctx.set_dash([10, 10]); seg(ctx, 860, 640, lerp(860, ex, a), lerp(640, ey, a), AMBER, a, 4); ctx.set_dash([])
            badge(ctx, '?', ex, ey, 0.55 * pop(t, tn + 0.2 + k * 0.2, 0.4), clamp((t - tn - 0.2 - k * 0.2) / 0.2))


# ------------------------------------------------------------ 18 Tankstellen
def station(ctx, x, y, a=1.0, dim=False):
    col = '#3a4352' if dim else '#4a5363'
    rrect(ctx, x, y, 440, 50, 10); setc(ctx, '#2a3140' if dim else '#2f3848', a); ctx.fill()
    for px in (x + 40, x + 400):
        seg(ctx, px, y + 50, px, y + 330, col, a, 12, cairo.LINE_CAP_BUTT)
    for k, px in enumerate((x + 140, x + 300)):
        icon(ctx, 'fuel', px, y + 250, 0.7, '#5a6374' if dim else '#e8edf3', a, 0)
    seg(ctx, x - 20, y + 335, x + 460, y + 335, '#3a4352', a, 6)


def s018(ctx, t, c):
    ts, tk, tn, tu, tb = c('schließen'), c('kassen'), c('nachschub'), c('übrigen'), c('begrenzte')
    # links: geschlossen
    station(ctx, 40, 120, 1, dim=t > ts)
    sa = pop(t, ts - 0.1, 0.5)
    if sa > 0:
        ctx.save(); ctx.translate(260, 300); ctx.rotate(-0.08); ctx.scale(sa, sa)
        rrect(ctx, -160, -40, 320, 80, 10); setc(ctx, RED, clamp(sa)); ctx.fill()
        text(ctx, 'GESCHLOSSEN', 0, 14, 38, '#ffffff', clamp(sa), bold=True, align='center', spacing=2)
        ctx.restore()
    chip(ctx, 160, 530, 'Kasse', RED, appear(t, tk - 0.1, 0.3), 24)
    badge(ctx, 'x', 225, 505, 0.4 * pop(t, tk, 0.4), clamp((t - tk) / 0.2))
    chip(ctx, 360, 530, 'Nachschub', RED, appear(t, tn - 0.1, 0.3), 24)
    badge(ctx, 'x', 450, 505, 0.4 * pop(t, tn, 0.4), clamp((t - tn) / 0.2))
    # rechts: offen, nur bar, begrenzt
    oa = appear(t, tu - 0.4, 0.4)
    if oa > 0:
        station(ctx, 600, 120, oa)
        rrect(ctx, 700, 70, 240, 44, 8); setc(ctx, AMBER, oa); ctx.fill()
        text(ctx, 'NUR BARGELD', 820, 101, 28, BGC, oa, bold=True, align='center', spacing=2)
        ba = appear(t, tb - 0.1, 0.4)
        if ba > 0:
            panel(ctx, 720, 560, 200, 150, 14, PANEL, AMBER, ba)
            fill_ = 20 * clamp((t - tb) / 2.0)
            text(ctx, f'{fill_:4.1f} L', 820, 625, 44, AMBER, ba, bold=True, align='center')
            text(ctx, 'max. 20 Liter', 820, 680, 24, GRAY, ba, bold=True, align='center')
        for k in range(3):
            a = appear(t, tu + 0.2 + k * 0.3, 0.4)
            icon(ctx, 'car', 1010, 520 + k * 100, 0.45, '#9aa4b2', a, t)


# ------------------------------------------------------------ 19 Krankenhäuser
def s019(ctx, t, c):
    # Tablet mit gesperrten Systemen
    panel(ctx, 30, 30, 500, 360, 26, '#1b202a', '#4a5363')
    rrect(ctx, 50, 50, 460, 320, 14); setc(ctx, '#0e1218', 1); ctx.fill()
    for k, (lab, key) in enumerate((('Patientenakten', 'patientenakten'), ('Laborwerte', 'laborwerte'), ('Bestellsysteme', 'bestellsysteme'))):
        y = 110 + k * 90
        a = appear(t, c(key) - 0.2, 0.3)
        panel(ctx, 70, y - 35, 420, 70, 12, '#1b2130', '#2c3442', a)
        text(ctx, lab, 100, y + 10, 30, '#e8edf3', a * (1 - 0.5 * appear(t, c(key) + 0.3, 0.3)), bold=True)
        badge(ctx, 'x', 455, y, 0.45 * pop(t, c(key) + 0.2, 0.4), clamp((t - c(key) - 0.2) / 0.2))
    # Klemmbrett
    tp = c('papier')
    pa = appear(t, tp - 0.3, 0.4)
    if pa > 0:
        ctx.save(); ctx.translate(800, 210); ctx.rotate(0.04)
        panel(ctx, -170, -190, 340, 400, 16, '#8a6a48', None, pa)
        panel(ctx, -150, -160, 300, 350, 6, '#f2f0ea', None, pa)
        rrect(ctx, -60, -205, 120, 40, 8); setc(ctx, '#9aa4b2', pa); ctx.fill()
        text(ctx, 'Patient: Zimmer 12', -130, -110, 22, '#33363c', pa, bold=True)
        for k in range(6):
            p = clamp((t - tp - 0.2 - k * 0.5) / 0.5)
            if p > 0:
                ctx.new_path(); setc(ctx, '#2a4c8a', pa); ctx.set_line_width(3)
                for j in range(int(40 * p)):
                    xx = -130 + j * 6.5
                    yy = -60 + k * 42 + math.sin(j * 1.3 + k) * 5
                    (ctx.move_to if j == 0 else ctx.line_to)(xx, yy)
                ctx.stroke()
        ctx.restore()
    # OP-Plan
    to, tn = c('operationen'), c('notfälle')
    oa = appear(t, to - 0.4, 0.4)
    if oa > 0:
        panel(ctx, 30, 450, 1040, 340, 18, '#141924', '#2c3442', oa)
        text(ctx, 'OP-Plan', 60, 500, 30, GRAY, oa, bold=True)
        rows = [('08:00', 'Knie (planbar)', False), ('10:30', 'Hüfte (planbar)', False), ('13:00', 'NOTFALL', True), ('15:00', 'Galle (planbar)', False)]
        for k, (zt, lab, emg) in enumerate(rows):
            y = 560 + k * 56
            col = RED if emg else '#e8edf3'
            text(ctx, zt, 60, y, 30, GRAY, oa, bold=True)
            text(ctx, lab, 200, y, 30, col, oa, bold=True)
            if not emg:
                p = ease((t - to - 0.2 - k * 0.2) / 0.3)
                font(ctx, 30, True); w = ctx.text_extents(lab)[4]
                strike(ctx, 195, y - 10, 205 + w, y - 10, p, RED, oa, 5)
                text(ctx, 'abgesagt', 1040, y, 28, RED, oa * appear(t, to + 0.3 + k * 0.2, 0.3), bold=True, align='right')
            else:
                ga = appear(t, tn - 0.2, 0.3)
                rrect(ctx, 45, y - 38, 1010, 52, 10); setc(ctx, RED, 0.18 * ga * (0.7 + 0.3 * math.sin(t * 6))); ctx.fill()
                text(ctx, 'findet statt', 1040, y, 28, TEAL, oa * ga, bold=True, align='right')


# ------------------------------------------------------------ 20 Wasser und Strom
def pylon(ctx, x, y, h, a=1.0):
    seg(ctx, x, y - h, x - h * 0.18, y, '#6b7585', a, 4); seg(ctx, x, y - h, x + h * 0.18, y, '#6b7585', a, 4)
    seg(ctx, x - h * 0.22, y - h * 0.8, x + h * 0.22, y - h * 0.8, '#6b7585', a, 4)


def s020(ctx, t, c):
    tw, tk, tn, ta, ts, tso = c('wasserwerke'), c('kraftwerke'), c('notfall'), c('abstimmung'), c('strom'), c('sorge')
    # Werke
    for (x, lab, tk_, kind) in ((200, 'Wasserwerk', tw, 'w'), (560, 'Kraftwerk', tk, 'k')):
        p = pop(t, tk_ - 0.15, 0.5)
        circle(ctx, x, 160, 100, PANEL, clamp(p))
        if kind == 'w': icon(ctx, 'drop', x, 160, 0.6 * p, '#5aa0ff', clamp(p), t)
        else: factory(ctx, x, 170, 0.7 * p, '#e8edf3', clamp(p))
        text(ctx, lab, x, 300, 28, GRAY, clamp(p), bold=True, align='center')
        badge(ctx, 'ok', x + 75, 85, 0.55 * pop(t, tk_ + 0.4, 0.4), clamp((t - tk_ - 0.4) / 0.2))
    chip(ctx, 380, 360, 'für den Notfall gebaut', TEAL, appear(t, tn - 0.2, 0.3), 24)
    # Abstimmung wird schwierig
    aa = appear(t, ta - 0.2, 0.3)
    if aa > 0:
        fl = 0.4 + 0.6 * (R(int(t * 5)).random() > 0.4)
        ctx.set_dash([12, 10]); seg(ctx, 300, 140, 460, 140, AMBER, aa * fl, 5); ctx.set_dash([])
        badge(ctx, '?', 380, 110, 0.45 * pop(t, ta + 0.2, 0.4), clamp((t - ta - 0.2) / 0.2))
    # Leitungen zur Stadt
    for k, x in enumerate((700, 820, 940)):
        pylon(ctx, x, 560, 160, 1)
    seg(ctx, 660, 170, 700, 430, '#6b7585', 1, 2); seg(ctx, 700, 430, 820, 430, '#6b7585', 1, 2); seg(ctx, 820, 430, 940, 430, '#6b7585', 1, 2)
    setc(ctx, '#5aa0ff', 0.7); ctx.set_line_width(8); ctx.new_path(); ctx.move_to(200, 330); ctx.line_to(200, 800); ctx.line_to(600, 800); ctx.stroke()
    # Stadt: Licht fällt kurz aus
    off = 0.0
    for t0 in (ts + 0.2, tso + 0.2):
        if t0 < t < t0 + 1.6: off = 1.0
    for k in range(7):
        x = 470 + k * 85; h = 120 + (k * 37) % 110
        setc(ctx, '#151a24', 1); ctx.rectangle(x, 800 - h, 70, h); ctx.fill()
        for wy in range(int(h / 34)):
            for wx in range(2):
                if (k + wy + wx) % 3 == 0: continue
                setc(ctx, '#ffcf66', 0.7 * (1 - off)); ctx.rectangle(x + 12 + wx * 30, 800 - h + 16 + wy * 34, 14, 16); ctx.fill()
    chip(ctx, 760, 620, 'Stromausfall', RED, off * appear(t, ts, 0.2), 26)
    chip(ctx, 300, 520, 'kommt er wieder?', AMBER, appear(t, tso + 0.1, 0.3), 26)


# ------------------------------------------------------------ 21 Nachbarschaftshilfe
def grill(ctx, x, y, t, a=1.0):
    seg(ctx, x - 50, y + 20, x - 70, y + 120, '#6b7585', a, 6); seg(ctx, x + 50, y + 20, x + 70, y + 120, '#6b7585', a, 6)
    setc(ctx, '#2a3140', a); ctx.new_path(); ctx.arc(x, y, 90, 0, math.pi); ctx.close_path(); ctx.fill()
    rrect(ctx, x - 55, y - 80, 110, 70, 10); setc(ctx, '#9aa4b2', a); ctx.fill()
    for k in range(3):
        ph = (t * 0.6 + k / 3) % 1
        sx = x - 30 + k * 30 + math.sin(ph * 6 + k) * 10
        circle(ctx, sx, y - 100 - ph * 110, 12 + ph * 14, '#cfd6e0', (1 - ph) * 0.35 * a)
    glow(ctx, x, y + 10, 90, AMBER, 0.25 * a * (0.7 + 0.3 * math.sin(t * 9)))


def walkie(ctx, x, y, a=1.0):
    seg(ctx, x + 22, y - 60, x + 22, y - 110, '#4a5363', a, 8)
    rrect(ctx, x - 40, y - 60, 80, 140, 14); setc(ctx, '#2f3848', a); ctx.fill()
    rrect(ctx, x - 26, y - 44, 52, 30, 6); setc(ctx, TEAL, 0.6 * a); ctx.fill()
    for k in range(3): seg(ctx, x - 22, y + 10 + k * 16, x + 22, y + 10 + k * 16, '#1b2130', a, 5)


NOTES = [('Biete: Suppe', 'ab 18 Uhr'), ('Suche:', 'Batterien'), ('Fahre Do.', 'in die Stadt'), ('Biete:', 'Werkzeug')]


def s021(ctx, t, c):
    th = c('hilfsnetze')
    hs = [(90 + k * 220, 300) for k in range(5)]
    for k, (x, y) in enumerate(hs):
        a = appear(t, 0.2 + k * 0.1, 0.4)
        house(ctx, x - 60, y, 120, 90, '#232a38', '#2c3442', a)
        setc(ctx, '#ffcf66', 0.6 * a); ctx.rectangle(x - 15, y - 60, 30, 30); ctx.fill()
    for k in range(4):
        (ax, ay), (bx, by) = hs[k], hs[k + 1]
        p = ease((t - th - k * 0.15) / 0.5)
        if p > 0:
            setc(ctx, TEAL, 0.8); ctx.set_line_width(5); ctx.new_path(); ctx.move_to(ax, ay - 140)
            mx = (ax + bx) / 2
            ctx.curve_to(mx, ay - 200, mx, ay - 200, lerp(ax, bx, p), ay - 140 * 1); ctx.stroke()
            circle(ctx, ax, ay - 140, 8, TEAL, 1)
    if t > th: circle(ctx, hs[-1][0], hs[-1][1] - 140, 8, TEAL, appear(t, th + 0.6, 0.3))
    chip(ctx, 550, 380, 'spontane Hilfsnetze', TEAL, appear(t, th, 0.3), 26)
    tg = c('gasgrill')
    ga = appear(t, tg - 0.2, 0.4)
    if ga > 0:
        grill(ctx, 180, 600, t, ga)
        for k in range(3):
            p = ease((t - c('kocht') - k * 0.3) / 1.0)
            if p > 0: bust(ctx, 300 + k * 55, 760, 0.8, '#9aa4b2', clamp(p * 2))
        text(ctx, 'kocht für die Straße', 230, 800, 24, GRAY, appear(t, c('kocht'), 0.3), bold=True, align='center')
    tf = c('funkgerät')
    fa = appear(t, tf - 0.2, 0.4)
    if fa > 0:
        walkie(ctx, 520, 650, fa); walkie(ctx, 700, 650, fa * appear(t, c('nachrichten') - 0.1, 0.3))
        waves(ctx, 542, 540, t, TEAL, fa, 10, 90, (-0.5, 0.1), 3, 0.8, 4)
    tz = c('zettel')
    for k, (l1, l2) in enumerate(NOTES):
        p = pop(t, tz - 0.2 + k * 0.25, 0.4)
        if p > 0:
            ctx.save(); ctx.translate(880 + (k % 2) * 150, 520 + (k // 2) * 140); ctx.rotate((-0.08, 0.06, 0.05, -0.04)[k]); ctx.scale(p, p)
            rrect(ctx, -70, -55, 140, 110, 4); setc(ctx, ('#ffe27a', '#ffd0e0', '#c8f0d8', '#ffe27a')[k], clamp(p)); ctx.fill()
            circle(ctx, 0, -45, 7, RED, clamp(p))
            text(ctx, l1, 0, -5, 22, '#33363c', clamp(p), bold=True, align='center')
            text(ctx, l2, 0, 25, 22, '#33363c', clamp(p), align='center')
            ctx.restore()


# ------------------------------------------------------------ 22 Gerüchte
def sun(ctx, x, y, r, col, a):
    circle(ctx, x, y, r, col, a)
    for k in range(8):
        an = k * math.pi / 4
        seg(ctx, x + math.cos(an) * r * 1.35, y + math.sin(an) * r * 1.35, x + math.cos(an) * r * 1.75, y + math.sin(an) * r * 1.75, col, a, 4)


def s022(ctx, t, c):
    tm = c('mund')
    ppl = [(90 + k * 150, 420) for k in range(7)]
    for k, (x, y) in enumerate(ppl):
        bust(ctx, x, y, 1.3, '#9aa4b2', appear(t, 0.1 + k * 0.08, 0.3))
    # Weitergeben
    for k in range(6):
        p = ease((t - tm - k * 0.35) / 0.35)
        if 0 < p < 1:
            (ax, ay), (bx, by) = ppl[k], ppl[k + 1]
            circle(ctx, lerp(ax, bx, p), ay - 100 - math.sin(p * math.pi) * 40, 10, AMBER, 1)
    for k, (lab, key, x) in enumerate((('Cyberangriff?', 'cyberangriff', 190), ('Sonnensturm?', 'sonnensturm', 550), ('Unfall?', 'unfall', 900))):
        a = appear(t, c(key) - 0.15, 0.3)
        if a > 0:
            font(ctx, 30, True); w = ctx.text_extents(lab)[4] + 50
            bubble(ctx, x - w / 2, 150, w, 70, AMBER, a, 'left')
            text(ctx, lab, x, 196, 30, AMBER, a, bold=True, align='center')
            if key == 'sonnensturm': sun(ctx, x + w / 2 + 30, 120, 16, AMBER, a)
    tt = c('theorie')
    rr = R(22)
    for k in range(9):
        a = appear(t, tt - 0.2 + k * 0.07, 0.25) * (1 - appear(t, c('rathaus') - 0.6, 0.4))
        x, y = rr.uniform(80, 1020), rr.uniform(260, 330)
        badge(ctx, '?', x, y, 0.35 * a, a)
    tr = c('rathaus')
    ra = appear(t, c('verlässlichste') - 0.2, 0.4)
    if ra > 0:
        house(ctx, 330, 800, 440, 200, '#2a3140', '#3a4352', ra)
        text(ctx, 'RATHAUS', 550, 575, 26, GRAY, ra, bold=True, align='center', spacing=4)
        panel(ctx, 400, 620, 300, 160, 8, '#5a3e2b', None, ra)
        for k in range(3):
            p = appear(t, tr - 0.2 + k * 0.2, 0.3)
            ctx.save(); ctx.translate(450 + k * 100, 700); ctx.rotate((-0.05, 0.03, -0.02)[k])
            rrect(ctx, -42, -60, 84, 120, 3); setc(ctx, '#f2f0ea', p * ra); ctx.fill()
            text(ctx, 'AMTLICH', 0, -32, 14, RED, p * ra, bold=True, align='center')
            for j in range(4): seg(ctx, -30, -10 + j * 16, 30, -10 + j * 16, '#9aa4b2', p * ra, 3)
            ctx.restore()
        badge(ctx, 'ok', 730, 610, 0.55 * pop(t, tr + 0.5, 0.4), clamp((t - tr - 0.5) / 0.2))


# ------------------------------------------------------------ 23 Es ist ein Ende
def s023(ctx, t, c):
    # Woche als Kalender
    for k in range(7):
        x = 110 + k * 150
        a = appear(t, 0.1 + k * 0.08, 0.3)
        panel(ctx, x - 60, 60, 120, 130, 14, PANEL, LINE, a)
        text(ctx, f'Tag {k + 1}', x, 105, 24, GRAY, a, bold=True, align='center')
        if k < 6:
            p = ease((t - 0.6 - k * 0.15) / 0.25)
            strike(ctx, x - 40, 175, x + 40, 125, p, RED, a, 6)
            strike(ctx, x - 40, 125, x + 40, 175, p, RED, a, 6)
        else:
            ga = appear(t, c('nachricht') - 0.2, 0.4)
            setc(ctx, AMBER, ga); ctx.set_line_width(6); ctx.new_path(); ctx.arc(x, 150, 34, 0, 2 * math.pi); ctx.stroke()
    # Statusanzeige
    tb, ts, te = c('bestätigt'), c('störung'), c('ende')
    panel(ctx, 140, 300, 820, 330, 24, '#141924', '#2c3442', appear(t, 0.3, 0.4))
    text(ctx, 'STATUS INTERNET', 550, 360, 26, DIM, appear(t, 0.3, 0.4), bold=True, align='center', spacing=6)
    if t < te:
        lab = 'Störung' if t < tb else 'Rückkehr nicht absehbar'
        col = AMBER
        text(ctx, lab, 550, 470, 64 if t < tb else 52, col, 1, bold=True, align='center')
        if t < tb:
            q = (t * 0.25) % 1
            rrect(ctx, 300, 520, 500, 18, 9); setc(ctx, '#2c3442', 1); ctx.fill()
            rrect(ctx, 300, 520, 500 * (0.3 + 0.6 * q), 18, 9); setc(ctx, AMBER, 1); ctx.fill()
            text(ctx, 'wird behoben …', 550, 590, 28, GRAY, 1, bold=True, align='center')
    else:
        sh = shake(t, te, 0.6, 14)
        a = appear(t, te, 0.15)
        glow(ctx, 550, 450, 400, RED, 0.25 * a)
        text(ctx, 'ENDE', 550 + sh, 505, 150, RED, a, bold=True, align='center', spacing=14)
    chip(ctx, 550, 720, 'keine Störung', RED, appear(t, ts, 0.3) * (1 - appear(t, te - 0.2, 0.2)), 28)


ANIM = {14: s014, 15: s015, 16: s016, 17: s017, 18: s018, 19: s019, 20: s020, 21: s021, 22: s022, 23: s023}
