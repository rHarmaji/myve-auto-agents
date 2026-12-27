"""Scene topik 'Kenapa perut keroncongan?'. Mendaftar sendiri ke scenes.SCENES."""
import math
from .scenes import *
from . import scenes as _sc

GUT, GUT_D, GAS = (255, 160, 172), (214, 104, 128), (196, 232, 255)
FOOD = (255, 176, 80)

def chaikin(pts, n=3):
    for _ in range(n):
        out = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            out += [(0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]), (0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1])]
        out.append(pts[-1]); pts = out
    return pts

def gut_path():
    return chaikin([(110, 230), (850, 230), (850, 410), (110, 410), (110, 590), (850, 590)], 3)

def at(pts, u):
    seg = [math.dist(a, b) for a, b in zip(pts, pts[1:])]; tot = sum(seg); d = (u % 1.0) * tot
    for (a, b), s in zip(zip(pts, pts[1:]), seg):
        if d <= s: k = d / s if s else 0; return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
        d -= s
    return pts[-1]

def draw_gut(cv, pts, w=64):
    cv.line(pts, GUT_D, w + 14); cv.line(pts, GUT, w); cv.line(pts, (255, 200, 208), 10)

def rings(cv, pts, t, n=3, speed=0.12):
    for i in range(n):
        x, y = at(pts, t * speed + i / n); cv.ell(x, y, 36, 36, outline=(255, 235, 140), w=6)

def sc_tummy_hook(cv, t, dur, p):
    cv.rr(250, 160, 710, 700, 150, fill=SKIN); cv.ell(480, 520, 160, 130, fill=(250, 196, 150), outline=(220, 160, 120), w=4); cv.ell(480, 560, 14, 14, fill=(214, 150, 110))
    for i in range(4): cv.arc(480, 520, 190 + i * 40 + 10 * math.sin(t * 6 - i), 20, 160, with_alpha((255, 235, 140), 255 - i * 55), 8)
    cv.text(480, 790, "grrruuk...", int(48 + 6 * wave01(t, 2.0)), (255, 235, 140)); cv.text(790, 200, "?", 100, (255, 220, 90)); cv.text(150, 250, "?", 70, (160, 230, 255))
    cv.rr(100, 60, 400, 130, 30, fill=(255, 255, 255, 220)); cv.text(250, 95, "rapat yang sunyi...", 28, INK)

def sc_tummy_wave(cv, t, dur, p):
    pts = gut_path(); draw_gut(cv, pts)
    wavef(cv, 90, 740, 780, 36, 5, t, (255, 235, 140), 10, jitter=0.4, speed=1.4)
    cv.text(480, 110, "Borborigmi", 64, WHITE); cv.text(480, 170, "bunyi usus yang bergerak", 32, (255, 235, 140))

def sc_gut_squeeze(cv, t, dur, p):
    pts = gut_path(); draw_gut(cv, pts); rings(cv, pts, t)
    for i in range(6):
        x, y = at(pts, t * 0.06 + i / 6); cv.ell(x, y, 16, 16, fill=with_alpha(FOOD, 240))
    cv.text(480, 780, "otot usus berkontraksi mendorong isi perut", 32, WHITE)

def sc_gas_liquid(cv, t, dur, p):
    cv.poly([(60, 330), (400, 330), (470, 410), (560, 410), (630, 330), (900, 330), (900, 560), (630, 560), (560, 480), (470, 480), (400, 560), (60, 560)], GUT_D)
    cv.poly([(76, 346), (400, 346), (480, 424), (550, 424), (630, 346), (884, 346), (884, 544), (630, 544), (550, 466), (480, 466), (400, 544), (76, 544)], GUT)
    for i in range(8):
        u = (t * 0.28 + i / 8) % 1; x = 90 + u * 780; sq = 1 - 0.25 * math.exp(-((x - 515) / 90) ** 2)
        if i % 2 == 0: cv.ell(x, 445 + 16 * math.sin(i * 2.1), 16 * sq, 16 * sq, outline=(255, 255, 255, 230), w=3, fill=with_alpha(GAS, 120))
        else: cv.ell(x, 440 + 12 * math.sin(i), 12, 17, fill=with_alpha(AIR, 230))
    for i in range(3): cv.arc(515, 445, 60 + i * 34 + 8 * math.sin(t * 7 - i), 200, 340, with_alpha((255, 235, 140), 255 - i * 70), 7)
    cv.pill(300, 200, "gas", 34, GAS); cv.text(480, 200, "+", 50, WHITE); cv.pill(660, 200, "cairan", 34, AIR); cv.text(480, 700, "ruang sempit = timbul bunyi", 36, (255, 235, 140))

def sc_empty_vs_full(cv, t, dur, p):
    for row, (y, name, full) in enumerate(((250, "perut berisi", True), (600, "perut kosong", False))):
        cv.rr(120, y - 60, 700, y + 60, 60, fill=GUT_D); cv.rr(132, y - 48, 688, y + 48, 48, fill=GUT)
        if full:
            for i in range(9): cv.ell(180 + i * 62, y + 8 * math.sin(i * 1.7 + t * 2), 26, 24, fill=with_alpha(FOOD, 240))
            for i in range(2): cv.arc(780, y, 30 + i * 22, -50, 50, with_alpha(WHITE, 120 - i * 50), 4)
            cv.text(840, y + 70, "teredam", 30, GREY)
        else:
            for i in range(4): cv.arc(780, y, 30 + i * 30 + 6 * math.sin(t * 7 - i), -60, 60, with_alpha((255, 235, 140), 255 - i * 55), 8)
            cv.text(850, y + 90, "keras!", 36, (255, 235, 140))
        cv.text(120, y - 90, name, 36, WHITE, "lm")

def sc_sweeper(cv, t, dur, p):
    pts = gut_path(); draw_gut(cv, pts)
    u0 = (t * 0.1) % 1
    for i in range(14):
        x, y = at(pts, (u0 + 0.02 + i * 0.012) % 1); cv.ell(x, y + 6 * math.sin(i), 8, 8, fill=(150, 110, 80))
    x, y = at(pts, u0); cv.ell(x, y, 50, 40, fill=with_alpha((255, 235, 140), 235)); cv.text(x, y, "sapu", 24, INK)
    cv.text(480, 110, "petugas kebersihan usus", 40, WHITE); cv.text(480, 780, "menyapu sisa makanan secara berkala", 32, (255, 235, 140))

def sc_hunger(cv, t, dur, p):
    brain(cv, 480, 220, 100, glow=wave01(t, 0.9))
    cv.ell(480, 640, 170, 110, fill=GUT, outline=GUT_D, w=6)
    for i in range(6):
        ph = (t * 0.45 + i / 6) % 1; cv.ell(380 + (i % 3) * 100 + 10 * math.sin(i), 330 + ph * 230, 12, 12, fill=with_alpha((255, 235, 140), 255 * math.sin(math.pi * ph)))
    cv.text(780, 330, "hormon &", 34, WHITE); cv.text(780, 380, "sinyal otak", 34, WHITE)
    cv.pill(480, 790, "bunyi perut tidak selalu lapar", 34, (255, 214, 90))

def sc_full_noisy(cv, t, dur, p):
    cv.ell(260, 470, 190, 190, fill=(250, 250, 255)); cv.ell(260, 470, 140, 140, fill=(232, 236, 250))
    for i, c in enumerate(((255, 120, 90), (130, 210, 120), (255, 214, 90))): cv.ell(220 + i * 40, 440 + 30 * (i % 2), 34, 30, fill=c)
    check(cv, 260, 700, 50, HIGH, 14)
    cv.ell(700, 470, 150, 120, fill=GUT, outline=GUT_D, w=6)
    for i in range(4): cv.arc(700, 470, 180 + i * 34 + 8 * math.sin(t * 6 - i), 330, 390, with_alpha((255, 235, 140), 255 - i * 55), 8)
    cv.text(260, 790, "sudah makan", 34, WHITE); cv.text(700, 700, "tetap berbunyi", 34, (255, 235, 140))

def sc_meal_clock(cv, t, dur, p):
    cx, cy, r = 480, 430, 250
    cv.ell(cx, cy, r, r, fill=(255, 255, 255, 235), outline=(220, 220, 240), w=6)
    for i in range(12):
        a = math.radians(i * 30 - 90); cv.line([(cx + (r - 28) * math.cos(a), cy + (r - 28) * math.sin(a)), (cx + (r - 8) * math.cos(a), cy + (r - 8) * math.sin(a))], INK, 5)
    cv.line([(cx, cy), (cx + 130 * math.cos(math.radians(-90 + t * 30)), cy + 130 * math.sin(math.radians(-90 + t * 30)))], INK, 10)
    cv.line([(cx, cy), (cx + 190 * math.cos(math.radians(-90 + t * 360 / 12)), cy + 190 * math.sin(math.radians(-90 + t * 360 / 12)))], INK, 6)
    for i, a in enumerate((-90 + 8 * 30, -90 + 13 * 30 - 360, -90 + 19 * 30 - 360)):
        k = ease((t - 0.4 - i * 0.7) / 0.5); x, y = cx + (r + 70) * math.cos(math.radians(a)), cy + (r + 70) * math.sin(math.radians(a))
        cv.ell(x, y, 46 * k, 46 * k, fill=with_alpha(HIGH, 255 * k)); check(cv, x, y + 2, 30 * k, INK, 8)
    cv.text(480, 790, "makan secara teratur", 38, (255, 235, 140))

def sc_slow_eat(cv, t, dur, p):
    cv.ell(300, 500, 190, 190, fill=(250, 250, 255)); cv.ell(300, 500, 140, 140, fill=(232, 236, 250))
    for i in range(3): cv.ell(260 + i * 40, 480, 20, 18, fill=FOOD)
    sp = 30 * math.sin(t * 1.5); cv.line([(520, 360 + sp), (640, 560 + sp)], (210, 214, 236), 14); cv.ell(520, 360 + sp, 34, 26, fill=(210, 214, 236))
    for i in range(4):
        ph = (t * 0.5 + i / 4) % 1; cv.ell(760 + 20 * math.sin(i * 2 + t), 640 - ph * 380, 18, 18, outline=with_alpha(GAS, 255 * (1 - ph)), w=4)
    cross(cv, 790, 400, 60, LOW, 12); cv.text(790, 700, "udara tertelan", 30, WHITE)
    cv.text(300, 740, "suap kecil, pelan-pelan", 32, (255, 235, 140))

def sc_gut_check(cv, t, dur, p):
    k = ease(t / 0.6)
    cv.ell(310, 470, 190, 150, fill=GUT, outline=GUT_D, w=6)
    for i in range(3): cv.arc(310, 470, 220 + i * 30 + 6 * math.sin(t * 5 - i), 330, 390, with_alpha((255, 235, 140), 255 - i * 70), 7)
    r = 160 * k; cv.ell(740, 440, r, r, fill=with_alpha(HIGH, 255 * k)); check(cv, 740, 445, 130 * k, INK, 22)
    stars(cv, 740, 440, t, n=8, r=230); cv.text(740, 700, "Normal", 56, WHITE)

for _n, _f in list(globals().items()):
    if _n.startswith("sc_"): _sc.SCENES[_n[3:]] = _f
