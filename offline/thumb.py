"""YouTube-Thumbnail 1280×720: python3 thumb.py out.png"""
import sys
import quer as Q
from qhelp import *
from k1 import wifi, mesh, globe, GLOBE_PTS

s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080)
ctx = cairo.Context(s)
ctx.set_source_surface(Q.bg()); ctx.paint()
mesh(ctx, 10.0, 0.0)
v = cairo.RadialGradient(620, 540, 100, 620, 540, 900)
v.add_color_stop_rgba(0, 0.03, 0.04, 0.06, 0.92); v.add_color_stop_rgba(1, 0.03, 0.04, 0.06, 0.35)
ctx.set_source(v); ctx.paint()
glow(ctx, 1470, 520, 420, RED, 0.35)
wifi(ctx, 1470, 650, 1.55, '#e8edf3', 0.9)
strike(ctx, 1220, 820, 1720, 300, 1.0, RED, 1.0, 34)
text(ctx, 'OFFLINE', 110, 470, 250, '#f2f5f8', 1, bold=True, spacing=4)
rrect(ctx, 110, 560, 780, 150, 18); setc(ctx, RED, 1); ctx.fill()
text(ctx, 'FÜR IMMER', 500, 668, 112, '#ffffff', 1, bold=True, align='center', spacing=6)
text(ctx, 'Was passiert dann?', 115, 820, 74, AMBER, 1, bold=True)
text(ctx, 'Tag 0 → Jahr 5', 115, 905, 50, GRAY, 1, bold=True)
s.write_to_png('/tmp/_thumb.png')
from PIL import Image
Image.open('/tmp/_thumb.png').convert('RGB').resize((1280, 720), Image.LANCZOS).save(sys.argv[1], quality=92)
