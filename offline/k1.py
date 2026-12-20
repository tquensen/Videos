"""Kapitel 1 (Titel, Vorweg, Tag 0) + Abspann. Szenen zeichnen auf der Bühne (1100×820), Titel/Abspann im Vollbild."""
from qhelp import *

R = random.Random


def wifi(ctx, x, y, s, col, a=1.0):
    if a <= 0: return
    setc(ctx, col, a); ctx.set_line_width(26 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for r in (60, 120, 180):
        ctx.new_path(); ctx.arc(x, y, r * s, -3 * math.pi / 4, -math.pi / 4); ctx.stroke()
    circle(ctx, x, y, 20 * s, col, a)


# ------------------------------------------------------------ 0 Titel (Vollbild)
_r = R(11)
MESH_N = [(_r.uniform(40, 1880), _r.uniform(140, 1040)) for _ in range(70)]
MESH_E = []
for a_ in range(len(MESH_N)):
    for b_ in range(a_ + 1, len(MESH_N)):
        (ax, ay), (bx, by) = MESH_N[a_], MESH_N[b_]
        if math.hypot(ax - bx, ay - by) < 250:
            MESH_E.append((a_, b_, _r.uniform(0, 0.8), _r.random()))


def mesh(ctx, t, t_cut, cx=960, cy=540, hole=(560, 300)):
    for a_, b_, dl, ph in MESH_E:
        (ax, ay), (bx, by) = MESH_N[a_], MESH_N[b_]
        mx, my = (ax + bx) / 2, (ay + by) / 2
        if abs(mx - cx) < hole[0] and abs(my - cy) < hole[1]:
            fade = 0.35
        else:
            fade = 1.0
        p = t - (t_cut + dl)
        if p < 0:
            seg(ctx, ax, ay, bx, by, TEAL, 0.22 * fade, 2)
            q = (t * 0.35 + ph) % 1
            circle(ctx, lerp(ax, bx, q), lerp(ay, by, q), 3, TEAL, 0.7 * fade)
        elif p < 0.6:
            h = 0.5 * (1 - p / 0.6)
            seg(ctx, ax, ay, lerp(ax, bx, h), lerp(ay, by, h), RED, 0.8 * (1 - p / 0.6) * fade, 3)
            seg(ctx, bx, by, lerp(bx, ax, h), lerp(by, ay, h), RED, 0.8 * (1 - p / 0.6) * fade, 3)
    cut = t > t_cut + 0.4
    for x, y in MESH_N:
        circle(ctx, x, y, 4, '#3a4352' if cut else TEAL, 0.6 if cut else 0.5)


def s000(ctx, t, c):
    weg = c('weg')
    mesh(ctx, t, weg)
    # WLAN-Symbol
    off = appear(t, weg, 0.3)
    glow(ctx, 960, 330, 260, TEAL if off < 0.5 else RED, 0.15 * appear(t, 0.1, 0.6))
    wifi(ctx, 960, 400, 0.85, '#e8edf3', appear(t, 0.1, 0.6) * (1 - 0.6 * off))
    if t > weg:
        p = ease((t - weg) / 0.35)
        x1, y1, x2, y2 = 960 - 190, 400 - 230, 960 + 190, 400 + 40
        seg(ctx, x1, y1, lerp(x1, x2, p), lerp(y1, y2, p), BGC, 1, 56)
        seg(ctx, x1, y1, lerp(x1, x2, p), lerp(y1, y2, p), RED, 1, 30)
    a = appear(t, 0.4, 0.8)
    text(ctx, 'OFFLINE', 960, 640 + (1 - a) * 30, 190, '#f2f5f8', a, bold=True, align='center', spacing=8)
    # Zeile 1: Stunde / Tag / für immer
    o1 = 1 - appear(t, c('was') - 0.2, 0.4)
    for k, (lab, key, cut, col, sz) in enumerate([('Eine Stunde', 'stunde', ('nicht', 1), GRAY, 46),
                                                   ('Ein Tag', 'tag', ('für', 2), GRAY, 46),
                                                   ('FÜR IMMER', 'immer', None, RED, 56)]):
        x = 560 + k * 400
        aa = appear(t, c(key) - 0.1, 0.3) * o1
        text(ctx, lab, x, 790, sz, col, aa, bold=True, align='center', spacing=2 if k == 2 else 0)
        if cut:
            font(ctx, sz, True); w = ctx.text_extents(lab)[4] / 2 + 14
            strike(ctx, x - w, 774, x + w, 774, ease((t - c(*cut)) / 0.25), RED, aa)
    # Zeile 2: Geld / Arbeit / Familie
    o2 = 1 - appear(t, c('gedankenexperiment') - 0.3, 0.4)
    for k, (ic, lab, key) in enumerate([('cash', 'Geld', 'geld'), ('laptop', 'Arbeit', 'arbeit'), ('house', 'Familie', 'familie')]):
        x = 700 + k * 260
        p = pop(t, c(key) - 0.1, 0.45)
        icon(ctx, ic, x, 790, 0.55 * p, '#e8edf3', clamp(p) * o2, t)
        text(ctx, lab, x, 880, 30, GRAY, appear(t, c(key), 0.3) * o2, bold=True, align='center')
    # Zeile 3: Gedankenexperiment + Zeitstrahl
    a3 = appear(t, c('gedankenexperiment'), 0.5)
    text(ctx, 'Ein Gedankenexperiment in 7 Kapiteln', 960, 770, 42, AMBER, a3, bold=True, align='center', spacing=1)
    t0, t1 = c('nacht'), c('jahre')
    p = ease((t - t0) / max(0.3, t1 - t0))
    x0, x1 = 620, 1300
    if t > t0:
        seg(ctx, x0, 850, lerp(x0, x1, p), 850, AMBER, 0.9, 5)
    circle(ctx, x0, 850, 10, AMBER, appear(t, t0 - 0.2, 0.3))
    text(ctx, 'erste Nacht', x0, 900, 28, GRAY, appear(t, t0 - 0.2, 0.3), bold=True, align='center')
    circle(ctx, x1, 850, 10, AMBER, appear(t, t1, 0.3))
    text(ctx, '5 Jahre danach', x1, 900, 28, GRAY, appear(t, t1, 0.3), bold=True, align='center')


# ------------------------------------------------------------ 1 Die Regeln
def factory(ctx, x, y, s, col, a):
    if a <= 0: return
    st(ctx, col, a, 9 * s)
    ctx.new_path()
    pts = [(-90, 70), (-90, -10), (-50, -40), (-50, -10), (-10, -40), (-10, -10), (30, -40), (30, -10), (90, -10), (90, 70)]
    ctx.move_to(x + pts[0][0] * s, y + pts[0][1] * s)
    for px, py in pts[1:]: ctx.line_to(x + px * s, y + py * s)
    ctx.close_path(); ctx.stroke()
    ctx.rectangle(x + 50 * s, y - 95 * s, 26 * s, 85 * s); ctx.stroke()
    for k in range(3):
        ctx.rectangle(x + (-70 + k * 45) * s, y + 20 * s, 24 * s, 24 * s); ctx.fill()


def s001(ctx, t, c):
    # Kalender
    p = pop(t, c('dienstag') - 0.15, 0.5)
    if p > 0:
        ctx.save(); ctx.translate(200, 170); ctx.scale(p, p); ctx.rotate(-0.05)
        panel(ctx, -120, -130, 240, 260, 20, '#e8edf3', None, clamp(p))
        rrect(ctx, -120, -130, 240, 70, 20); setc(ctx, RED, clamp(p)); ctx.fill()
        ctx.rectangle(-120, -90, 240, 30); ctx.fill()
        text(ctx, 'DIENSTAG', 0, -82, 30, '#ffffff', clamp(p), bold=True, align='center', spacing=2)
        for r_ in range(3):
            for k in range(5):
                circle(ctx, -80 + k * 40, -10 + r_ * 45, 6, '#9aa4b2', clamp(p))
        circle(ctx, 0, 35, 18, RED, clamp(p))
        ctx.restore()
    # Globus mit Verbindungen
    gx, gy = 760, 175
    ga = appear(t, 0.2, 0.6)
    tw = c('weltweit')
    for k in range(7):
        an1, an2 = -2.6 + k * 0.55, -2.1 + k * 0.55
        x1, y1 = gx + math.cos(an1) * 150, gy + math.sin(an1) * 150
        x2, y2 = gx + math.cos(an2 + 1.3) * 150, gy + math.sin(an2 + 1.3) * 150
        mx, my = (x1 + x2) / 2 + (gx - (x1 + x2) / 2) * -0.9, (y1 + y2) / 2 + (gy - (y1 + y2) / 2) * -0.9
        dl = k * 0.07
        if t < tw + dl:
            setc(ctx, TEAL, 0.6 * ga); ctx.set_line_width(3); ctx.new_path()
            ctx.move_to(x1, y1); ctx.curve_to(mx, my, mx, my, x2, y2); ctx.stroke()
        elif t < tw + dl + 0.5:
            setc(ctx, RED, 0.8 * (1 - (t - tw - dl) / 0.5)); ctx.set_line_width(3); ctx.new_path()
            ctx.move_to(x1, y1); ctx.curve_to(mx, my, mx, my, x2, y2); ctx.stroke()
    icon(ctx, 'globe', gx, gy, 1.55, '#e8edf3', ga, t)
    badge(ctx, 'x', gx + 125, gy - 120, pop(t, tw + 0.3, 0.45), clamp((t - tw - 0.3) / 0.2))
    chip(ctx, gx, gy + 200, 'kommt nicht zurück', RED, appear(t, c('zurück') - 0.2, 0.3), 28)
    # Was weiter funktioniert
    items = [('bolt', 'Strom', 'strom'), (None, 'Kraftwerke', 'kraftwerke'), ('phone', 'Handys', 'handys'), ('laptop', 'Computer', 'computer')]
    for k, (ic, lab, key) in enumerate(items):
        x, y = 140 + k * 270, 670
        tk = c(key) - 0.1
        p = pop(t, tk, 0.5)
        panel(ctx, x - 110, y - 120, 220, 230, 22, PANEL, LINE, clamp(p) * 0.9)
        if ic: icon(ctx, ic, x, y - 20, 0.7 * p, '#e8edf3', clamp(p), t)
        else: factory(ctx, x, y - 20, 0.8 * p, '#e8edf3', clamp(p))
        text(ctx, lab, x, y + 85, 28, GRAY, clamp(p), bold=True, align='center')
        badge(ctx, 'ok', x + 85, y - 105, 0.7 * pop(t, tk + 0.4, 0.4), clamp((t - tk - 0.4) / 0.2))
    tv = c('verbinden')
    a = appear(t, tv - 0.3, 0.4)
    if a > 0:
        ctx.set_dash([14, 12]); setc(ctx, RED, a); ctx.set_line_width(5); ctx.new_path()
        ctx.move_to(680, 535); ctx.curve_to(740, 470, 890, 470, 950, 535); ctx.stroke(); ctx.set_dash([])
        badge(ctx, 'x', 815, 485, 0.7 * pop(t, tv - 0.1, 0.4), clamp((t - tv + 0.1) / 0.2))


# ------------------------------------------------------------ 2 Wie abhängig sind wir?
SAT = [('cash', 'Geld', 'geld'), ('phone', 'Telefon', 'telefon'), ('truck', 'Lieferketten', 'lieferketten'),
       ('document', 'Behörden', 'behörden'), ('hospital', 'Medizin', 'medizin'), ('laptop', 'Arbeit', 'arbeit')]


def s002(ctx, t, c):
    cx, cy = 550, 400
    tb = c('wegbricht')
    broken = appear(t, tb, 0.3)
    pos = []
    for k in range(6):
        an = math.radians(-90 + k * 60)
        pos.append((cx + math.cos(an) * 430, cy + math.sin(an) * 300))
    for k, ((x, y), (ic, lab, key)) in enumerate(zip(pos, SAT)):
        tk = c(key) - 0.15
        p = ease((t - tk) / 0.4)
        if p <= 0: continue
        dl = tb + k * 0.08
        L = math.hypot(x - cx, y - cy); x, y = lerp(cx, x, (L - 74) / L), lerp(cy, y, (L - 74) / L)
        if t < dl:
            seg(ctx, cx, cy, lerp(cx, x, p), lerp(cy, y, p), AMBER, 0.55, 4)
            if p >= 1:
                for j in range(2):
                    q = (t * 0.5 + j * 0.5 + k * 0.13) % 1
                    circle(ctx, lerp(cx, x, q), lerp(cy, y, q), 6, '#ffffff', 0.85)
        elif t < dl + 0.6:
            h = 0.5 * (1 - (t - dl) / 0.6)
            seg(ctx, cx, cy, lerp(cx, x, h), lerp(cy, y, h), RED, 0.9, 4)
            seg(ctx, x, y, lerp(x, cx, h), lerp(y, cy, h), RED, 0.9, 4)
    # Knoten
    na = appear(t, c('netz') - 0.2, 0.4)
    glow(ctx, cx, cy, 160, RED if broken > 0.5 else AMBER, 0.3 * max(0.3, na))
    circle(ctx, cx, cy, 86, PANEL, 1)
    setc(ctx, RED if broken > 0.5 else AMBER, max(0.35, na)); ctx.set_line_width(5); ctx.new_path(); ctx.arc(cx, cy, 86, 0, 2 * math.pi); ctx.stroke()
    text(ctx, 'NETZ', cx, cy + 14, 40, '#f2f5f8', max(0.35, na), bold=True, align='center', spacing=3)
    for k, ((x, y), (ic, lab, key)) in enumerate(zip(pos, SAT)):
        tk = c(key) - 0.15
        p = pop(t, tk, 0.5)
        if p <= 0: continue
        dk = tb + k * 0.08
        dead = appear(t, dk, 0.3)
        dx = shake(t, dk, 0.5, 8)
        circle(ctx, x + dx, y, 74, PANEL, clamp(p))
        setc(ctx, '#3a4352', clamp(p)); ctx.set_line_width(3); ctx.new_path(); ctx.arc(x + dx, y, 74, 0, 2 * math.pi); ctx.stroke()
        icon(ctx, ic, x + dx, y - 4, 0.48 * p, '#e8edf3', clamp(p) * (1 - 0.55 * dead), t)
        text(ctx, lab, x + dx, y + (112 if y >= cy - 50 else -92), 28, GRAY, clamp(p) * (1 - 0.4 * dead), bold=True, align='center')
        badge(ctx, 'x', x + dx + 58, y - 58, 0.55 * pop(t, dk + 0.15, 0.4), clamp((t - dk - 0.15) / 0.2))


# ------------------------------------------------------------ 4 03:17 Das Netz ist weg.
_r = R(4)
BLD = []
_x = -10
while _x < 1100:
    w = _r.randint(80, 150); h = _r.randint(180, 430)
    wins = [(wx, wy, _r.random() < 0.45, _r.uniform(0, 2.5)) for wx in range(14, w - 20, 26) for wy in range(30, h - 30, 34)]
    BLD.append((_x, w, h, wins))
    _x += w + _r.randint(6, 22)
STARS = [(_r.uniform(0, 1100), _r.uniform(0, 380), _r.uniform(1, 2.6)) for _ in range(70)]
LINKS4 = []
for k in range(len(BLD) - 1):
    LINKS4.append((k, k + 1, _r.uniform(0, 0.6)))
    if k + 2 < len(BLD): LINKS4.append((k, k + 2, _r.uniform(0, 0.6)))


def skyline(ctx, t, t_dark=None, base_y=800, win_col='#ffcf66'):
    for x, w, h, wins in BLD:
        setc(ctx, '#151a24', 1); ctx.rectangle(x, base_y - h, w, h); ctx.fill()
        for wx, wy, lit, dl in wins:
            if not lit: continue
            a = 0.75
            if t_dark is not None: a *= 1 - appear(t, t_dark + dl, 0.3)
            if a > 0.02:
                setc(ctx, win_col, a); ctx.rectangle(x + wx, base_y - h + wy, 12, 16); ctx.fill()


def s004(ctx, t, c):
    for x, y, r in STARS:
        circle(ctx, x, y, r, '#cfd6e0', 0.5 + 0.3 * math.sin(t * 2 + x))
    glow(ctx, 610, 120, 110, '#cfd6e0', 0.12); circle(ctx, 610, 120, 40, '#dfe5ec', 0.9); circle(ctx, 628, 108, 36, '#10131a', 1)
    tr, tg, trot, ts = c('reißt'), c('grün'), c('rot'), c('schlafen')
    roofs = [(x + w / 2, 800 - h) for x, w, h, _ in BLD]
    for a_, b_, dl in LINKS4:
        (ax, ay), (bx, by) = roofs[a_], roofs[b_]
        mx, my = (ax + bx) / 2, min(ay, by) - 70
        p = t - (tr + dl)
        if p < 0:
            setc(ctx, TEAL, 0.5); ctx.set_line_width(3); ctx.new_path(); ctx.move_to(ax, ay); ctx.curve_to(mx, my, mx, my, bx, by); ctx.stroke()
            q = (t * 0.6 + dl * 3) % 1
            qx = (1 - q) ** 2 * ax + 2 * (1 - q) * q * mx + q * q * bx
            qy = (1 - q) ** 2 * ay + 2 * (1 - q) * q * my + q * q * by
            circle(ctx, qx, qy, 5, '#ffffff', 0.9)
        elif p < 0.5:
            setc(ctx, RED, 0.9 * (1 - p / 0.5)); ctx.set_line_width(4); ctx.new_path(); ctx.move_to(ax, ay); ctx.curve_to(mx, my, mx, my, bx, by); ctx.stroke()
    skyline(ctx, t, ts)
    for k, (rx, ry) in enumerate(roofs):
        seg(ctx, rx, ry, rx, ry - 26, '#3a4352', 1, 4)
        red = t > trot + k * 0.07
        col = RED if red else '#3ddc84'
        bl = 1 if red else (0.6 + 0.4 * math.sin(t * 9 + k))
        glow(ctx, rx, ry - 30, 22, col, 0.5 * bl); circle(ctx, rx, ry - 30, 6, col, bl)
    # Uhr + Router
    digits(ctx, 210, 95, '03:17', 92, '#e8edf3', appear(t, 0.1, 0.4))
    ra = appear(t, tg - 0.6, 0.4)
    if ra > 0:
        panel(ctx, 790, 40, 270, 115, 26, PANEL, LINE, ra)
        text(ctx, 'ROUTER', 925, 74, 20, DIM, ra, bold=True, align='center', spacing=4)
        for k in range(4):
            x = 850 + k * 50
            red = t > trot + 0.1 * k
            col = RED if red else '#3ddc84'
            glow(ctx, x, 118, 26, col, 0.5 * ra); circle(ctx, x, 118, 9, col, ra)
    if t > ts:
        for k in range(3):
            a = appear(t, ts + 0.3 + k * 0.35, 0.4) * (0.8 - 0.15 * k)
            text(ctx, 'z', 300 + k * 26, 330 - k * 34, 34 + k * 10, '#9aa4b2', a, bold=True)


# ------------------------------------------------------------ 5 Nachtschicht
_r = R(5)
GLOBE_PTS = [(_r.uniform(-1.1, 1.2), _r.uniform(0, 2 * math.pi), _r.uniform(0, 0.9)) for _ in range(34)]


def globe(ctx, cx, cy, r, rot, col, a=1.0, pts=(), t=0.0, t_on=None):
    circle(ctx, cx, cy, r, '#121722', a)
    setc(ctx, col, 0.8 * a); ctx.set_line_width(4); ctx.new_path(); ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.stroke()
    for lat in (-60, -30, 0, 30, 60):
        la = math.radians(lat)
        ctx.save(); ctx.translate(cx, cy - r * math.sin(la)); ctx.scale(1, 0.12)
        setc(ctx, col, 0.25 * a); ctx.set_line_width(14); ctx.new_path(); ctx.arc(0, 0, r * math.cos(la), 0, 2 * math.pi); ctx.restore(); ctx.stroke()
    for k in range(6):
        lo = rot + k * math.pi / 6
        sx = math.sin(lo)
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(0.02, abs(sx)), 1)
        setc(ctx, col, 0.25 * a); ctx.set_line_width(3 / max(0.02, abs(sx))); ctx.new_path(); ctx.arc(0, 0, r, -math.pi / 2, math.pi / 2); ctx.restore(); ctx.stroke()
    for lat, lon, dl in pts:
        l = lon + rot
        if math.cos(lat) * math.cos(l) <= 0.05: continue
        x = cx + r * math.cos(lat) * math.sin(l)
        y = cy - r * math.sin(lat)
        if t_on is None or t < t_on + dl: continue
        q = t - (t_on + dl)
        ring(ctx, x, y, t + dl, RED, a * appear(q, 0, 0.3), 6, 40, 2, 0.8, 3)
        circle(ctx, x, y, 7, RED, a)


def s005(ctx, t, c):
    tB = c('erst') - 0.2
    A = 1 - appear(t, tB, 0.6)
    tg = c('gleichzeitig')
    if A > 0:
        for r_ in range(3):
            for k in range(4):
                x, y = 100 + k * 230, 50 + r_ * 140
                panel(ctx, x, y, 210, 120, 10, '#0a0d13', '#2c3442', A)
                n = r_ * 4 + k
                red = t > tg + n * 0.06
                if red:
                    rrect(ctx, x + 4, y + 4, 202, 112, 8); setc(ctx, RED, 0.25 * A * (0.7 + 0.3 * math.sin(t * 8 + n))); ctx.fill()
                    text(ctx, '!', x + 105, y + 80, 64, RED, A, bold=True, align='center')
                else:
                    ctx.new_path()
                    for j in range(30):
                        px = x + 12 + j * 6.4
                        py = y + 62 + math.sin(j * 0.5 + t * 3 + n) * 22 * math.sin(n + 1)
                        (ctx.move_to if j == 0 else ctx.line_to)(px, py)
                    setc(ctx, TEAL, 0.9 * A); ctx.set_line_width(3); ctx.stroke()
        # Mitarbeitende an Pulten
        seg(ctx, 90, 640, 1010, 640, '#2c3442', A, 10)
        for k, x in enumerate((250, 550, 850)):
            bust(ctx, x, 700, 1.6, '#2a3140', A)
        for k, (lab, key) in enumerate((('Rechenzentren', 'rechenzentren'), ('Leitstellen', 'leitstellen'), ('Krankenhäuser', 'krankenhäusern'))):
            chip(ctx, 250 + k * 300, 760, lab, GRAY, appear(t, c(key) - 0.1, 0.3) * A, 26)
        ts = c('sucht')
        if t > ts:
            p = ease((t - ts) / 2.2)
            mx, my = lerp(160, 900, p), 200 + math.sin(p * 6) * 80
            a = A * appear(t, ts, 0.3)
            setc(ctx, AMBER, a); ctx.set_line_width(10); ctx.new_path(); ctx.arc(mx, my, 60, 0, 2 * math.pi); ctx.stroke()
            seg(ctx, mx + 42, my + 42, mx + 100, my + 100, AMBER, a, 16)
    B = appear(t, tB, 0.6)
    if B > 0:
        rot = t * 0.12
        tn, tu = c('nicht'), c('überall')
        globe(ctx, 550, 380, 290, rot, '#9aa4b2', B, GLOBE_PTS, t, tu - 0.3)
        # „hier“: ein einzelner Punkt
        if t < tu:
            a = appear(t, tn - 0.2, 0.3) * B
            ring(ctx, 470, 330, t, RED, a, 8, 50, 2, 0.8, 3); circle(ctx, 470, 330, 9, RED, a)
            chip(ctx, 470, 255, 'hier?', AMBER, a, 26)
        chip(ctx, 550, 760, 'ÜBERALL', RED, appear(t, tu, 0.3) * B, 34)


# ------------------------------------------------------------ 6 06:30 Morgen
def alarm_clock(ctx, x, y, s, t, ring_on, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.sin(t * 40) * 0.12 * ring_on); ctx.scale(s, s)
    circle(ctx, -38, -52, 18, '#e8edf3', a); circle(ctx, 38, -52, 18, '#e8edf3', a)
    clock(ctx, 0, 0, 62, 6.5, '#e8edf3', a, '#1b2130')
    seg(ctx, -40, 55, -52, 72, '#e8edf3', a, 7); seg(ctx, 40, 55, 52, 72, '#e8edf3', a, 7)
    ctx.restore()
    if ring_on > 0:
        for sg in (-1, 1):
            for k in range(2):
                ph = (t * 3 + k * 0.5) % 1
                setc(ctx, AMBER, (1 - ph) * ring_on * a); ctx.set_line_width(5); ctx.new_path()
                ctx.arc(x, y - 10, (80 + ph * 40) * s, math.pi * (1.5 + sg * 0.32) - 0.25, math.pi * (1.5 + sg * 0.32) + 0.25); ctx.stroke()


def s006(ctx, t, c):
    px, py, pw, ph = 400, 50, 300, 620
    sx, sy, sw, sh = phone_frame(ctx, px, py, pw, ph)
    tw, tn, tr, th = c('wetterapp'), c('navi'), c('starten'), c('hilft')
    # Statusleiste
    for k in range(4):
        hh = 8 + k * 6
        rrect(ctx, sx + sw - 80 + k * 12, sy + 34 - hh, 8, hh, 2); setc(ctx, '#3a4352', 1); ctx.fill()
    if t < tw:
        text(ctx, '06:30', sx + sw / 2, sy + 150, 76, '#f2f5f8', 1, bold=True, align='center')
        text(ctx, 'Dienstag', sx + sw / 2, sy + 195, 26, GRAY, 1, align='center')
        ring_on = appear(t, c('wecker') - 0.2, 0.2) * (1 - appear(t, c('doch') - 0.2, 0.3))
        alarm_clock(ctx, sx + sw / 2, sy + 330, 0.9, t, ring_on, 1)
        na = appear(t, c('nachrichten') - 0.4, 0.35)
        if na > 0:
            panel(ctx, sx + 14, sy + 440 + (1 - na) * 20, sw - 28, 90, 16, '#1b2130', '#2c3442', na)
            text(ctx, 'Keine neuen', sx + sw / 2, sy + 478 + (1 - na) * 20, 26, GRAY, na, bold=True, align='center')
            text(ctx, 'Nachrichten', sx + sw / 2, sy + 510 + (1 - na) * 20, 26, GRAY, na, bold=True, align='center')
    elif t < tr or t > th:
        dead = appear(t, th, 0.3)
        tiles = [('cloud', 'Wetter'), ('pin', 'Navi'), ('letter', 'Post'), ('cash', 'Bank')]
        for k, (ic, lab) in enumerate(tiles):
            x = sx + 28 + (k % 2) * 124; y = sy + 90 + (k // 2) * 170
            panel(ctx, x, y, 106, 106, 22, '#1b2130', '#2c3442', 1)
            icon(ctx, ic, x + 53, y + 53, 0.36, '#e8edf3', 1 - 0.6 * dead, t)
            text(ctx, lab, x + 53, y + 138, 22, GRAY, 1 - 0.5 * dead, bold=True, align='center')
            if k == 0 and dead < 0.5: spinner(ctx, x + 53, y + 53, 30, t, AMBER, 0.9, 5)
            if k == 1 and t > tn and dead < 0.5:
                badge(ctx, 'x', x + 96, y + 10, 0.45 * pop(t, tn, 0.4), clamp((t - tn) / 0.2))
        if dead > 0:
            rrect(ctx, sx + 4, sy + 4, sw - 8, sh - 8, 22); setc(ctx, '#0b0e14', 0.55 * dead); ctx.fill()
            text(ctx, 'Kein Netz', sx + sw / 2, sy + 470, 40, RED, dead, bold=True, align='center')
            badge(ctx, 'x', sx + sw / 2, sy + 380, pop(t, th + 0.1, 0.4), clamp((t - th - 0.1) / 0.2))
    else:
        spinner(ctx, sx + sw / 2, sy + sh / 2, 40, t, '#e8edf3', 1, 7)
        text(ctx, 'Neustart …', sx + sw / 2, sy + sh / 2 + 100, 26, GRAY, 1, bold=True, align='center')
    # Seitenhinweise
    chip(ctx, 190, 300, '0 neue Nachrichten', GRAY, appear(t, c('nachrichten') - 0.2, 0.3), 24)
    chip(ctx, 910, 240, 'Wetter lädt nicht', AMBER, appear(t, tw, 0.3), 24)
    chip(ctx, 910, 400, 'Keine Route', RED, appear(t, tn, 0.3), 24)
    chip(ctx, 190, 480, 'Neustart', GRAY, appear(t, tr, 0.3), 24)
    chip(ctx, 190, 600, 'hilft nichts', RED, appear(t, th, 0.3), 24)


# ------------------------------------------------------------ 7 Bezahlen
def banknote(ctx, x, y, w, h, a=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rrect(ctx, -w / 2, -h / 2, w, h, 10); setc(ctx, '#6fbf8e', a); ctx.fill_preserve()
    setc(ctx, '#2f6b48', a); ctx.set_line_width(4); ctx.stroke()
    circle(ctx, 0, 0, h * 0.28, '#2f6b48', a * 0.8)
    text(ctx, '50', -w / 2 + 34, -h / 2 + 34, 26, '#2f6b48', a, bold=True, align='center')
    ctx.restore()


def atm(ctx, x, y, a=1.0):
    panel(ctx, x - 90, y - 220, 180, 260, 14, '#2a3140', '#4a5363', a)
    rrect(ctx, x - 65, y - 195, 130, 80, 8); setc(ctx, '#0e1218', a); ctx.fill()
    text(ctx, 'Geld', x, y - 148, 24, TEAL, a, bold=True, align='center')
    for r_ in range(3):
        for k in range(3):
            rrect(ctx, x - 48 + k * 34, y - 95 + r_ * 30, 26, 22, 5); setc(ctx, '#4a5363', a); ctx.fill()
    seg(ctx, x - 50, y + 8, x + 50, y + 8, '#0e1218', a, 8)


def s007(ctx, t, c):
    tk, ts, tz = c('kartenterminal'), c('stumm'), c('kartenzahlung')
    tx, ty = 120, 60
    panel(ctx, tx, ty, 240, 380, 30)
    rrect(ctx, tx + 20, ty + 24, 200, 120, 12); setc(ctx, '#0e1218', 1); ctx.fill()
    if t < ts:
        text(ctx, 'VERBINDE', tx + 120, ty + 92, 28, GRAY, 1, bold=True, align='center')
        n = int(t * 4) % 4
        for k in range(3): circle(ctx, tx + 95 + k * 25, ty + 118, 5, GRAY, 1 if k < n else 0.2)
    elif t < tz:
        text(ctx, '– – –', tx + 120, ty + 100, 34, DIM, 1, bold=True, align='center')
    else:
        bl = 1 if int((t - tz) * 2.5) % 2 == 0 or t > tz + 1.5 else 0.35
        text(ctx, 'ABGELEHNT', tx + 120, ty + 100, 32, RED, bl, bold=True, align='center')
    for r_ in range(3):
        for k in range(3):
            rrect(ctx, tx + 34 + k * 62, ty + 170 + r_ * 62, 50, 44, 10); setc(ctx, '#2c3442', 1); ctx.fill()
    # Karte schwebt über dem Terminal
    ca = appear(t, tk - 0.6, 0.4) * (1 - appear(t, tz + 0.5, 0.4))
    if ca > 0:
        ctx.save(); ctx.translate(tx + 120, ty - 10 + math.sin(t * 2) * 6); ctx.rotate(-0.12)
        rrect(ctx, -95, -58, 190, 116, 14); setc(ctx, '#6d8ed4', ca); ctx.fill()
        rrect(ctx, -70, -25, 40, 30, 5); setc(ctx, '#e9c46a', ca); ctx.fill()
        ctx.restore()
        if t < ts: waves(ctx, tx + 120, ty + 10, t, TEAL, ca * 0.8, 20, 90, (-0.85, -0.15), 3, 0.9, 4)
    # Liste
    rows = [('Kartenzahlung', 'kartenzahlung'), ('Onlinebanking', 'onlinebanking'), ('Geldautomaten', 'geldautomaten')]
    for k, (lab, key) in enumerate(rows):
        y = 110 + k * 90
        a = appear(t, c(key) - 0.2, 0.3)
        text(ctx, lab, 560, y + 14, 40, '#e8edf3', a, bold=True)
        font(ctx, 40, True); w = ctx.text_extents(lab)[4]
        strike(ctx, 550, y, 570 + w, y, ease((t - c(key) - 0.4) / 0.3), RED, a, 6)
        badge(ctx, 'x', 520, y, 0.5 * pop(t, c(key), 0.4), clamp((t - c(key)) / 0.2))
    chip(ctx, 760, 380, 'ALLES FÄLLT AUS', RED, appear(t, c('alles') - 0.1, 0.3), 30)
    # Bargeld
    tb = c('bargeld')
    for k in range(4):
        a = appear(t, tb - 0.2 + k * 0.12, 0.3)
        if a > 0: banknote(ctx, 240 + k * 8, 620 - k * 14 - (1 - a) * 30, 210, 110, a, -0.08 + k * 0.05)
    badge(ctx, 'ok', 350, 530, 0.6 * pop(t, c('zahlen') - 0.1, 0.4), clamp((t - c('zahlen') + 0.1) / 0.2))
    # Automat + Schlange
    ta = c('automaten')
    aa = appear(t, ta - 0.2, 0.4)
    if aa > 0:
        atm(ctx, 990, 760, aa)
        tq0, tq1 = c('scheine'), c('schlangen') + 1.5
        n = int(10 * clamp((t - tq0) / (tq1 - tq0)) + 0.999) if t > tq0 else 0
        for k in range(min(n, 10)):
            a = appear(t, tq0 + (tq1 - tq0) * k / 10, 0.3)
            bust(ctx, 870 - k * 52, 800, 1.05, '#9aa4b2' if k else '#e8edf3', a)


# ------------------------------------------------------------ 8 Verkehr
BOARD = [('09:02', 'RE 4', 'Aachen', '3'), ('09:05', 'FV 513', 'München', '7'), ('09:11', 'S 2', 'Flughafen', '1'),
         ('09:14', 'FV 2015', 'Hamburg', '5'), ('09:20', 'RB 33', 'Köln', '2')]
YEL = '#ffd35c'


def speaker(ctx, x, y, s, col, a):
    if a <= 0: return
    setc(ctx, col, a); ctx.new_path()
    poly(ctx, [(x - 30 * s, y - 15 * s), (x - 10 * s, y - 15 * s), (x + 15 * s, y - 38 * s), (x + 15 * s, y + 38 * s),
               (x - 10 * s, y + 15 * s), (x - 30 * s, y + 15 * s)]); ctx.fill()


def s008(ctx, t, c):
    panel(ctx, 30, 20, 1040, 440, 18, '#0c1220', '#2c3442', 1)
    text(ctx, 'Abfahrt', 70, 85, 44, YEL, 1, bold=True)
    digits(ctx, 960, 70, '09:00', 40, YEL, 1, box=False)
    for x, lab in ((70, 'Zeit'), (210, 'Zug'), (400, 'Nach'), (720, 'Gleis'), (840, 'Hinweis')):
        text(ctx, lab, x, 132, 22, DIM, 1, bold=True)
    seg(ctx, 50, 145, 1050, 145, '#2c3442', 1, 2)
    tst = c('stehen')
    for k, (zt, zug, ziel, gl) in enumerate(BOARD):
        y = 195 + k * 58
        for x, s in ((70, zt), (210, zug), (400, ziel), (735, gl)):
            text(ctx, s, x, y, 34, YEL, 1, bold=True)
        tf = tst - 0.2 + k * 0.22
        if t < tf:
            text(ctx, 'planmäßig', 840, y, 30, TEAL, 0.8, bold=True)
        else:
            q = clamp((t - tf) / 0.25)
            ctx.save(); ctx.translate(840, y - 11); ctx.scale(1, abs(math.cos(q * math.pi)) if q < 1 else 1)
            lab = 'planmäßig' if q < 0.5 else 'fällt aus'
            text(ctx, lab, 0, 11, 30, TEAL if q < 0.5 else RED, 1, bold=True)
            ctx.restore()
    for k, (lab, key) in enumerate((('Stellwerke', 'stellwerke'), ('Fahrpläne', 'fahrpläne'), ('Leitsysteme', 'leitsysteme'))):
        a = appear(t, c(key) - 0.1, 0.3)
        col = RED if t > c('vernetzt') else GRAY
        chip(ctx, 210 + k * 300, 520, lab, col, a, 26)
    tp = c('flugzeuge')
    pa = appear(t, tp - 0.2, 0.4)
    if pa > 0:
        seg(ctx, 70, 760, 420, 760, '#3a4352', pa, 6)
        icon(ctx, 'plane', 240, 680, 0.75, '#e8edf3', pa, t)
        badge(ctx, 'x', 330, 620, 0.55 * pop(t, c('starten') - 0.1, 0.4), clamp((t - c('starten') + 0.1) / 0.2))
        text(ctx, 'Flüge gestrichen', 240, 805, 28, RED, appear(t, c('starten'), 0.3), bold=True, align='center')
    tpd = c('pendler')
    seg(ctx, 520, 760, 1070, 760, '#3a4352', appear(t, c('bahnsteigen') - 0.2, 0.4), 6)
    for k in range(8):
        a = appear(t, tpd - 0.3 + k * 0.1, 0.3)
        bust(ctx, 560 + k * 58 + (k % 2) * 10, 755, 0.95, '#9aa4b2', a)
    sa = appear(t, c('durchsagen') - 0.2, 0.4)
    speaker(ctx, 1010, 610, 0.9, '#9aa4b2', sa)
    if sa > 0:
        bubble(ctx, 820, 560, 150, 74, GRAY, sa, 'right')
        for k in range(3): circle(ctx, 865 + k * 30, 597, 7, GRAY, sa * (0.4 + 0.6 * (int(t * 3) % 3 == k)))


# ------------------------------------------------------------ 9 Büros
def camera(ctx, x, y, s, col, a):
    if a <= 0: return
    rrect(ctx, x - 60 * s, y - 35 * s, 85 * s, 70 * s, 12 * s); setc(ctx, col, a); ctx.set_line_width(8 * s); ctx.stroke()
    poly(ctx, [(x + 30 * s, y - 10 * s), (x + 62 * s, y - 30 * s), (x + 62 * s, y + 30 * s), (x + 30 * s, y + 10 * s)]); ctx.fill()


def s009(ctx, t, c):
    mx, my, mw, mh = 110, 70, 600, 370
    panel(ctx, mx, my, mw, mh, 18, '#1b202a', '#4a5363')
    seg(ctx, mx + mw / 2, my + mh, mx + mw / 2, my + mh + 60, '#4a5363', 1, 18)
    seg(ctx, mx + mw / 2 - 110, my + mh + 64, mx + mw / 2 + 110, my + mh + 64, '#4a5363', 1, 12)
    rrect(ctx, mx + 18, my + 18, mw - 36, mh - 36, 10); setc(ctx, '#0e1218', 1); ctx.fill()
    tw = c('weg')
    gone = appear(t, tw, 0.4)
    apps = [('letter', 'E-Mail', 'email'), ('cloud', 'Cloud', 'cloud'), (None, 'Video', 'videokonferenz')]
    for k, (ic, lab, key) in enumerate(apps):
        x = mx + 120 + k * 180; y = my + 170
        a = (1 - gone)
        panel(ctx, x - 75, y - 85, 150, 170, 14, '#1b2130', '#2c3442', a)
        if ic: icon(ctx, ic, x, y - 15, 0.5, '#e8edf3', a, t)
        else: camera(ctx, x, y - 15, 0.9, '#e8edf3', a)
        text(ctx, lab, x, y + 62, 24, GRAY, a, bold=True, align='center')
        badge(ctx, 'x', x + 62, y - 78, 0.5 * pop(t, c(key) - 0.1, 0.4), clamp((t - c(key) + 0.1) / 0.2) * a)
    if gone > 0:
        text(ctx, 'Keine Verbindung', mx + mw / 2, my + mh / 2 + 14, 46, RED, gone, bold=True, align='center')
    tr = c('rechner')
    la = appear(t, tr - 0.2, 0.3)
    glow(ctx, mx + mw - 40, my + mh - 8, 20, '#3ddc84', 0.6 * la); circle(ctx, mx + mw - 40, my + mh - 8, 6, '#3ddc84', max(0.3, la))
    chip(ctx, 410, 600, 'Rechner läuft', TEAL, la, 26)
    chip(ctx, 410, 665, 'aber offline', AMBER, appear(t, c('kaum') - 0.1, 0.3), 26)
    # Wanduhr
    tm = c('mittag')
    hrs = 11 + clamp(t / max(1, tm)) * 1.0
    clock(ctx, 920, 150, 95, hrs, '#e8edf3', 1)
    # Tür + Menschen gehen nach Hause
    th = c('hause')
    da = appear(t, tm - 0.5, 0.4)
    panel(ctx, 850, 380, 150, 330, 8, '#232a38', '#4a5363', 1)
    if da > 0:
        poly(ctx, [(850, 380), (850 + 150 * (1 - 0.7 * da), 380 + 20 * da), (850 + 150 * (1 - 0.7 * da), 710 - 20 * da), (850, 710)])
        setc(ctx, '#3a4352', 1); ctx.fill()
        ctx.rectangle(850 + 150 * (1 - 0.7 * da), 380, 150 * 0.7 * da, 330); setc(ctx, '#e9c46a', 0.15 * da); ctx.fill()
    seg(ctx, 60, 790, 1080, 790, '#2c3442', 1, 6)
    for k in range(6):
        x0 = 120 + k * 110
        q = ease((t - th - k * 0.25) / 1.6)
        x = lerp(x0, 925, q)
        bust(ctx, x, 785, 1.1, '#9aa4b2', 1 - appear(q, 0.85, 0.15))


# ------------------------------------------------------------ 10 Notruf
def ambulance(ctx, x, y, t, a=1.0, blink=True):
    if a <= 0: return
    rrect(ctx, x - 170, y - 110, 250, 130, 14); setc(ctx, '#e8edf3', a); ctx.fill()
    rrect(ctx, x + 70, y - 70, 100, 90, 14); setc(ctx, '#cfd6e0', a); ctx.fill()
    rrect(ctx, x + 95, y - 58, 60, 36, 6); setc(ctx, '#3a4352', a); ctx.fill()
    seg(ctx, x - 170, y - 20, x + 170, y - 20, RED, a, 10, cairo.LINE_CAP_BUTT)
    seg(ctx, x - 65, y - 90, x - 65, y - 40, RED, a, 14, cairo.LINE_CAP_BUTT)
    seg(ctx, x - 90, y - 65, x - 40, y - 65, RED, a, 14, cairo.LINE_CAP_BUTT)
    for wx in (x - 110, x + 110):
        circle(ctx, wx, y + 22, 28, '#1b2130', a); circle(ctx, wx, y + 22, 12, '#9aa4b2', a)
    on = (int(t * 4) % 2 == 0) if blink else True
    col = '#4da3ff'
    glow(ctx, x - 20, y - 122, 50, col, (0.7 if on else 0.15) * a)
    rrect(ctx, x - 40, y - 132, 40, 18, 5); setc(ctx, col, a); ctx.fill()


def firestation(ctx, x, y, a=1.0):
    if a <= 0: return
    house(ctx, x - 160, y, 320, 200, '#2a3140', '#3a4352', a)
    ctx.rectangle(x - 160, y - 200, 320, 44); setc(ctx, RED, a); ctx.fill()
    text(ctx, 'FEUERWACHE', x, y - 168, 26, '#ffffff', a, bold=True, align='center', spacing=3)
    for k in range(2):
        rrect(ctx, x - 130 + k * 140, y - 130, 120, 130, 6); setc(ctx, '#151a24', a); ctx.fill()
        for j in range(4):
            seg(ctx, x - 125 + k * 140, y - 112 + j * 30, x - 15 + k * 140, y - 112 + j * 30, '#2c3442', a, 3)


def s010(ctx, t, c):
    icon(ctx, 'phone_old', 130, 160, 0.75, '#e8edf3', appear(t, 0.1, 0.4), t)
    text(ctx, '112', 330, 195, 96, RED, appear(t, c('notruf') - 0.2, 0.3), bold=True, align='center')
    tab = c('abgehackt')
    x0, x1, y0 = 460, 1060, 165
    wa = appear(t, c('leitstellen') - 0.3, 0.4)
    if wa > 0:
        seed = int(t * 6)
        rr = R(seed)
        n = 60
        chopped = t > tab - 0.3
        for j in range(n):
            if chopped and rr.random() < 0.45: continue
            xa = lerp(x0, x1, j / n); xb = lerp(x0, x1, (j + 1) / n)
            amp = 55 * (0.5 + 0.5 * math.sin(j * 0.31 + t * 2)) * (0.6 + 0.4 * math.sin(j * 1.7 + t * 9))
            ya = y0 + math.sin(j * 0.9 + t * 12) * amp; yb = y0 + math.sin((j + 1) * 0.9 + t * 12) * amp
            seg(ctx, xa, ya, xb, yb, AMBER if chopped else TEAL, wa, 4)
    chip(ctx, 760, 290, 'abgehackt · bruchstückhaft', AMBER, appear(t, c('bruchstückhaft') - 0.2, 0.3), 26)
    tr = c('rettungswagen')
    q = ease((t - tr + 0.3) / 0.9)
    if q > 0:
        ambulance(ctx, lerp(-200, 290, q), 560, t, clamp(q * 2))
        waves(ctx, lerp(-200, 290, q) - 20, 430, t, '#4da3ff', appear(t, c('funk') - 0.1, 0.3), 20, 130, (-0.85, -0.15), 3, 0.8, 5)
        chip(ctx, 290, 700, 'per Funk und Zuruf', GRAY, appear(t, c('zuruf') - 0.1, 0.3), 26)
    tf = c('feuerwachen')
    fa = appear(t, tf - 0.2, 0.4)
    firestation(ctx, 840, 700, fa)
    if fa > 0:
        ta = c('anlaufstellen')
        glow(ctx, 840, 600, 260, AMBER, 0.2 * appear(t, ta, 0.5))
        rr = R(10)
        for k in range(9):
            sx_, sy_ = rr.choice([(1120, rr.uniform(450, 800)), (rr.uniform(600, 1100), 860)])
            ex, ey = 700 + k * 35, 785
            p = ease((t - ta - k * 0.12) / 1.4)
            if p > 0: bust(ctx, lerp(sx_, ex, p), lerp(sy_, ey, p), 0.85, '#e8edf3', clamp(p * 3))


# ------------------------------------------------------------ 11 Radio
def radio(ctx, x, y, s, t, on, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    seg(ctx, 300, 0, 360, -170, '#4a5363', a, 7)
    waves(ctx, 360, -170, t, AMBER, on * a, 25, 200, (-0.95, -0.05), 4, 0.55, 6)
    glow(ctx, 360, -170, 30, AMBER, 0.8 * on * a)
    rrect(ctx, 0, 0, 380, 240, 32); setc(ctx, '#2a2f3a', a); ctx.fill_preserve()
    setc(ctx, '#4a5363', a); ctx.set_line_width(4); ctx.stroke()
    circle(ctx, 105, 120, 82, '#1a1e26', a)
    pulse = 1 + 0.07 * math.sin(t * 15) * on
    for gx in range(-3, 4):
        for gy in range(-3, 4):
            if gx * gx + gy * gy <= 10:
                circle(ctx, 105 + gx * 20 * pulse, 120 + gy * 20 * pulse, 5, '#4a5363', a)
    rrect(ctx, 210, 40, 140, 54, 8); setc(ctx, '#0e1218', a); ctx.fill()
    for k in range(7): seg(ctx, 222 + k * 18, 78, 222 + k * 18, 88, DIM, a, 2)
    nx = 235 + 80 * ease(t / 2.5)
    seg(ctx, nx, 48, nx, 88, AMBER, a, 4)
    circle(ctx, 240, 170, 26, '#4a5363', a); circle(ctx, 315, 170, 26, '#4a5363', a)
    ctx.restore()


def s011(ctx, t, c):
    digits(ctx, 170, 70, '15:00', 56, '#e8edf3', appear(t, 0.1, 0.4))
    on = appear(t, c('radio') - 0.2, 0.4)
    radio(ctx, 70, 230, 1.0, t, on)
    tu = c('unterbrochen')
    na = appear(t, tu - 0.1, 0.4)
    if na > 0:
        panel(ctx, 560, 110, 500, 330, 16, '#141924', '#2c3442', na)
        rrect(ctx, 560, 110, 500, 60, 16); setc(ctx, RED, na); ctx.fill(); ctx.rectangle(560, 140, 500, 30); ctx.fill()
        text(ctx, 'EILMELDUNG', 810, 152, 30, '#ffffff', na, bold=True, align='center', spacing=4)
        text(ctx, typed('Regierung meldet sich', clamp((t - c('regierung')) / 0.8)), 590, 225, 30, '#e8edf3', na, bold=True)
        text(ctx, typed('Ursache: unklar', clamp((t - c('ursache')) / 0.6)), 590, 300, 34, AMBER, na, bold=True)
        text(ctx, typed('Lösung: in Arbeit', clamp((t - c('lösung')) / 0.6)), 590, 370, 34, AMBER, na, bold=True)
    tb = c('bitte')
    qa = appear(t, tb - 0.4, 0.4)
    if qa > 0:
        panel(ctx, 40, 560, 1040, 230, 22, '#e8edf3', None, qa)
        rrect(ctx, 40, 560, 22, 230, 11); setc(ctx, AMBER, qa); ctx.fill()
        text(ctx, 'Regierungssprecher, 15:04 Uhr', 170, 772, 22, '#6b7585', qa, bold=True)
        l1, l2 = '„Bitte bleiben Sie ruhig.', 'Hamsterkäufe sind nicht nötig.“'
        t1 = c('ruhig', end=True); t2 = c('nötig', end=True)
        text(ctx, typed(l1, clamp((t - tb) / max(0.3, t1 - tb))), 150, 645, 50, '#10131a', qa, bold=True)
        text(ctx, typed(l2, clamp((t - c('hamsterkäufe')) / max(0.3, t2 - c('hamsterkäufe')))), 170, 715, 50, '#10131a', qa, bold=True)


# ------------------------------------------------------------ 12 Der erste Abend
def playbtn(ctx, x, y, s, col, a):
    rrect(ctx, x - 70 * s, y - 50 * s, 140 * s, 100 * s, 18 * s); setc(ctx, col, a); ctx.set_line_width(8 * s); ctx.stroke()
    poly(ctx, [(x - 18 * s, y - 26 * s), (x + 28 * s, y), (x - 18 * s, y + 26 * s)]); ctx.fill()


def chatbub(ctx, x, y, s, col, a):
    rrect(ctx, x - 70 * s, y - 50 * s, 140 * s, 90 * s, 22 * s); setc(ctx, col, a); ctx.set_line_width(8 * s); ctx.stroke()
    poly(ctx, [(x - 40 * s, y + 38 * s), (x - 10 * s, y + 38 * s), (x - 45 * s, y + 65 * s)]); ctx.fill()
    for k in range(3): circle(ctx, x - 32 * s + k * 32 * s, y - 5 * s, 8 * s, col, a)


def scrollph(ctx, x, y, s, col, a):
    rrect(ctx, x - 40 * s, y - 70 * s, 80 * s, 140 * s, 14 * s); setc(ctx, col, a); ctx.set_line_width(8 * s); ctx.stroke()
    for k in range(3): seg(ctx, x - 20 * s, y - 35 * s + k * 30 * s, x + 20 * s, y - 35 * s + k * 30 * s, col, a, 6 * s)
    seg(ctx, x + 65 * s, y - 50 * s, x + 65 * s, y + 50 * s, col, a, 6 * s)
    seg(ctx, x + 50 * s, y - 35 * s, x + 65 * s, y - 50 * s, col, a, 6 * s); seg(ctx, x + 80 * s, y - 35 * s, x + 65 * s, y - 50 * s, col, a, 6 * s)


HOUSES = [(40, 210, 210), (300, 230, 190), (640, 210, 220), (890, 190, 200)]


def s012(ctx, t, c):
    for x, y, r in STARS[:40]:
        circle(ctx, x, y + 200, r, '#cfd6e0', 0.35)
    for k, (fn, lab, key) in enumerate(((playbtn, 'Serien', 'serien'), (chatbub, 'Chats', 'chats'), (scrollph, 'Scrollen', 'scrollen'))):
        x = 250 + k * 300
        a = appear(t, c(key) - 0.15, 0.3)
        if a > 0:
            fn(ctx, x, 110, 0.8, '#9aa4b2', a)
            text(ctx, lab, x, 205, 26, GRAY, a, bold=True, align='center')
            strike(ctx, x - 80, 160, x + 80, 60, ease((t - c(key) - 0.35) / 0.25), RED, a, 8)
    tf, tan, tn, tr = c('fernseher'), c('antenne'), c('nachbarn'), c('reden')
    gy = 740
    seg(ctx, 0, gy + 4, 1100, gy + 4, '#2c3442', 1, 8)
    # Laterne
    lx = 560
    seg(ctx, lx, gy, lx, gy - 260, '#4a5363', 1, 8)
    seg(ctx, lx, gy - 260, lx + 40, gy - 260, '#4a5363', 1, 8)
    glow(ctx, lx + 40, gy - 250, 220, '#ffcf66', 0.22); circle(ctx, lx + 40, gy - 250, 12, '#ffe2a0', 1)
    for k, (x, w, h) in enumerate(HOUSES):
        house(ctx, x, gy, w, h)
        for j in range(2):
            wx, wy = x + 30 + j * (w - 100), gy - h + 50
            tv = appear(t, tf - 0.2 + k * 0.1, 0.4)
            fl = 0.55 + 0.45 * math.sin(t * 7 + k * 3 + j) * math.sin(t * 2.3 + k)
            col = '#5aa0ff' if tv > 0 else '#ffcf66'
            setc(ctx, col, (0.35 + 0.4 * fl * tv) if tv > 0 else 0.45); ctx.rectangle(wx, wy, 70, 60); ctx.fill()
        rx = x + w / 2
        aa = appear(t, tan - 0.2 + k * 0.08, 0.3)
        if aa > 0:
            ry = gy - h - w * 0.42
            seg(ctx, rx, ry, rx, ry - 50, '#9aa4b2', aa, 4)
            for j in range(3): seg(ctx, rx - 26 + j * 6, ry - 40 + j * 12, rx + 26 - j * 6, ry - 40 + j * 12, '#9aa4b2', aa, 4)
            waves(ctx, rx, ry - 50, t + k, '#5aa0ff', aa * 0.5, 10, 60, (-0.8, -0.2), 2, 0.5, 3)
    # Nachbarn treffen sich
    rr = R(12)
    for k in range(8):
        hx = HOUSES[k % 4][0] + HOUSES[k % 4][1] / 2
        ex = 400 + k * 45 + (k % 2) * 12
        p = ease((t - tn - k * 0.15) / 1.4)
        if p > 0:
            bust(ctx, lerp(hx, ex - 40, p) + (k - 4) * 8, gy + 75, 1.25, '#e8edf3', clamp(p * 3))
    for k, (bx, by) in enumerate(((330, 610), (500, 595), (670, 610))):
        a = appear(t, tr - 0.1 + k * 0.3, 0.3)
        if a > 0:
            bubble(ctx, bx, by, 110, 60, TEAL, a, 'left')
            for j in range(3): circle(ctx, bx + 30 + j * 25, by + 30, 6, TEAL, a)


# ------------------------------------------------------------ 67 Abspann (Vollbild)
def s067(ctx, t, c):
    a = appear(t, 0.2, 0.8)
    wifi(ctx, 960, 330, 0.55, '#e8edf3', 0.5 * a)
    text(ctx, 'OFFLINE', 960, 560, 150, '#f2f5f8', a, bold=True, align='center', spacing=6)
    text(ctx, 'Ein fiktives Szenario.', 960, 660, 46, GRAY, appear(t, c('fiktives') - 0.2, 0.5), align='center')
    text(ctx, 'Keine Prognose, sondern ein Gedankenexperiment.', 960, 725, 38, DIM, appear(t, c('prognose') - 0.2, 0.5), align='center')
    text(ctx, 'Danke fürs Zuschauen', 960, 870, 40, AMBER, appear(t, c('danke') - 0.1, 0.5), bold=True, align='center', spacing=3)


ANIM = {0: s000, 1: s001, 2: s002, 4: s004, 5: s005, 6: s006, 7: s007, 8: s008, 9: s009, 10: s010, 11: s011,
        12: s012, 67: s067}
