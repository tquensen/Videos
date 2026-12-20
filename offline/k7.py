"""Kapitel 7: Epilog (Abschnitte 64–66; 67 steht in k1). Bühne 1100×820."""
from qhelp import *
from k1 import R, radio, banknote

_r = R(64)
NET = []
for _ in range(14):
    _a, _d = _r.uniform(0, 2 * math.pi), math.sqrt(_r.uniform(0.05, 0.85))
    NET.append((550 + math.cos(_a) * _d * 220, 630 + math.sin(_a) * _d * 135))
NET_E = [(i, j) for i in range(14) for j in range(i + 1, 14)
         if math.hypot(NET[i][0] - NET[j][0], NET[i][1] - NET[j][1]) < 150]


# ------------------------------------------------------------ 64 Und dann?
def padlock(ctx, x, y, s, col, a):
    setc(ctx, col, a); ctx.set_line_width(9 * s); ctx.new_path(); ctx.arc(x, y - 20 * s, 30 * s, math.pi, 2 * math.pi); ctx.stroke()
    seg(ctx, x - 30 * s, y - 20 * s, x - 30 * s, y, col, a, 9 * s); seg(ctx, x + 30 * s, y - 20 * s, x + 30 * s, y, col, a, 9 * s)
    rrect(ctx, x - 48 * s, y - 5 * s, 96 * s, 75 * s, 10 * s); setc(ctx, col, a); ctx.fill()
    circle(ctx, x, y + 25 * s, 9 * s, BGC, a)


def bulb(ctx, x, y, s, on, a):
    glow(ctx, x, y, 110 * s, AMBER, 0.5 * on * a)
    circle(ctx, x, y, 45 * s, '#ffe2a0' if on > 0.5 else '#4a5363', a)
    rrect(ctx, x - 20 * s, y + 38 * s, 40 * s, 30 * s, 5 * s); setc(ctx, '#9aa4b2', a); ctx.fill()


def s064(ctx, t, c):
    ti, tv = c('idee'), c('verbinden')
    ia = appear(t, ti - 0.3, 0.4)
    bulb(ctx, 550, 90, 1.0, appear(t, ti, 0.3), ia)
    va = appear(t, c('computer') - 0.3, 0.4)
    icon(ctx, 'laptop', 260, 250, 0.75, '#e8edf3', va, t)
    icon(ctx, 'laptop', 840, 250, 0.75, '#e8edf3', va, t)
    p = ease((t - tv) / 0.8)
    if p > 0:
        seg(ctx, 340, 250, lerp(340, 760, p), 250, TEAL, va, 6)
        if p >= 1:
            q = (t * 0.8) % 1
            circle(ctx, lerp(340, 760, q), 250, 9, '#e8edf3', va)
    ta = c('abschalten')
    sa = appear(t, ta - 0.4, 0.3)
    if sa > 0:
        rrect(ctx, 60, 340, 110, 60, 30); setc(ctx, '#2a3140', sa); ctx.fill()
        off = ease((t - ta) / 0.3)
        back_ = ease((t - ta - 0.7) / 0.3)
        k = off - back_
        circle(ctx, lerp(140, 90, k), 370, 24, RED if k > 0.5 else TEAL, sa)
        text(ctx, 'AUS?', 115, 440, 24, GRAY, sa, bold=True, align='center')
        badge(ctx, 'x', 165, 325, 0.45 * pop(t, ta + 0.7, 0.4), clamp((t - ta - 0.7) / 0.2))
    tn = c('netz')
    na = appear(t, tn - 0.5, 0.4)
    if na > 0:
        tk_ = c('kleiner')
        bq = ease((t - tk_) / 0.8)
        cx, cy = 550, 630
        rx, ry = lerp(470, 250, bq), lerp(190, 160, bq)
        ctx.save(); ctx.translate(cx, cy); ctx.scale(rx, ry)
        ctx.new_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        setc(ctx, '#2a3140', 0.5 * na); ctx.fill_preserve()
        tna = c('nationaler')
        ctx.set_dash([12, 10] if t > tna else [])
        setc(ctx, AMBER if t > tna else '#4a5363', na); ctx.set_line_width(4); ctx.stroke(); ctx.set_dash([])
        pe = clamp((t - tn) / 3.0)
        for k, (i, j) in enumerate(NET_E):
            if k / len(NET_E) < pe:
                seg(ctx, *NET[i], *NET[j], TEAL, 0.7 * na, 3)
        for k, (x, y) in enumerate(NET):
            circle(ctx, x, y, 9, '#e8edf3', na * appear(t, tn + k * 0.1, 0.3))
        chip(ctx, 550, 420, 'das erste neue Netz', TEAL, na, 26)
        chip(ctx, 160, 560, 'kleiner', AMBER, appear(t, tk_, 0.3), 24)
        chip(ctx, 160, 630, 'national', AMBER, appear(t, tna, 0.3), 24)
        tko = c('kontrollierter')
        ka = pop(t, tko, 0.5)
        if ka > 0:
            padlock(ctx, 860, 540, 0.9 * ka, RED, clamp(ka))
            chip(ctx, 960, 640, 'kontrollierter', RED, clamp(ka), 24)


# ------------------------------------------------------------ 65 Was bleibt
def s065(ctx, t, c):
    tm = c('möglich')
    ma = appear(t, c('leben') - 0.3, 0.4)
    if ma > 0:
        panel(ctx, 40, 40, 1020, 140, 24, PANEL, TEAL if t > tm else LINE, ma)
        text(ctx, 'Leben ohne Internet:', 100, 128, 40, '#e8edf3', ma, bold=True)
        text(ctx, 'möglich', 560, 128, 48, TEAL, appear(t, tm - 0.1, 0.3), bold=True)
        badge(ctx, 'ok', 970, 70, 0.8 * pop(t, tm, 0.4), clamp((t - tm) / 0.2))
    tu = c('übergang')
    ua = appear(t, tu - 0.3, 0.4)
    if ua > 0:
        text(ctx, 'Der Übergang', 60, 260, 30, GRAY, ua, bold=True)
        # steiler Weg
        ctx.new_path(); ctx.move_to(60, 500)
        for k in range(40):
            x = 60 + k * 25
            y = 500 - 180 / (1 + math.exp(-(x - 560) / 60)) + 8 * math.sin(k * 1.7)
            ctx.line_to(x, y)
        p = ease((t - tu) / 1.2)
        setc(ctx, '#6b7585', ua); ctx.set_line_width(6); ctx.stroke()
        for k, (lab, key, x) in enumerate((('hart', 'hart', 200), ('teuer', 'teuer', 520), ('gefährlich', 'gefährlich', 860))):
            tk = c(key)
            pa = pop(t, tk - 0.1, 0.45)
            if pa <= 0: continue
            ctx.save(); ctx.translate(x, 300 + (k == 0) * 60); ctx.scale(pa, pa)
            chip(ctx, 0, 0, lab, RED, clamp(pa), 30)
            ctx.restore()
    ts, ta = c('stärksten'), c('angewiesen')
    sa = appear(t, ts - 0.4, 0.4)
    if sa > 0:
        arrow(ctx, 80, 780, 1040, 780, '#6b7585', sa, 4)
        text(ctx, 'abhängig von vernetzten Systemen', 1040, 815, 22, GRAY, sa, bold=True, align='right')
        for k in range(10):
            x = 120 + k * 95
            hit = k / 9
            col = '#6b7585' if t < ta else ('#6b7585' if hit < 0.5 else (AMBER if hit < 0.8 else RED))
            s_ = 1.0 + 0.5 * hit * appear(t, ta, 0.5)
            bust(ctx, x, 740, s_, col, sa * appear(t, ts - 0.4 + k * 0.05, 0.3))
        chip(ctx, 900, 590, 'am stärksten betroffen', RED, appear(t, ta, 0.3), 24)


# ------------------------------------------------------------ 66 Und du?
CHECK = [('cash', 'Bargeld zu Hause', 'bargeld'), ('notebook', 'Telefonnummern auf Papier', 'telefonnummern'),
         ('radio', 'Radio mit Batterien', 'radio')]


def s066(ctx, t, c):
    td = c('du')
    p = pop(t, td - 0.3, 0.5)
    if p > 0:
        ctx.save(); ctx.translate(250, 160); ctx.scale(p, p)
        text(ctx, 'Und du?', 0, 30, 90, AMBER, clamp(p), bold=True, align='center')
        ctx.restore()
    tl = c('lange')
    la = appear(t, tl - 0.3, 0.4)
    if la > 0:
        cx, cy = 800, 150
        circle(ctx, cx, cy, 100, PANEL, la)
        setc(ctx, '#e8edf3', la); ctx.set_line_width(6); ctx.new_path(); ctx.arc(cx, cy, 100, 0, 6.3); ctx.stroke()
        rrect(ctx, cx - 18, cy - 130, 36, 24, 4); setc(ctx, '#e8edf3', la); ctx.fill()
        sw = (t - tl) * 1.5
        setc(ctx, AMBER, 0.4 * la); ctx.new_path(); ctx.move_to(cx, cy); ctx.arc(cx, cy, 88, -math.pi / 2, -math.pi / 2 + (sw % (2 * math.pi))); ctx.close_path(); ctx.fill()
        seg(ctx, cx, cy, cx + math.cos(-math.pi / 2 + sw) * 80, cy + math.sin(-math.pi / 2 + sw) * 80, AMBER, la, 6)
        circle(ctx, cx, cy, 9, '#e8edf3', la)
        text(ctx, 'Wie lange?', cx, 300, 30, GRAY, la, bold=True, align='center')
    for k, (ic, lab, key) in enumerate(CHECK):
        y = 410 + k * 110
        tk = c(key)
        a = appear(t, tk - 0.3, 0.3)
        if a <= 0: continue
        panel(ctx, 60, y - 45, 640, 90, 18, PANEL, LINE, a)
        rrect(ctx, 85, y - 22, 44, 44, 8); setc(ctx, '#e8edf3', a); ctx.set_line_width(4); ctx.stroke()
        q = ease((t - tk - 0.5) / 0.3)
        if q > 0:
            setc(ctx, TEAL, a); ctx.set_line_width(7); ctx.new_path()
            ctx.move_to(93, y); ctx.line_to(93 + 12 * min(1, q * 2), y + 12 * min(1, q * 2))
            if q > 0.5: ctx.line_to(105 + 25 * (q - 0.5) * 2, y + 12 - 30 * (q - 0.5) * 2)
            ctx.stroke()
        icon(ctx, ic, 192, y, 0.36, '#e8edf3', a, t)
        text(ctx, lab, 242, y + 11, 30, '#e8edf3', a, bold=True)
    tc = c('kommentare')
    ca = appear(t, tc - 0.6, 0.4)
    if ca > 0:
        panel(ctx, 740, 380, 330, 380, 22, '#141924', AMBER, ca)
        text(ctx, 'Kommentare', 905, 430, 28, AMBER, ca, bold=True, align='center')
        msgs = ['3 Tage, dann Radio', 'Bargeld? Kaum…', 'Nummern? Keine!']
        for k, m in enumerate(msgs):
            a = appear(t, tc + 0.2 + k * 0.5, 0.3)
            circle(ctx, 785, 490 + k * 80, 18, ('#6d8ed4', TEAL, '#e76f51')[k], ca * a)
            rrect(ctx, 815, 468 + k * 80, 235, 44, 10); setc(ctx, '#232a38', ca * a); ctx.fill()
            text(ctx, m, 830, 498 + k * 80, 20, '#e8edf3', ca * a)
        rrect(ctx, 760, 700, 290, 44, 10); setc(ctx, '#e8edf3', ca); ctx.set_line_width(2); ctx.stroke()
        cur = '|' if int(t * 2) % 2 else ''
        text(ctx, 'Schreib es hier …' + cur, 775, 730, 20, GRAY, ca)


ANIM = {64: s064, 65: s065, 66: s066}
