"""Kapitel 5: Das erste Jahr (Abschnitte 45–52). Bühne 1100×820."""
from qhelp import *
from k1 import R, factory
from k3 import headset_op, cardbox, typewriter, envelope, formstack
from k4 import linechart  # noqa: F401  (aus qhelp)


# ------------------------------------------------------------ 45 Die Welt wird kleiner
def stall(ctx, x, y, s, col, a):
    """Marktstand, (x, y) = Mitte unten."""
    seg(ctx, x - 40 * s, y, x - 40 * s, y - 60 * s, '#9aa4b2', a, 4 * s)
    seg(ctx, x + 40 * s, y, x + 40 * s, y - 60 * s, '#9aa4b2', a, 4 * s)
    for k in range(4):
        poly(ctx, [(x - 50 * s + k * 25 * s, y - 60 * s), (x - 25 * s + k * 25 * s, y - 60 * s), (x - 25 * s + k * 25 * s, y - 75 * s),
                   (x - 50 * s + k * 25 * s, y - 75 * s)])
        setc(ctx, col if k % 2 == 0 else '#e8edf3', a); ctx.fill()
    rrect(ctx, x - 45 * s, y - 25 * s, 90 * s, 12 * s, 3); setc(ctx, '#8a5a32', a); ctx.fill()


def s045(ctx, t, c):
    tr = c('regional')
    cx, cy = 280, 260
    ma = appear(t, 0.1, 0.5)
    sh = ease((t - tr + 0.3) / 1.0)
    r = lerp(240, 150, sh)
    ctx.set_dash([12, 10]); setc(ctx, AMBER if sh > 0 else '#6b7585', ma); ctx.set_line_width(4)
    ctx.new_path(); ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.stroke(); ctx.set_dash([])
    icon(ctx, 'globe', cx, cy, 1.2, '#4a5363', ma * (1 - sh), t)
    if sh > 0:
        for k, (dx, w) in enumerate(((-90, 60), (-20, 70), (55, 55))):
            house(ctx, cx + dx - w / 2, cy + 20, w, 55, '#2a3140', '#3a4352', sh)
        stall(ctx, cx - 50, cy + 110, 0.8, RED, sh); stall(ctx, cx + 50, cy + 110, 0.8, TEAL, sh)
    chip(ctx, cx, 20, 'Handel: regional' if sh > 0.5 else 'Handel: weltweit', AMBER if sh > 0.5 else GRAY, ma, 26)
    news = [('basket', 'Wochenmarkt', 'wochenmarkt'), ('heart', 'Verein', 'verein'), ('house', 'Nachbarschaft', 'nachbarschaft')]
    olds = [('truck', 'Lieferdienst', 'lieferdienst'), ('phone', 'Gruppenchat', 'gruppenchat')]
    te = c('ersetzen')
    for k, (ic, lab, key) in enumerate(news):
        y = 80 + k * 100
        a = appear(t, c(key) - 0.2, 0.3)
        panel(ctx, 600, y - 40, 400, 80, 18, PANEL, TEAL, a)
        icon(ctx, ic, 650, y, 0.36, '#e8edf3', a, t)
        text(ctx, lab, 700, y + 11, 30, '#e8edf3', a, bold=True)
    text(ctx, 'ersetzen', 800, 395, 26, GRAY, appear(t, te - 0.1, 0.3), bold=True, align='center')
    for k, (ic, lab, key) in enumerate(olds):
        x = 700 + k * 230
        tk = c(key)
        a = appear(t, tk - 0.2, 0.3)
        icon(ctx, ic, x - 75, 450, 0.3, '#6b7585', a, t)
        text(ctx, lab, x - 45, 460, 26, '#6b7585', a, bold=True)
        strike(ctx, x - 100, 455, x + 135, 445, ease((t - tk - 0.3) / 0.3), RED, a, 5)
    tk_, tn = c('kleiner'), c('näher')
    pa = appear(t, tk_ - 0.6, 0.4)
    q = ease((t - tn + 0.3) / 1.2)
    for k in range(5):
        x0 = 120 + k * 215
        x = lerp(x0, 430 + k * 60, q)
        bust(ctx, x, 770, 1.4, '#9aa4b2' if q < 0.5 else '#e8edf3', pa)
    if q > 0:
        glow(ctx, 550, 720, 220, AMBER, 0.25 * q)
        chip(ctx, 550, 580, 'kleiner, aber näher', AMBER, q, 28)
    else:
        chip(ctx, 550, 580, 'kleiner', GRAY, appear(t, tk_, 0.3), 28)


# ------------------------------------------------------------ 46 Alte Berufe
def s046(ctx, t, c):
    jobs = [('Telefonistinnen', 'telefonistinnen'), ('Archivare', 'archivare'), ('Kuriere', 'kuriere'), ('Schreibkräfte', 'schreibkräfte')]
    for k, (lab, key) in enumerate(jobs):
        x = 20 + k * 272
        tk = c(key)
        p = pop(t, tk - 0.2, 0.5)
        if p <= 0: continue
        a = clamp(p)
        ctx.save(); ctx.translate(x + 125, 230); ctx.scale(p, p); ctx.translate(-x - 125, -230)
        panel(ctx, x, 60, 250, 340, 22, PANEL, LINE, a)
        cx = x + 125
        if k == 0: headset_op(ctx, cx, 250, 2.2, a)
        elif k == 1: cardbox(ctx, cx, 220, 0.85, a)
        elif k == 2: icon(ctx, 'bike', cx, 200, 0.75, '#e8edf3', a, t)
        else: typewriter(ctx, cx, 250, 0.8, t, a)
        text(ctx, lab, cx, 350, 28, '#e8edf3', a, bold=True, align='center')
        ctx.restore()
        badge(ctx, 'up', x + 215, 55, 0.45 * pop(t, tk + 0.3, 0.4), clamp((t - tk - 0.3) / 0.2))
    tu, tw, tj = c('umschulungen'), c('wochen'), c('jahre')
    ua = appear(t, tu - 0.3, 0.4)
    if ua > 0:
        panel(ctx, 60, 480, 980, 300, 22, '#141924', '#2c3442', ua)
        text(ctx, 'Umschulung', 100, 540, 30, GRAY, ua, bold=True)
        text(ctx, 'früher', 100, 625, 30, '#9aa4b2', ua, bold=True)
        pj = ease((t - tu) / 1.0)
        rrect(ctx, 260, 595, 700 * pj, 44, 10); setc(ctx, '#6b7585', ua); ctx.fill()
        text(ctx, '2–3 Jahre', 280, 627, 28, '#e8edf3', ua * clamp(pj * 2 - 1), bold=True)
        strike(ctx, 250, 640, 970, 595, ease((t - tj) / 0.35), RED, ua, 6)
        wa = appear(t, tw - 0.2, 0.3)
        text(ctx, 'jetzt', 100, 725, 30, TEAL, wa, bold=True)
        pw = ease((t - tw) / 0.5)
        rrect(ctx, 260, 695, max(4, 110 * pw), 44, 10); setc(ctx, TEAL, wa); ctx.fill()
        text(ctx, '6 Wochen', 390, 727, 30, TEAL, wa * clamp(pw * 2 - 1), bold=True)


# ------------------------------------------------------------ 47 Das Telefon kehrt zurück
def switchboard(ctx, x, y, t, plugs, a):
    panel(ctx, x, y, 420, 380, 16, '#3a2a1e', '#6b4f33', a, 6)
    for r_ in range(5):
        for k in range(7):
            jx, jy = x + 50 + k * 53, y + 50 + r_ * 50
            circle(ctx, jx, jy, 11, '#1b120b', a)
            circle(ctx, jx, jy, 5, '#c9a66b', a)
    for k in range(7):
        circle(ctx, x + 50 + k * 53, y + 330, 14, '#c9a66b', a)
    for k, p in enumerate(plugs):
        if p <= 0: continue
        sx, sy = x + 50 + (k * 2 % 7) * 53, y + 330
        ex, ey = x + 50 + ((k * 3 + 2) % 7) * 53, y + 50 + ((k * 2 + 1) % 5) * 50
        ex, ey = lerp(sx, ex, p), lerp(sy - 40, ey, p)
        setc(ctx, (RED, AMBER, TEAL, '#6d8ed4', '#e8edf3', '#c77dff')[k % 6], a); ctx.set_line_width(5); ctx.new_path()
        ctx.move_to(sx, sy); ctx.curve_to(sx, sy + 60, ex, ey + 120, ex, ey); ctx.stroke()
        circle(ctx, ex, ey, 7, '#e8edf3', a)


def s047(ctx, t, c):
    ti, tv = c('ingenieure'), c('vermittlungstechnik')
    sa = appear(t, ti - 0.3, 0.5)
    plugs = [ease((t - tv - k * 0.35) / 0.6) for k in range(6)]
    switchboard(ctx, 40, 60, t, plugs, sa)
    text(ctx, 'Vermittlung', 250, 485, 26, GRAY, appear(t, tv, 0.3), bold=True, align='center')
    tin = c('internet')
    chip(ctx, 250, 530, 'ohne Internet', TEAL, appear(t, tin, 0.3), 26)
    dests = [('board', 'Behörden', 'behörden', 100), ('hospital', 'Kliniken', 'kliniken', 220), (None, 'Firmen', 'firmen', 340)]
    for k, (ic, lab, key, y) in enumerate(dests):
        tk = c(key)
        a = appear(t, tk - 0.2, 0.3)
        p = ease((t - tk + 0.2) / 0.5)
        if p > 0:
            seg(ctx, 470, 250, lerp(470, 700, p), lerp(250, y, p), AMBER, 0.8 * a, 4)
        panel(ctx, 700, y - 45, 360, 90, 18, PANEL, LINE, a)
        if ic: icon(ctx, ic, 755, y, 0.38, '#e8edf3', a, t)
        else: factory(ctx, 755, y + 30, 0.35, '#e8edf3', a)
        text(ctx, lab, 810, y + 11, 30, '#e8edf3', a, bold=True)
        icon(ctx, 'phone_old', 1020, y, 0.3, AMBER, a * appear(t, tk + 0.4, 0.3), t)
    th = c('haushalte')
    ha = appear(t, th - 0.3, 0.4)
    if ha > 0:
        p = ease((t - th) / 0.6)
        seg(ctx, 470, 300, lerp(470, 640, p), lerp(300, 560, p), AMBER, 0.8 * ha, 4)
        for k in range(5):
            house(ctx, 640 + k * 85, 630, 70, 60, '#2a3140', '#3a4352', ha * appear(t, th + k * 0.12, 0.3))
            setc(ctx, '#ffcf66', 0.7 * ha * appear(t, th + 0.4 + k * 0.12, 0.3)); ctx.rectangle(665 + k * 85, 595, 20, 18); ctx.fill()
        text(ctx, 'später: Haushalte', 850, 690, 26, GRAY, ha, bold=True, align='center')
    tb = c('besonderes')
    ba = appear(t, c('anruf') - 0.2, 0.3)
    if ba > 0:
        sh = math.sin(t * 40) * 4 * (int(t * 2) % 2)
        glow(ctx, 250, 680, 140, AMBER, 0.3 * ba)
        icon(ctx, 'phone_old', 250 + sh, 680, 0.75, '#e8edf3', ba, t)
        ring(ctx, 250, 680, t, AMBER, ba * 0.6, 60, 140, 2, 0.8, 3)
        chip(ctx, 250, 790, 'etwas Besonderes', AMBER, appear(t, tb, 0.3), 26)


# ------------------------------------------------------------ 48 Gemeinschaft statt Feed
_r48 = R(48)
NODES = [(_r48.uniform(640, 1040), _r48.uniform(180, 450)) for _ in range(16)]
EDGES = [(i, j) for i in range(16) for j in range(i + 1, 16)
         if math.hypot(NODES[i][0] - NODES[j][0], NODES[i][1] - NODES[j][1]) < 170]


def s048(ctx, t, c):
    for k, (lab, key) in enumerate((('Vereine', 'vereine'), ('Gemeindehäuser', 'gemeindehäuser'), ('Stammtische', 'stammtische'), ('Nachbarschaftstreffen', 'nachbarschaftstreffen'))):
        x = (110, 330, 570, 860)[k]
        chip(ctx, x, 30, lab, AMBER, appear(t, c(key) - 0.1, 0.3), 26)
    tv = c('voll')
    ha = appear(t, c('vereine') - 0.3, 0.4)
    if ha > 0:
        house(ctx, 80, 480, 460, 210, '#2a3140', '#3a4352', ha)
        text(ctx, 'GEMEINDEHAUS', 310, 310, 24, '#9aa4b2', ha, bold=True, align='center', spacing=3)
        n = int(18 * clamp((t - tv + 1.5) / 2.0))
        for k in range(n):
            r_, cl = divmod(k, 6)
            bust(ctx, 115 + cl * 75 + (r_ % 2) * 20, 380 + r_ * 45, 0.9, ('#e8edf3', '#9aa4b2', AMBER)[k % 3], 1)
        chip(ctx, 310, 520, 'voll wie lange nicht', TEAL, appear(t, tv, 0.3), 24)
    tp = c('persönlich')
    ga = appear(t, c('leute') - 0.6, 0.4)
    if ga > 0:
        pe = clamp((t - tp + 0.3) / 2.0)
        for k, (i, j) in enumerate(EDGES):
            if k / len(EDGES) < pe:
                seg(ctx, *NODES[i], *NODES[j], TEAL, 0.5 * ga, 3)
        for (x, y) in NODES:
            circle(ctx, x, y, 12, '#e8edf3', ga)
        text(ctx, 'persönlich bekannt', 840, 520, 26, TEAL, appear(t, tp, 0.3), bold=True, align='center')
    tf, tl = c('feed'), c('leben')
    fa = appear(t, tf - 0.4, 0.4)
    if fa > 0:
        sx, sy, sw, sh = phone_frame(ctx, 180, 580, 120, 220, fa)
        ctx.save(); ctx.rectangle(sx, sy, sw, sh); ctx.clip()
        off = (t * 60) % 60
        for k in range(5):
            rrect(ctx, sx + 8, sy + 8 + k * 60 - off, sw - 16, 48, 6); setc(ctx, '#2c3442', fa); ctx.fill()
        ctx.restore()
        strike(ctx, 160, 790, 320, 590, ease((t - tf - 0.2) / 0.3), RED, fa, 7)
        arrow(ctx, 370, 690, 500, 690, GRAY, appear(t, tl - 0.6, 0.3), 6)
        la = appear(t, tl - 0.4, 0.4)
        if la > 0:
            q = ease((t - tl + 0.4) / 0.8)
            bust(ctx, lerp(560, 640, q), 790, 1.8, '#e8edf3', la)
            bust(ctx, lerp(860, 780, q), 790, 1.8, AMBER, la)
            icon(ctx, 'heart', 710, 640, 0.35 * pop(t, tl + 0.3, 0.5), RED, clamp((t - tl - 0.3) / 0.2), t)
            text(ctx, 'im echten Leben', 710, 585, 26, AMBER, la, bold=True, align='center')


# ------------------------------------------------------------ 49 Einsamkeit auf Distanz
def s049(ctx, t, c):
    ta = c('ausland')
    a0 = appear(t, c('familie') - 0.3, 0.4)
    bust(ctx, 150, 260, 2.4, '#e8edf3', a0)
    text(ctx, 'hier', 150, 310, 26, GRAY, a0, bold=True, align='center')
    a1 = appear(t, ta - 0.3, 0.4)
    bust(ctx, 950, 260, 2.4, AMBER, a1)
    text(ctx, 'im Ausland', 950, 310, 26, GRAY, a1, bold=True, align='center')
    for k in range(3):
        y = 190 + k * 30
        ctx.new_path()
        for j in range(60):
            x = 320 + j * 8
            yy = y + math.sin(j * 0.4 + t * 2 + k) * 8
            (ctx.move_to if j == 0 else ctx.line_to)(x, yy)
        setc(ctx, '#2f5d8a', 0.6 * a1); ctx.set_line_width(4); ctx.stroke()
    tt = c('täglichen')
    da = appear(t, tt - 0.3, 0.3)
    if da > 0:
        br = ease((t - tt - 0.6) / 0.6)
        ctx.set_dash([10, 10]); setc(ctx, TEAL if br < 0.5 else RED, da * (1 - 0.5 * br)); ctx.set_line_width(4)
        ctx.new_path(); ctx.move_to(240, 120); ctx.line_to(550 - 60 * br, 80); ctx.stroke()
        ctx.new_path(); ctx.move_to(550 + 60 * br, 80); ctx.line_to(860, 120); ctx.stroke(); ctx.set_dash([])
        chip(ctx, 550, 40, 'täglicher Kontakt', TEAL if br < 0.5 else RED, da, 24)
    tb, tw = c('briefe'), c('wochenlang')
    ba = appear(t, tb - 0.3, 0.4)
    if ba > 0:
        seg(ctx, 150, 450, 950, 450, '#3a4352', ba, 5)
        p = clamp((t - tb) / 6.0)
        envelope(ctx, lerp(150, 950, p), 410, 0.55, '#f2f0ea', ba)
        for k in range(4):
            x = lerp(150, 950, (k + 1) / 5)
            circle(ctx, x, 450, 9, AMBER if p > (k + 1) / 5 else '#3a4352', ba)
            text(ctx, f'Woche {k + 1}', x, 495, 22, GRAY, ba * appear(t, tw + k * 0.3, 0.3), bold=True, align='center')
    tg, tte = c('auslandsgespräche'), c('teuer')
    ga = appear(t, tg - 0.3, 0.4)
    if ga > 0:
        panel(ctx, 60, 560, 440, 230, 22, PANEL, LINE, ga)
        icon(ctx, 'phone_old', 170, 670, 0.6, '#e8edf3', ga, t)
        text(ctx, 'Auslands-', 260, 650, 28, '#e8edf3', ga, bold=True)
        text(ctx, 'gespräch', 260, 690, 28, '#e8edf3', ga, bold=True)
        chip(ctx, 340, 745, '€ € €  teuer', RED, appear(t, tte, 0.3), 24)
    tf = c('fernbeziehungen')
    fa = appear(t, tf - 0.3, 0.4)
    if fa > 0:
        sp = ease((t - c('aus', 1) + 0.2) / 0.6) if True else 0
        for sd in (-1, 1):
            ctx.save(); ctx.translate(800 + sd * 30 * sp, 670); ctx.rotate(sd * 0.25 * sp)
            ctx.rectangle(-100 if sd < 0 else 0, -120, 100, 240); ctx.clip()
            icon(ctx, 'heart', 0, 0, 0.9, RED, fa, t)
            ctx.restore()
        text(ctx, 'Fernbeziehungen', 800, 800, 26, GRAY, fa, bold=True, align='center')


# ------------------------------------------------------------ 50 Landwirtschaft
def tractor(ctx, x, y, s, col, a, modern=True, t=0.0):
    """(x, y) = Boden unter der Mitte."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -110, -110, 170, 60, 10); setc(ctx, col, a); ctx.fill()
    if modern:
        rrect(ctx, -110, -200, 110, 95, 10); setc(ctx, col, a); ctx.fill()
        rrect(ctx, -98, -188, 86, 70, 6); setc(ctx, '#9fd3ff', 0.5 * a); ctx.fill()
    else:
        seg(ctx, -70, -110, -70, -150, '#2a3140', a, 6)
        rrect(ctx, -95, -160, 50, 14, 4); setc(ctx, '#2a3140', a); ctx.fill()
        seg(ctx, 30, -110, 30, -165, '#4a5363', a, 8)
    for (wx, wr) in ((-75, 60), (50, 35)):
        circle(ctx, wx, -wr, wr, '#1b2130', a)
        circle(ctx, wx, -wr, wr * 0.45, '#9aa4b2', a)
        for k in range(6):
            an = k * math.pi / 3 - t * 2
            seg(ctx, wx + math.cos(an) * wr * 0.55, -wr + math.sin(an) * wr * 0.55, wx + math.cos(an) * wr * 0.9,
                -wr + math.sin(an) * wr * 0.9, '#3a4352', a, 4)
    ctx.restore()


def s050(ctx, t, c):
    tm, ts = c('moderne'), c('software')
    ma = appear(t, tm - 0.3, 0.4)
    if ma > 0:
        tractor(ctx, 220, 340, 1.4, '#2a9d4f', ma)
        bp = pop(t, ts - 0.1, 0.4)
        if bp > 0:
            ctx.save(); ctx.translate(300, 70); ctx.scale(bp, bp)
            panel(ctx, -140, -40, 280, 80, 14, '#1b2130', RED, clamp(bp))
            text(ctx, 'Update erforderlich', 0, 10, 24, RED, clamp(bp), bold=True, align='center')
            ctx.restore()
        tr = c('melkroboter')
        ra = appear(t, tr - 0.2, 0.3)
        seg(ctx, 420, 340, 420, 230, '#9aa4b2', ra, 12); seg(ctx, 420, 230, 480, 180, '#9aa4b2', ra, 10)
        seg(ctx, 480, 180, 520, 220, '#9aa4b2', ra, 8); circle(ctx, 420, 230, 12, '#e8edf3', ra); circle(ctx, 480, 180, 10, '#e8edf3', ra)
        text(ctx, 'Melkroboter', 460, 380, 22, GRAY, ra, bold=True, align='center')
        tw = c('welt')
        badge(ctx, 'x', 350, 150, 0.5 * pop(t, tw, 0.4), clamp((t - tw) / 0.2))
        badge(ctx, 'x', 510, 160, 0.4 * pop(t, tw + 0.2, 0.4), clamp((t - tw - 0.2) / 0.2))
    tsc = c('scheunen')
    ba = appear(t, c('landwirte') - 0.3, 0.4)
    if ba > 0:
        bx, by = 830, 380
        poly(ctx, [(bx - 200, by), (bx - 200, by - 200), (bx, by - 300), (bx + 200, by - 200), (bx + 200, by)])
        setc(ctx, '#8a3b2b', ba); ctx.fill()
        rrect(ctx, bx - 120, by - 190, 240, 190, 2); setc(ctx, '#1b120b', ba); ctx.fill()
        do = ease((t - tsc + 0.4) / 0.8)
        for sd in (-1, 1):
            w = 120 * (1 - 0.85 * do)
            x0 = bx - 120 if sd < 0 else bx + 120 - w
            ctx.rectangle(x0, by - 190, w, 190); setc(ctx, '#a84a35', ba); ctx.fill()
        q = ease((t - tsc) / 1.4)
        if q > 0:
            tractor(ctx, lerp(bx, bx - 40, q), by, lerp(0.6, 1.0, q), '#c0392b', ba, False, t * q)
        text(ctx, 'ältere Maschinen', bx, by + 45, 24, GRAY, appear(t, tsc + 0.5, 0.3), bold=True, align='center')
    te, tsi, tre = c('erträge'), c('sinken'), c('reichen')
    ea = appear(t, te - 0.3, 0.4)
    if ea > 0:
        panel(ctx, 60, 480, 980, 310, 22, '#141924', '#2c3442', ea)
        text(ctx, 'Ernte (fiktiv)', 100, 535, 26, GRAY, ea, bold=True)
        for k, (lab, v, col) in enumerate((('vorher', 100, '#6b7585'), ('jetzt', 78, AMBER))):
            y = 580 + k * 90
            text(ctx, lab, 100, y + 36, 30, '#e8edf3', ea, bold=True)
            vv = v if k == 0 else lerp(100, v, ease((t - tsi) / 0.8))
            rrect(ctx, 260, y, 7 * vv * ea, 50, 10); setc(ctx, col, ea); ctx.fill()
        bx_ = 260 + 7 * 72
        ctx.set_dash([10, 8]); seg(ctx, bx_, 560, bx_, 760, TEAL, appear(t, tre - 0.6, 0.3), 4, cairo.LINE_CAP_BUTT); ctx.set_dash([])
        text(ctx, 'Bedarf', bx_, 785, 24, TEAL, appear(t, tre - 0.6, 0.3), bold=True, align='center')
        badge(ctx, 'ok', 970, 640, 0.7 * pop(t, tre, 0.4), clamp((t - tre) / 0.2))
        text(ctx, 'reicht', 1010, 745, 30, TEAL, appear(t, tre, 0.3), bold=True, align='right')


# ------------------------------------------------------------ 51 Versorgung auf Papier
CARE = [100, 100, 99, 92, 80, 74, 72, 72, 72.5, 72, 72]


def s051(ctx, t, c):
    tk, tp = c('kliniken'), c('papier')
    ka = appear(t, tk - 0.3, 0.4)
    icon(ctx, 'hospital', 120, 140, 0.9, '#e8edf3', ka, t)
    pa = appear(t, tp - 0.2, 0.3)
    for k in range(3):
        formstack(ctx, 280 + k * 70, 150, 0.55, 3 + k, pa, 'Akte')
    tm, tf = c('medikamente'), c('fehlen')
    ma = appear(t, tm - 0.3, 0.4)
    if ma > 0:
        panel(ctx, 580, 40, 480, 260, 16, '#232a38', '#3a4352', ma)
        text(ctx, 'Medikamente', 820, 85, 26, GRAY, ma, bold=True, align='center')
        for r_ in range(2):
            seg(ctx, 600, 190 + r_ * 90, 1040, 190 + r_ * 90, '#4a5363', ma, 5)
            for k in range(6):
                x = 615 + k * 72
                miss = (r_ * 6 + k) % 3 != 0
                q = ease((t - tf - (r_ * 6 + k) * 0.06) / 0.3) if miss else 0
                ctx.set_dash([6, 5]); rrect(ctx, x, 120 + r_ * 90, 56, 66, 6); setc(ctx, '#4a5363', ma * q); ctx.set_line_width(2); ctx.stroke(); ctx.set_dash([])
                rrect(ctx, x, 120 + r_ * 90 + q * 30, 56, 66, 6); setc(ctx, ('#e8edf3', '#9fd3ff', '#ffcf66')[k % 3], ma * (1 - q)); ctx.fill()
    tn = c('nachschlagen')
    na = appear(t, c('wissen') - 0.3, 0.4)
    if na > 0:
        panel(ctx, 60, 300, 480, 90, 45, '#1b2130', '#4a5363', na)
        text(ctx, typed('Dosierung seltene Krankheit', clamp((t - c('wissen')) / 1.2)), 110, 357, 26, '#9aa4b2', na)
        badge(ctx, 'x', 500, 300, 0.5 * pop(t, tn, 0.4), clamp((t - tn) / 0.2))
    ts, tst = c('schlechter'), c('stabil')
    ca = appear(t, ts - 0.6, 0.4)
    linechart(ctx, 60, 490, 1040, 740, CARE, ease((t - ts + 0.5) / 2.5), AMBER if t < tst else TEAL,
              'Versorgung (fiktiv)', 'vorher', 'Jahr 1', 115, ca)
    if t > tst:
        chip(ctx, 900, 585, 'stabil', TEAL, appear(t, tst, 0.3), 30)


# ------------------------------------------------------------ 52 Bibliotheken
def unibld(ctx, x, y, s, a):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    poly(ctx, [(-120, 0), (0, -70), (120, 0)]); setc(ctx, '#9aa4b2', a); ctx.fill()
    for k in range(4):
        ctx.rectangle(-95 + k * 56, 15, 24, 120); ctx.fill()
    ctx.rectangle(-120, 135, 240, 18); ctx.fill()
    text(ctx, 'UNI', 0, -15, 30, BGC, a, bold=True, align='center', spacing=4)
    ctx.restore()


BOOKC = ['#e76f51', '#2a9d8f', '#e9c46a', '#6d8ed4', '#c77dff', '#8ab17d', '#f4a261']


def s052(ctx, t, c):
    tr = c('regal')
    sa = appear(t, tr - 0.5, 0.4)
    if sa > 0:
        panel(ctx, 40, 40, 560, 400, 10, '#2a1d12', '#5a3e2b', sa, 8)
        rr = R(52)
        for sh in range(3):
            y = 160 + sh * 120
            seg(ctx, 50, y, 590, y, '#5a3e2b', sa, 10, cairo.LINE_CAP_BUTT)
            x = 65
            k = 0
            while x < 570:
                w = rr.uniform(18, 34); h = rr.uniform(70, 100)
                p = ease((t - tr + 0.3 - (sh * 18 + k) * 0.03) / 0.3)
                if p > 0:
                    rrect(ctx, x, y - h * p - 4, w - 3, h * p, 3); setc(ctx, BOOKC[(sh * 7 + k) % 7], sa); ctx.fill()
                x += w; k += 1
    tl = c('lexika')
    la = pop(t, tl - 0.1, 0.5)
    if la > 0:
        ctx.save(); ctx.translate(320, 478); ctx.scale(la, la)
        chip(ctx, 0, 0, 'Lexika · Fachbücher', AMBER, clamp(la), 26)
        ctx.restore()
    to = c('öffnungszeiten')
    oa = appear(t, to - 0.4, 0.4)
    if oa > 0:
        panel(ctx, 660, 60, 400, 300, 18, '#e8edf3', '#9aa4b2', oa, 3)
        text(ctx, 'BIBLIOTHEK', 860, 120, 30, '#1d1f24', oa, bold=True, align='center', spacing=3)
        text(ctx, 'geöffnet', 860, 170, 24, '#555555', oa, align='center')
        cl = lerp(18, 22, ease((t - to) / 1.0))
        text(ctx, f'8 – {cl:.0f} Uhr', 860, 250, 52, '#1d1f24', oa, bold=True, align='center')
        if t > to + 0.3:
            text(ctx, 'verlängert', 860, 320, 28, '#2a9d4f', appear(t, to + 0.3, 0.3), bold=True, align='center')
    tu, tp = c('universitäten'), c('post')
    ua = appear(t, tu - 0.3, 0.4)
    if ua > 0:
        unibld(ctx, 120, 620, 0.9, ua)
        unibld(ctx, 560, 620, 0.9, ua)
        if t > tp - 0.2:
            for k in range(2):
                q = ((t - tp) * 0.45 + k * 0.5) % 1
                dirn = 1 if k == 0 else -1
                x = lerp(220, 460, q) if dirn > 0 else lerp(460, 220, q)
                envelope(ctx, x, 560 - math.sin(q * math.pi) * 60, 0.45, AMBER, appear(t, tp - 0.2, 0.3))
        text(ctx, 'Forschung per Post', 340, 800, 26, GRAY, appear(t, tp, 0.3), bold=True, align='center')
    tk = c('konferenzen')
    ka = appear(t, tk - 0.3, 0.4)
    if ka > 0:
        poly(ctx, [(880, 560), (960, 560), (950, 640), (890, 640)]); setc(ctx, '#5a3e2b', ka); ctx.fill()
        bust(ctx, 920, 555, 1.3, '#e8edf3', ka)
        rrect(ctx, 760, 470, 320, 60, 6); setc(ctx, '#2a3140', ka); ctx.fill()
        text(ctx, 'KONFERENZ', 920, 510, 24, AMBER, ka, bold=True, align='center', spacing=3)
        for k in range(5):
            bust(ctx, 790 + k * 65, 790, 1.0, '#6b7585', appear(t, tk + k * 0.1, 0.3))


ANIM = {45: s045, 46: s046, 47: s047, 48: s048, 49: s049, 50: s050, 51: s051, 52: s052}
