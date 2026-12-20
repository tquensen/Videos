"""Kapitel 6: Die Jahre danach (Abschnitte 54–62). Bühne 1100×820."""
from qhelp import *
from k1 import R, factory, radio
from k3 import envelope
from k4 import newspaper
from k5 import tractor

ECON = [100, 72, 63, 60, 61, 63, 64.5, 65, 65.5, 65.5, 66]


# ------------------------------------------------------------ 54 Die neue Wirtschaft
def s054(ctx, t, c):
    tt = c('tiefpunkt')
    ca = appear(t, 0.1, 0.4)
    prog = ease((t - tt + 1.2) / 4.0)
    ctx.set_dash([10, 8]); seg(ctx, 60, 400 - 290 * 100 / 115, 1040, 400 - 290 * 100 / 115, '#6b7585', 0.7 * ca, 3, cairo.LINE_CAP_BUTT); ctx.set_dash([])
    text(ctx, 'vorher', 1040, 400 - 290 * 100 / 115 - 12, 22, '#6b7585', ca, bold=True, align='right')
    linechart(ctx, 60, 110, 1040, 400, ECON, prog, AMBER, 'Wirtschaft (fiktiv)', 'Jahr 0', 'Jahr 2', 115, ca)
    ta = appear(t, tt + 0.2, 0.3)
    if ta > 0:
        x = 60 + 980 * 3 / 10; y = 400 - 290 * 60 / 115
        circle(ctx, x, y, 9, RED, ta)
        chip(ctx, x, y + 50, 'Tiefpunkt', RED, ta, 24)
    tn = c('niveau')
    chip(ctx, 880, 270, 'niedrigeres Niveau', AMBER, appear(t, tn - 0.1, 0.3), 24)
    tp = c('näher')
    pa = appear(t, c('produziert') - 0.3, 0.4)
    if pa > 0:
        factory(ctx, 140, 720, 0.8, '#e8edf3', pa)
        q = ease((t - tp) / 0.8)
        hx = lerp(500, 300, q)
        for k in range(3): house(ctx, hx + k * 70, 720, 55, 60, '#2a3140', '#3a4352', pa)
        ctx.set_dash([8, 8]); seg(ctx, 220, 745, hx + 90, 745, AMBER, pa, 4); ctx.set_dash([])
        text(ctx, f'{lerp(800, 30, q):.0f} km', (220 + hx + 90) / 2, 790, 26, AMBER, pa, bold=True, align='center')
    for k, (lab, key, col, bd) in enumerate((('teurer', 'teurer', RED, '!'), ('langsamer', 'langsamer', RED, '!'),
                                              ('verlässlicher', 'verlässlicher', TEAL, 'ok'))):
        y = 500 + k * 100
        tk = c(key)
        a = appear(t, tk - 0.15, 0.3)
        panel(ctx, 640, y - 40, 400, 80, 18, PANEL, col, a)
        text(ctx, lab, 700, y + 11, 32, col, a, bold=True)
        badge(ctx, bd, 990, y - 20, 0.5 * pop(t, tk, 0.4), clamp((t - tk) / 0.2))


# ------------------------------------------------------------ 55 Neue Mobilität
def train(ctx, x, y, a):
    for k in range(3):
        bx = x + k * 210
        rrect(ctx, bx, y - 90, 200, 80, 14 if k == 0 else 6); setc(ctx, '#c0392b' if k == 0 else '#9aa4b2', a); ctx.fill()
        for j in range(4):
            rrect(ctx, bx + 15 + j * 45, y - 78, 32, 30, 4); setc(ctx, '#1b2130', a); ctx.fill()
        circle(ctx, bx + 40, y - 6, 12, '#2a3140', a); circle(ctx, bx + 160, y - 6, 12, '#2a3140', a)


def semaphore(ctx, x, y, up, a):
    seg(ctx, x, y, x, y - 200, '#9aa4b2', a, 8)
    ang = lerp(0, -0.8, up)
    ctx.save(); ctx.translate(x, y - 180); ctx.rotate(ang)
    rrect(ctx, 0, -10, 110, 20, 6); setc(ctx, RED, a); ctx.fill()
    rrect(ctx, 80, -10, 14, 20, 2); setc(ctx, '#e8edf3', a); ctx.fill()
    ctx.restore()
    circle(ctx, x, y - 180, 10, '#e8edf3', a)


def s055(ctx, t, c):
    tw = c('weniger')
    ca = appear(t, c('autos') - 0.6, 0.4)
    for k in range(10):
        fade = k >= 3 and t > tw + (k - 3) * 0.08
        a = ca * (1 - 0.8 * appear(t, tw + (k - 3) * 0.08, 0.3) if fade else ca)
        icon(ctx, 'car', 80 + k * 105, 100, 0.42, '#e8edf3' if not fade else '#4a5363', a, t)
    chip(ctx, 550, 190, 'deutlich weniger Autos', RED, appear(t, tw, 0.3), 26)
    chip(ctx, 300, 30, 'Ersatzteile knapp', GRAY, appear(t, c('ersatzteile'), 0.3), 22)
    chip(ctx, 800, 30, 'Treibstoff knapp', GRAY, appear(t, c('treibstoff'), 0.3), 22)
    tf, tg = c('fahrräder'), c('fahrgemeinschaften')
    fa = appear(t, tf - 0.3, 0.4)
    if fa > 0:
        seg(ctx, 20, 420, 1080, 420, '#3a4352', fa, 5)
        for k in range(4):
            x = 60 + ((t * 90 + k * 260) % 1060)
            icon(ctx, 'bike', x, 380, 0.42, ('#e8edf3', AMBER, TEAL, '#9aa4b2')[k], fa, t)
        text(ctx, 'Fahrräder', 100, 470, 26, GRAY, fa, bold=True)
    ga = appear(t, tg - 0.2, 0.4)
    if ga > 0:
        panel(ctx, 720, 215, 340, 105, 20, PANEL, AMBER, ga)
        icon(ctx, 'car', 790, 260, 0.45, '#e8edf3', ga, t)
        for k in range(4): circle(ctx, 880 + k * 40, 250, 13, AMBER, ga)
        text(ctx, 'Fahrgemeinschaft', 940, 302, 22, AMBER, ga, bold=True, align='center')
    tb, ts = c('bahnen'), c('signaltechnik')
    ba = appear(t, tb - 0.3, 0.4)
    if ba > 0:
        seg(ctx, 20, 740, 1080, 740, '#6b7585', ba, 5)
        for k in range(22): seg(ctx, 30 + k * 50, 735, 30 + k * 50, 755, '#4a5363', ba, 6, cairo.LINE_CAP_BUTT)
        up = ease((t - ts) / 0.6)
        semaphore(ctx, 980, 735, up, ba)
        x = lerp(-640, 320, ease((t - tb) / 2.5)) + 200 * ease((t - ts - 0.6) / 2.0)
        ctx.save(); ctx.rectangle(0, 500, 940, 300); ctx.clip()
        train(ctx, x, 730, ba)
        ctx.restore()
        chip(ctx, 900, 790, 'analoge Signale', TEAL, appear(t, ts, 0.3), 24)


# ------------------------------------------------------------ 56 Wer kontrolliert die Information?
CROWD = [(560 + (k % 8) * 62, 100 + (k // 8) * 85) for k in range(32)]


def s056(ctx, t, c):
    tw, tb = c('wenige'), c('bestimmen')
    sa = appear(t, tw - 0.3, 0.4)
    icon(ctx, 'antenna', 140, 130, 0.8, '#e8edf3', sa, t)
    text(ctx, 'Sender', 140, 230, 24, GRAY, sa, bold=True, align='center')
    icon(ctx, 'newspaper', 140, 320, 0.7, '#e8edf3', sa, t)
    text(ctx, 'Zeitung', 140, 410, 24, GRAY, sa, bold=True, align='center')
    ca = appear(t, tw - 0.1, 0.5)
    lp = ease((t - tb + 0.2) / 0.9)
    for k, (x, y) in enumerate(CROWD):
        src = (140, 130) if k % 2 == 0 else (140, 320)
        if lp > 0:
            seg(ctx, src[0] + 70, src[1], lerp(src[0] + 70, x, lp), lerp(src[1], y - 30, lp), AMBER, 0.25 * ca, 2)
        bust(ctx, x, y, 0.8, AMBER if lp >= 1 else '#6b7585', ca)
    chip(ctx, 780, 460, 'alle erfahren dasselbe', AMBER, appear(t, tb + 0.6, 0.3), 24)
    tf, tg = c('falschmeldungen'), c('gegenstimmen')
    for k, (lab, tk, col) in enumerate((('Falschmeldung', tf, RED), ('Gegenstimme', tg, TEAL))):
        y = 600 + k * 110
        a = appear(t, tk - 0.3, 0.4)
        if a <= 0: continue
        seg(ctx, 60, y + 30, 1040, y + 30, '#2c3442', a, 4)
        ghost = lerp(60, 1040, clamp((t - tk) / 0.6))
        ctx.set_dash([6, 8]); seg(ctx, 60, y + 30, ghost, y + 30, '#6b7585', 0.6 * a, 3); ctx.set_dash([])
        text(ctx, 'früher', ghost, y + 60, 20, '#6b7585', a * clamp((t - tk) / 0.6), bold=True, align='center')
        x = lerp(140, 520, clamp((t - tk) / 6.0))
        bubble(ctx, x - 120, y - 30, 240, 56, col, a, 'left')
        text(ctx, lab, x, y + 7, 24, col, a, bold=True, align='center')
    text(ctx, 'langsamer', 1040, 560, 26, GRAY, appear(t, c('langsamer') - 0.1, 0.3), bold=True, align='right')


# ------------------------------------------------------------ 57 Demokratie ohne Netz
def s057(ctx, t, c):
    tg = c('gewählt')
    ba = appear(t, tg - 0.3, 0.4)
    if ba > 0:
        rrect(ctx, 110, 230, 300, 200, 10); setc(ctx, '#e8edf3', ba); ctx.fill()
        rrect(ctx, 190, 222, 140, 16, 4); setc(ctx, '#1b2130', ba); ctx.fill()
        text(ctx, 'WAHLURNE', 260, 350, 28, '#1d1f24', ba, bold=True, align='center', spacing=3)
        for k in range(3):
            q = clamp((t - tg - k * 0.9) / 0.9)
            if 0 < q < 1:
                ctx.save(); ctx.rectangle(0, 0, 1100, 230); ctx.clip()
                paper(ctx, 260, lerp(60, 250, q), 90, 120, 1, 0, '#f2ecd9')
                setc(ctx, '#1d3a6b', 1); ctx.set_line_width(4); ctx.new_path()
                yy = lerp(60, 250, q)
                ctx.move_to(240, yy - 10); ctx.line_to(255, yy + 5); ctx.line_to(280, yy - 25); ctx.stroke()
                ctx.restore()
        chip(ctx, 260, 480, 'auf Papier, wie vorher', TEAL, appear(t, c('papier') - 0.1, 0.3), 24)
    venues = [('board', 'Säle', 'sälen'), ('newspaper', 'Zeitungen', 'zeitungen'), ('radio', 'Rundfunk', 'rundfunk')]
    for k, (ic, lab, key) in enumerate(venues):
        y = 90 + k * 110
        tk = c(key)
        a = appear(t, tk - 0.2, 0.3)
        panel(ctx, 620, y - 45, 420, 90, 18, PANEL, LINE, a)
        icon(ctx, ic, 680, y, 0.42, '#e8edf3', a, t)
        text(ctx, lab, 740, y + 11, 30, '#e8edf3', a, bold=True)
    text(ctx, 'Debatten', 830, 30, 26, GRAY, appear(t, c('debatten') - 0.1, 0.3), bold=True, align='center')
    tz, th = c('zugang'), c('gehört')
    za = appear(t, tz - 0.4, 0.4)
    if za > 0:
        rrect(ctx, 560, 470, 240, 330, 6); setc(ctx, '#3a2a1e', za); ctx.fill()
        rrect(ctx, 580, 490, 200, 310, 4); setc(ctx, '#ffcf66', 0.25 * za); ctx.fill()
        for k in range(3): bust(ctx, 620 + k * 60, 790, 1.0, AMBER, za)
        bust(ctx, 940, 790, 1.8, '#4a5363', za)
        bubble(ctx, 870, 560, 150, 70, '#4a5363', za, 'left')
        text(ctx, '…', 945, 605, 40, '#6b7585', za, bold=True, align='center')
        badge(ctx, 'x', 1000, 545, 0.45 * pop(t, th, 0.4), clamp((t - th) / 0.2))
        text(ctx, 'kein Zugang', 940, 520, 24, RED, appear(t, th, 0.3), bold=True, align='center')


# ------------------------------------------------------------ 58 Forschung wird langsamer
RES = [(300 + 220 * math.cos(k * 2 * math.pi / 8), 260 + 170 * math.sin(k * 2 * math.pi / 8)) for k in range(8)]


def s058(ctx, t, c):
    ti = c('isolierter')
    na = appear(t, c('austausch') - 0.6, 0.4)
    q = ease((t - ti + 0.2) / 1.0)
    pts = [(lerp(x, 300 + (x - 300) * 1.3, q), lerp(y, 260 + (y - 260) * 1.25, q)) for x, y in RES]
    for i in range(8):
        for j in range(i + 1, 8):
            seg(ctx, *pts[i], *pts[j], TEAL, 0.35 * na * (1 - q), 2)
    for k, (x, y) in enumerate(pts):
        circle(ctx, x, y, 34, PANEL, na); ctx.new_path()
        setc(ctx, TEAL if q < 0.5 else '#6b7585', na); ctx.set_line_width(3); ctx.arc(x, y, 34, 0, 6.3); ctx.stroke()
        bust(ctx, x, y + 24, 0.55, '#e8edf3', na)
    chip(ctx, 300, 260, 'weltweiter Austausch' if q < 0.5 else 'isoliert', TEAL if q < 0.5 else GRAY, na, 24)
    tf, tk = c('fachzeitschriften'), c('konferenzen')
    fa = appear(t, tf - 0.2, 0.3)
    if fa > 0:
        for k in range(3):
            ctx.save(); ctx.translate(800 + k * 30, 200 - k * 15); ctx.rotate(-0.05 + k * 0.04)
            rrect(ctx, -90, -120, 180, 240, 4); setc(ctx, ('#2a4c8a', '#8a3b2b', '#2a6b4c')[k], fa); ctx.fill()
            text(ctx, 'JOURNAL', 0, -70, 22, '#ffffff', fa, bold=True, align='center', spacing=2)
            ctx.restore()
        text(ctx, 'Fachzeitschriften', 830, 380, 24, GRAY, fa, bold=True, align='center')
    chip(ctx, 830, 430, 'Konferenzen', AMBER, appear(t, tk - 0.1, 0.3), 24)
    tm, tv = c('monaten'), c('verzögerung')
    ma = appear(t, tm - 0.6, 0.4)
    if ma > 0:
        panel(ctx, 60, 540, 980, 250, 22, '#141924', '#2c3442', ma)
        text(ctx, 'Ergebnis', 110, 610, 26, '#e8edf3', ma, bold=True)
        text(ctx, 'bekannt', 990, 610, 26, '#e8edf3', ma, bold=True, align='right')
        months = ['Jan', 'Feb', 'Mär', 'Apr', 'Mai', 'Jun', 'Jul']
        p = clamp((t - tm + 0.3) / 2.5)
        seg(ctx, 120, 680, 980, 680, '#3a4352', ma, 6)
        for k, m in enumerate(months):
            x = lerp(120, 980, k / 6)
            on = p >= k / 6
            circle(ctx, x, 680, 11, AMBER if on else '#3a4352', ma)
            text(ctx, m, x, 735, 24, AMBER if on else '#6b7585', ma, bold=True, align='center')
        seg(ctx, 120, 680, lerp(120, 980, p), 680, AMBER, ma, 6)
        text(ctx, 'früher: Tage', 120, 775, 22, '#6b7585', appear(t, tv, 0.3), bold=True)


# ------------------------------------------------------------ 59 Kultur wird wieder live
def vinyl(ctx, x, y, r, t, a):
    circle(ctx, x, y, r, '#111111', a)
    for k in range(4):
        setc(ctx, '#2a2a2a', a); ctx.set_line_width(2); ctx.new_path(); ctx.arc(x, y, r * (0.5 + k * 0.12), 0, 6.3); ctx.stroke()
    circle(ctx, x, y, r * 0.32, RED, a)
    an = t * 3
    seg(ctx, x + math.cos(an) * r * 0.1, y + math.sin(an) * r * 0.1, x + math.cos(an) * r * 0.3, y + math.sin(an) * r * 0.3, '#ffffff', a, 3)
    circle(ctx, x, y, 5, '#e8edf3', a)


def cassette(ctx, x, y, s, t, a):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -90, -58, 180, 116, 10); setc(ctx, '#2f3848', a); ctx.fill()
    rrect(ctx, -70, -45, 140, 40, 4); setc(ctx, '#e9c46a', a); ctx.fill()
    for sx in (-40, 40):
        circle(ctx, sx, 15, 18, '#e8edf3', a); circle(ctx, sx, 15, 7, '#2f3848', a)
        an = t * 4
        for k in range(3):
            seg(ctx, sx, 15, sx + math.cos(an + k * 2.1) * 14, 15 + math.sin(an + k * 2.1) * 14, '#2f3848', a, 3)
    ctx.restore()


def cd(ctx, x, y, r, a):
    circle(ctx, x, y, r, '#c9d3e0', a)
    ctx.save(); ctx.new_path(); ctx.arc(x, y, r, 0, 6.3); ctx.clip()
    for k, col in enumerate(('#9fd3ff', '#c77dff', '#ffcf66')):
        setc(ctx, col, 0.35 * a); ctx.new_path(); ctx.move_to(x, y); ctx.arc(x, y, r, -0.6 + k * 0.4, -0.3 + k * 0.4); ctx.fill()
    ctx.restore()
    circle(ctx, x, y, r * 0.18, BGC, a)


def s059(ctx, t, c):
    tix = [('Konzert', 'konzerte'), ('Theater', 'theater'), ('Kino', 'kino'), ('Lesung', 'lesungen')]
    ta = c('ausverkauft')
    for k, (lab, key) in enumerate(tix):
        x, y = 60 + (k % 2) * 260, 60 + (k // 2) * 160
        tk = c(key)
        a = appear(t, tk - 0.2, 0.3)
        if a <= 0: continue
        rrect(ctx, x, y, 230, 135, 10); setc(ctx, '#e9c46a', a); ctx.fill()
        circle(ctx, x, y + 50, 14, BGC, a); circle(ctx, x + 230, y + 50, 14, BGC, a)
        text(ctx, 'TICKET', x + 115, y + 40, 18, '#5a3e1a', a, bold=True, align='center', spacing=3)
        text(ctx, lab, x + 115, y + 78, 30, '#2a1d05', a, bold=True, align='center')
        stamp_mark(ctx, x + 115, y + 112, 'AUSVERKAUFT', t, ta + k * 0.15, RED, -0.06, 17)
    tp, tk_, tc = c('platten'), c('kassetten'), c('cds')
    vinyl(ctx, 700, 150, 100 * pop(t, tp - 0.1, 0.5), t, appear(t, tp - 0.1, 0.3))
    cassette(ctx, 900, 110, 0.9 * pop(t, tk_ - 0.1, 0.5), t, appear(t, tk_ - 0.1, 0.3))
    cd(ctx, 960, 270, 70 * pop(t, tc - 0.1, 0.5), appear(t, tc - 0.1, 0.3))
    text(ctx, 'gekauft, nicht gestreamt', 830, 380, 24, GRAY, appear(t, c('gekauft') - 0.1, 0.3), bold=True, align='center')
    tb = c('bands')
    ka = appear(t, c('kneipen') - 0.3, 0.4)
    if ka > 0:
        rrect(ctx, 60, 450, 980, 350, 16); setc(ctx, '#1d1510', ka); ctx.fill()
        rrect(ctx, 240, 700, 620, 40, 4); setc(ctx, '#5a3e2b', ka); ctx.fill()
        ba = appear(t, tb - 0.2, 0.4)
        for k, col in enumerate((AMBER, TEAL, '#e76f51')):
            x = 350 + k * 200
            setc(ctx, '#ffe2a0', 0.12 * ba); poly(ctx, [(x - 30, 460), (x + 30, 460), (x + 110, 700), (x - 110, 700)]); ctx.fill()
            bob = math.sin(t * 6 + k) * 6 * ba
            bust(ctx, x, 700 + bob, 1.6, col, ba)
        for k in range(5):
            q = ((t - tb) * 0.4 + k / 5) % 1
            if t > tb:
                icon(ctx, 'music', 300 + k * 130 + math.sin(q * 6) * 20, 680 - q * 200, 0.3, '#e8edf3', ba * (1 - q), t)
        text(ctx, 'lokale Bands', 550, 780, 28, AMBER, ba, bold=True, align='center')


# ------------------------------------------------------------ 60 Generation ohne Bildschirm
def s060(ctx, t, c):
    tk, te = c('kinder'), c('erzählungen')
    ka = appear(t, tk - 0.3, 0.4)
    bust(ctx, 150, 420, 3.2, '#9aa4b2', ka)
    bust(ctx, 330, 420, 2.0, AMBER, ka)
    text(ctx, 'geboren nach dem Ausfall', 330, 470, 22, AMBER, appear(t, c('geboren'), 0.3), bold=True, align='center')
    ea = appear(t, te - 0.3, 0.4)
    if ea > 0:
        bubble(ctx, 380, 60, 230, 150, GRAY, ea, 'left')
        icon(ctx, 'globe', 460, 135, 0.45, '#9aa4b2', ea, t)
        badge(ctx, '?', 545, 95, 0.55 * pop(t, te + 0.2, 0.4), clamp((t - te - 0.2) / 0.2))
        text(ctx, '„Internet?“', 495, 250, 26, GRAY, ea, bold=True, align='center')
    tb = c('brief')
    ba = appear(t, tb - 0.2, 0.3)
    if ba > 0:
        envelope(ctx, 840, 150, 1.3, '#f2f0ea', ba, -0.06)
        badge(ctx, 'ok', 940, 70, 0.6 * pop(t, tb + 0.2, 0.4), clamp((t - tb - 0.2) / 0.2))
        text(ctx, 'ganz normal', 840, 270, 28, TEAL, ba, bold=True, align='center')
    tv, tt = c('videoanruf'), c('telegramm')
    va = appear(t, tv - 0.3, 0.4)
    if va > 0:
        sx, sy, sw, sh = phone_frame(ctx, 120, 540, 150, 270, va)
        rrect(ctx, sx, sy, sw, sh, 8); setc(ctx, '#2a4c8a', va * 0.6); ctx.fill()
        bust(ctx, sx + sw / 2, sy + sh * 0.7, 1.0, '#e8edf3', va)
        text(ctx, 'Videoanruf', 195, 530, 24, GRAY, va, bold=True, align='center')
        ta = appear(t, tt - 0.4, 0.4)
        text(ctx, '≈', 400, 710, 90, AMBER, ta, bold=True, align='center')
        if ta > 0:
            ctx.save(); ctx.translate(740, 680); ctx.rotate(-0.04)
            rrect(ctx, -260, -90, 520, 180, 4); setc(ctx, '#efe6c8', ta); ctx.fill()
            text(ctx, 'TELEGRAMM', 0, -45, 28, '#5a3e1a', ta, bold=True, align='center', spacing=4)
            rrect(ctx, -220, -15, 440, 36, 2); setc(ctx, '#ffffff', ta); ctx.fill()
            text(ctx, 'ANKOMME MONTAG STOP', 0, 12, 24, '#1d1f24', ta, bold=True, align='center')
            rrect(ctx, -220, 32, 300, 36, 2); setc(ctx, '#ffffff', ta); ctx.fill()
            text(ctx, 'GRUESSE STOP', -70, 59, 24, '#1d1f24', ta, bold=True, align='center')
            ctx.restore()
            text(ctx, 'so fern wie für uns', 740, 810, 24, GRAY, ta, bold=True, align='center')


# ------------------------------------------------------------ 61 Gewinner und Verlierer
_r61 = R(61)
TOWERS = [(620 + k * 55, _r61.uniform(140, 300)) for k in range(8)]


def s061(ctx, t, c):
    tl, tm = c('ländliche'), c('metropolen')
    la = appear(t, tl - 0.3, 0.4)
    if la > 0:
        for k in range(5):
            poly(ctx, [(40, 330 + k * 18), (480, 300 + k * 18), (480, 316 + k * 18), (40, 346 + k * 18)])
            setc(ctx, ('#8ab17d', '#e9c46a')[k % 2], 0.8 * la); ctx.fill()
        house(ctx, 120, 300, 120, 90, '#8a3b2b', '#5a2a20', la)
        tractor(ctx, 380, 305, 0.45, '#c0392b', la, False, t)
        text(ctx, 'Land', 260, 440, 30, '#e8edf3', la, bold=True, align='center')
    ma = appear(t, tm - 0.3, 0.4)
    if ma > 0:
        for x, h in TOWERS:
            rrect(ctx, x, 400 - h, 48, h, 3); setc(ctx, '#2a3140', ma); ctx.fill()
            for j in range(int(h / 30)):
                setc(ctx, '#9fd3ff', 0.35 * ma); ctx.rectangle(x + 10, 400 - h + 10 + j * 30, 10, 12); ctx.rectangle(x + 28, 400 - h + 10 + j * 30, 10, 12); ctx.fill()
        icon(ctx, 'server', 1020, 110, 0.4, '#9aa4b2', ma, t)
        text(ctx, 'Metropole', 840, 440, 30, '#e8edf3', ma, bold=True, align='center')
        tb = c('besser')
        badge(ctx, 'up', 440, 160, 0.6 * pop(t, tb, 0.4), clamp((t - tb) / 0.2))
        badge(ctx, 'down', 1010, 200, 0.6 * pop(t, tm + 0.3, 0.4), clamp((t - tm - 0.3) / 0.2))
    tk, tv = c('landkarte'), c('verschiebt')
    ka = appear(t, tk - 0.4, 0.4)
    if ka > 0:
        panel(ctx, 60, 500, 980, 290, 22, '#141924', '#2c3442', ka)
        text(ctx, 'Wohlstand (fiktiv)', 100, 555, 26, GRAY, ka, bold=True)
        q = ease((t - tv) / 1.2)
        for k, (lab, v0, v1, col) in enumerate((('Land', 45, 70, TEAL), ('Metropole', 85, 55, RED))):
            y = 600 + k * 95
            v = lerp(v0, v1, q)
            text(ctx, lab, 100, y + 36, 30, '#e8edf3', ka, bold=True)
            rrect(ctx, 300, y, 7 * v, 50, 10); setc(ctx, col if q > 0 else '#6b7585', ka); ctx.fill()
        arrow(ctx, 960, 720, 960, 620, TEAL, appear(t, tv + 0.3, 0.3), 6)


# ------------------------------------------------------------ 62 Wie geht es den Menschen?
def scale_beam(ctx, x, y, tilt, a):
    seg(ctx, x, y, x, y - 170, '#9aa4b2', a, 8)
    poly(ctx, [(x - 60, y), (x + 60, y), (x + 40, y - 20), (x - 40, y - 20)]); setc(ctx, '#9aa4b2', a); ctx.fill()
    cx, cy = x, y - 170
    for sd, col, sym in ((-1, TEAL, '+'), (1, RED, '−')):
        ex = cx + sd * 200 * math.cos(tilt)
        ey = cy + sd * 200 * math.sin(tilt)
        seg(ctx, ex, ey, ex - 50, ey + 80, '#6b7585', a, 2); seg(ctx, ex, ey, ex + 50, ey + 80, '#6b7585', a, 2)
        poly(ctx, [(ex - 70, ey + 80), (ex + 70, ey + 80), (ex + 50, ey + 100), (ex - 50, ey + 100)]); setc(ctx, col, a); ctx.fill()
        text(ctx, sym, ex, ey + 70, 44, col, a, bold=True, align='center')
    seg(ctx, cx - 200 * math.cos(tilt), cy - 200 * math.sin(tilt), cx + 200 * math.cos(tilt), cy + 200 * math.sin(tilt), '#e8edf3', a, 8)
    circle(ctx, cx, cy, 12, '#e8edf3', a)


def s062(ctx, t, c):
    td, te = c('druck'), c('erreichbar')
    pa = appear(t, td - 0.4, 0.4)
    if pa > 0:
        panel(ctx, 40, 40, 500, 380, 22, PANEL, TEAL, pa)
        sx, sy, sw, sh = phone_frame(ctx, 90, 90, 130, 240, pa)
        n = int(lerp(99, 0, ease((t - te) / 1.2)))
        if n > 0:
            circle(ctx, 210, 95, 28, RED, pa)
            text(ctx, str(n), 210, 106, 26, '#ffffff', pa, bold=True, align='center')
        bust(ctx, 390, 330, 2.2, '#e8edf3', pa)
        text(ctx, 'weniger Druck', 290, 390, 28, TEAL, appear(t, td, 0.3), bold=True, align='center')
    tv = c('vermissen')
    va = appear(t, tv - 0.3, 0.4)
    if va > 0:
        panel(ctx, 580, 40, 480, 380, 22, PANEL, AMBER, va)
        circle(ctx, 820, 150, 70, '#2a3140', va)
        circle(ctx, 820, 150, 54, RED, va * 0.5)
        text(ctx, 'Knopfdruck', 820, 255, 26, GRAY, appear(t, c('knopfdruck') - 0.1, 0.3), bold=True, align='center')
        for k, (ic, lab, key) in enumerate((('book', 'Wissen', 'wissen'), ('music', 'Unterhaltung', 'unterhaltung'), ('heart', 'Kontakte', 'kontakte'))):
            x = 660 + k * 160
            a = appear(t, c(key) - 0.2, 0.3)
            icon(ctx, ic, x, 320, 0.4, '#9aa4b2', a, t)
            text(ctx, lab, x, 385, 22, '#9aa4b2', a, bold=True, align='center')
        text(ctx, 'vermissen', 820, 30, 24, AMBER, va, bold=True, align='center')
    tl, tg, ts = c('langsamer'), c('guten'), c('schlechten')
    sa = appear(t, tl - 0.3, 0.4)
    if sa > 0:
        tilt = 0.0
        if t > tg: tilt -= 0.18 * math.sin(clamp((t - tg) / 0.8) * math.pi / 2)
        if t > ts: tilt += 0.36 * (1 - math.cos(clamp((t - ts) / 1.0) * math.pi)) / 2
        tilt += 0.03 * math.sin(t * 1.5)
        scale_beam(ctx, 550, 790, tilt, sa)
        text(ctx, 'langsamer', 550, 520, 30, GRAY, appear(t, tl, 0.3), bold=True, align='center')


ANIM = {54: s054, 55: s055, 56: s056, 57: s057, 58: s058, 59: s059, 60: s060, 61: s061, 62: s062}
