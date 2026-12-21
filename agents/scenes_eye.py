"""Scene topik 'Kenapa kita berkedip?'. Mendaftar sendiri ke scenes.SCENES."""
import math
from .scenes import *
from . import scenes as _sc

IRIS = (64, 140, 210)
TEAR = (110, 200, 255)

def fsh(u): return max(0.0, 1 - u * u) ** 0.8

def blink_op(t, period=1.6, d=0.32, off=0.7):
    ph = (t - off) % period
    return 1 - math.sin(math.pi * ph / d) if ph < d else 1.0

def eye_pts(cx, cy, w, h, op):
    us = [i / 24 for i in range(-24, 25)]
    low = [(cx + u * w, cy + 0.55 * h * fsh(u)) for u in us]
    up = [(cx + u * w, cy + 0.55 * h * fsh(u) - 1.55 * h * op * fsh(u)) for u in us]
    return up, low

def eye(cv, cx, cy, w, h, op=1.0, look=0.0, red=0.0, tear=0.0, face=True):
    if face: cv.ell(cx, cy - 0.15 * h, w * 1.4, h * 2.0, fill=SKIN)
    up, low = eye_pts(cx, cy, w, h, op)
    tt = min(1.0, tear) * 0.55
    cv.poly(up + low[::-1], (int(255 - 115 * tt), int(255 - 45 * tt - 70 * red), int(255 - 0 * tt - 70 * red)))
    ic = (cx + look * w * 0.25, cy + 0.02 * h); r = 0.66 * h
    if face or op > 0.55:
        cv.ell(ic[0], ic[1], r, r, fill=IRIS, outline=(30, 70, 130), w=3); cv.ell(ic[0], ic[1], r * 0.45, r * 0.45, fill=(15, 20, 40))
        cv.ell(ic[0] - r * 0.3, ic[1] - r * 0.3, r * 0.16, r * 0.16, fill=WHITE)
    if red > 0:
        for k in range(6):
            x0 = cx + (-0.9 + 0.36 * k) * w; cv.line([(x0, cy + 0.45 * h), (x0 + 30, cy + 0.2 * h), (x0 + 70 * (1 if k % 2 else -1), cy + 0.05 * h)], with_alpha((220, 50, 60), 180 * red), 3)
    if face:   # kelopak (kulit) menutupi bagian yang tertutup
        cv.poly([(cx - w * 0.92, cy - 1.3 * h), (cx + w * 0.92, cy - 1.3 * h), (cx + w * 0.92, cy)] + [q for q in up[::-1] if abs(q[0] - cx) <= w * 0.92] + [(cx - w * 0.92, cy)], SKIN)
        cv.poly([(cx - w * 0.92, cy), (cx - w * 0.92, cy + 1.15 * h), (cx + w * 0.92, cy + 1.15 * h), (cx + w * 0.92, cy)] + [q for q in low[::-1] if abs(q[0] - cx) <= w * 0.92] + [(cx - w * 0.92, cy)], SKIN)
        cv.line([(cx - w * 0.85, cy - 1.0 * h), (cx - w * 0.3, cy - 1.22 * h), (cx + w * 0.4, cy - 1.22 * h), (cx + w * 0.88, cy - 1.0 * h)], HAIR, 9)
    cv.line(up, INK, 6); cv.line(low, (120, 80, 70), 4)
    for u in (-0.8, -0.55, -0.3, 0.0, 0.3, 0.55, 0.8):
        x, y = cx + u * w, cy + 0.55 * h * fsh(u) - 1.55 * h * op * fsh(u)
        cv.line([(x, y), (x + u * 22, y - 26)], INK, 4)

def sc_blink_counter(cv, t, dur, p):
    eye(cv, 480, 290, 250, 110, blink_op(t))
    n = max(0, int((t - 0.7) / 1.6) + 1)
    k1, k2 = ease((t - 0.4) / 0.6), ease((t - 1.2) / 0.6)
    cv.rr(70, 520, 470, 740, 36, fill=with_alpha(AIR, 230 * k1)); cv.text(270, 600, "15-20x", 70, INK); cv.text(270, 685, "per menit", 36, INK)
    cv.rr(490, 520, 890, 740, 36, fill=with_alpha((255, 214, 90), 230 * k2)); cv.text(690, 600, "15.000+", 70, INK); cv.text(690, 685, "kali per hari", 36, INK)
    cv.text(480, 800, f"kedip ke-{n}", 34, (255, 235, 140), "mm")

def sc_tear_spread(cv, t, dur, p):
    per = 2.6; ph = (t % per) / per
    op = 1 - math.sin(math.pi * min(1, ph * 3)) if ph < 0.33 else 1.0
    glow = 0.35 + 0.65 * ease((ph - 0.2) / 0.3) if ph > 0.2 else 0.15
    eye(cv, 480, 400, 340, 150, op, tear=glow)
    cv.text(480, 120, "kelopak menyebarkan air mata", 36, TEAR)
    if ph < 0.4: arrow(cv, 480, 190, 480, 250, (255, 235, 140), 8, 26)
    for i in range(3):
        y = 720 + 26 * math.sin(t * 2 + i); cv.ell(300 + i * 180, y, 12, 18, fill=with_alpha(TEAR, 220))
    stars(cv, 480, 400, t, n=6, r=330, color=(190, 235, 255))

def sc_tear_layers(cv, t, dur, p):
    rows = [("Minyak", "cegah menguap", (255, 214, 90), 150), ("Air", "lembap & bersih", TEAR, 290), ("Lendir", "menempel di mata", HIGH, 430)]
    for i, (name, desc, col, y) in enumerate(rows):
        k = ease((t - 0.3 - i * 0.7) / 0.6)
        cv.rr(60, y, 400, y + 100, 26, fill=with_alpha(col, 235 * k)); cv.text(230, y + 50, name, 40, INK)
        cv.text(430, y + 50, desc, 32, with_alpha(WHITE, 255 * k), "lm")
    cv.ell(325, 820, 330, 170, fill=(255, 255, 255, 240)); cv.ell(325, 800, 120, 120, fill=IRIS)
    for i in range(4):
        ph = (t * 0.5 + i / 4) % 1; cv.ell(120 + i * 140, 560 + 10 * math.sin(ph * 6.28), 6, 6, fill=with_alpha(WHITE, 160))
    cv.text(480, 90, "tiga lapisan air mata", 38, WHITE)

def sc_wiper(cv, t, dur, p):
    cv.rr(100, 140, 860, 600, 60, fill=(120, 170, 220, 60), outline=(200, 220, 245), w=5)
    px, py, L = 480, 660, 470
    a = 200 + 140 * (0.5 - 0.5 * math.cos(2 * math.pi * t / 2.6))
    import random
    rnd = random.Random(4)
    for i in range(26):
        x, y = rnd.uniform(150, 810), rnd.uniform(190, 560)
        ang = math.degrees(math.atan2(y - py, x - px)) % 360
        if ang > a or (t % 2.6) < 0.3: cv.ell(x, y, 7, 7, fill=(205, 170, 120, 235))
    tx, ty = px + L * math.cos(math.radians(a)), py + L * math.sin(math.radians(a))
    cv.line([(px, py), (tx, ty)], (30, 30, 40), 14); cv.ell(px, py, 18, 18, fill=(30, 30, 40))
    cv.text(480, 715, "kelopak mata = wiper", 38, (255, 235, 140)); cv.text(480, 765, "debu disapu keluar", 32, WHITE)

def sc_brain_blink(cv, t, dur, p):
    brain(cv, 220, 400, 120, glow=wave01(t, 1.0))
    eye(cv, 720, 400, 130, 56, blink_op(t, 1.6, 0.3, 1.0), face=False)
    arrow(cv, 380, 400, 560, 400, (255, 235, 140), 8, 26)
    travel(cv, (390, 400), (430, 380), (500, 420), (550, 400), t, (255, 235, 140), n=4, r=9, speed=0.6)
    cv.pill(470, 250, "otomatis, tanpa disadari", 34, (255, 255, 255, 235)); cv.text(220, 600, "otak mengatur", 32, WHITE)
    cv.text(720, 600, "kedipan", 32, WHITE)

def sc_screen_stare(cv, t, dur, p):
    k = ease(t / 1.2)
    cv.line([(110, 700), (850, 700)], (220, 220, 240), 5)
    cv.rr(190, 700 - 380, 380, 700, 18, fill=with_alpha(HIGH, 240)); cv.text(285, 740, "Normal", 30, WHITE); cv.text(285, 280, "15-20x", 38, WHITE)
    h2 = 380 - 250 * k
    cv.rr(560, 700 - h2, 750, 700, 18, fill=with_alpha(LOW, 240)); cv.text(655, 740, "Menatap layar", 30, WHITE)
    cv.text(655, 700 - h2 - 40, "jauh lebih sedikit", 30, (255, 235, 140))
    cv.rr(600, 120, 710, 230, 18, fill=(60, 70, 120), outline=(200, 210, 240), w=4); cv.rr(612, 134, 698, 214, 8, fill=with_alpha(AIR, 150 + 80 * wave01(t, 1.5)))
    eye(cv, 440, 140, 60, 26, 1.0, face=False)

def sc_dry_eye(cv, t, dur, p):
    eye(cv, 480, 360, 340, 150, 0.62, red=1.0)
    for i in range(3):
        x = 300 + i * 180; cv.line([(x, 120), (x + 18, 160), (x - 8, 195), (x + 14, 235)], (255, 200, 120), 6)
    cv.ell(160, 560, 30, 44, fill=with_alpha(TEAR, 160)); cross(cv, 160, 560, 60, LOW, 12)
    for i, w in enumerate(["kering", "perih", "lelah"]):
        k = ease((t - 0.4 - i * 0.5) / 0.5); cv.pill(210 + i * 270, 740, w, 36, with_alpha((255, 150, 120), 255 * k))

def sc_rule(cv, t, dur, p):
    cards = [("20", "menit", AIR), ("6 m", "jarak pandang", (255, 214, 90)), ("20", "detik", HIGH)]
    for i, (big, small, col) in enumerate(cards):
        k = ease((t - 0.3 - i * 0.8) / 0.6); x0 = 40 + i * 310
        cv.rr(x0, 200, x0 + 280, 640, 44, fill=with_alpha(col, 235 * k))
        cv.text(x0 + 140, 400, big, 100, INK); cv.text(x0 + 140, 500, small, 30, INK)
        if i == 0: cv.ell(x0 + 140, 290, 46, 46, fill=WHITE, outline=INK, w=4); cv.line([(x0 + 140, 290), (x0 + 140, 262)], INK, 6); cv.line([(x0 + 140, 290), (x0 + 162, 300)], INK, 6)
        if i == 1: arrow(cv, x0 + 70, 290, x0 + 210, 290, INK, 8, 22)
        if i == 2: cv.arc(x0 + 140, 290, 44, 270, 270 + 340 * ((t * 0.3) % 1), INK, 8)
    cv.text(480, 110, "aturan 20-20-20", 48, (255, 235, 140)); cv.text(480, 740, "lihat jauh, mata istirahat", 34, WHITE)

def sc_blink_often(cv, t, dur, p):
    eye(cv, 480, 290, 250, 110, blink_op(t, 1.0, 0.28, 0.5))
    for i in range(6):
        on = t > 0.8 + i * 1.0
        cv.ell(150 + i * 132, 640, 40, 40, fill=with_alpha(HIGH, 255) if on else (255, 255, 255, 40), outline=(255, 255, 255, 120), w=3)
        if on: check(cv, 150 + i * 132, 640, 36, INK, 7)
    cv.text(480, 740, "berkedip dengan sengaja", 34, WHITE)

def sc_screen_setup(cv, t, dur, p):
    cv.rr(330, 170, 880, 480, 24, fill=(60, 70, 120), outline=(200, 210, 240), w=5); cv.rr(346, 186, 864, 464, 14, fill=with_alpha(AIR, 120 + 60 * wave01(t, 1.0)))
    cv.rr(570, 480, 640, 580, 10, fill=(150, 156, 190)); cv.rr(500, 580, 710, 608, 14, fill=(150, 156, 190))
    eye(cv, 140, 330, 70, 32, blink_op(t), face=False)
    arrow(cv, 210, 330, 320, 330, (255, 235, 140), 6, 22); arrow(cv, 320, 330, 210, 330, (255, 235, 140), 6, 22)
    cv.text(265, 290, "sejauh lengan", 26, (255, 235, 140))
    sx, sy = 790, 700
    cv.ell(sx, sy, 38, 38, fill=(255, 220, 90))
    for i in range(10):
        a = i * math.pi / 5 + t; r1, r2 = 52, 64 + 10 * wave01(t, 1.5, i)
        cv.line([(sx + r1 * math.cos(a), sy + r1 * math.sin(a)), (sx + r2 * math.cos(a), sy + r2 * math.sin(a))], (255, 220, 90), 5)
    cv.text(450, 710, "cahaya layar secukupnya", 32, WHITE)

def sc_eye_check(cv, t, dur, p):
    k = ease(t / 0.6)
    eye(cv, 330, 440, 220, 100, blink_op(t, 2.0, 0.3, 1.2))
    r = 160 * k; cv.ell(740, 440, r, r, fill=with_alpha(HIGH, 255 * k)); check(cv, 740, 445, 130 * k, INK, 22)
    stars(cv, 740, 440, t, n=8, r=230); cv.text(740, 700, "Sehat", 56, WHITE)

for _n, _f in list(globals().items()):
    if _n.startswith("sc_"): _sc.SCENES[_n[3:]] = _f
