"""Scene topik 'Kenapa kita merinding?'. Mendaftar sendiri ke scenes.SCENES."""
import math, random
from .scenes import *
from . import scenes as _sc

DERM = (240, 170, 160)
FAT = (250, 214, 150)
MUSC = (226, 64, 92)
COLD = (150, 215, 255)
FUR = (150, 100, 70)

def capsule(cv, p0, p1, w, color):
    cv.line([p0, p1], color, w); cv.ell(p0[0], p0[1], w / 2, w / 2, fill=color); cv.ell(p1[0], p1[1], w / 2, w / 2, fill=color)

def snow(cv, cx, cy, r, color=COLD, w=8):
    for i in range(6):
        a = i * math.pi / 3; cv.line([(cx, cy), (cx + r * math.cos(a), cy + r * math.sin(a))], color, w)
        mx, my = cx + r * 0.62 * math.cos(a), cy + r * 0.62 * math.sin(a)
        for sg in (-1, 1): cv.line([(mx, my), (mx + r * 0.28 * math.cos(a + sg * 0.9), my + r * 0.28 * math.sin(a + sg * 0.9))], color, w - 2)

def heart(cv, cx, cy, s, color=(255, 100, 140)):
    cv.ell(cx - 0.5 * s, cy - 0.3 * s, 0.55 * s, 0.55 * s, fill=color); cv.ell(cx + 0.5 * s, cy - 0.3 * s, 0.55 * s, 0.55 * s, fill=color)
    cv.poly([(cx - 1.02 * s, cy - 0.05 * s), (cx + 1.02 * s, cy - 0.05 * s), (cx, cy + 1.1 * s)], color)

def note(cv, x, y, s, color):
    cv.ell(x, y, 0.5 * s, 0.36 * s, fill=color); cv.line([(x + 0.45 * s, y), (x + 0.45 * s, y - 1.5 * s)], color, 0.16 * s)
    cv.line([(x + 0.45 * s, y - 1.5 * s), (x + 1.1 * s, y - 1.1 * s)], color, 0.2 * s)

def arm(cv, bumps=0.0, y=450, t=0.0):
    capsule(cv, (130, y), (830, y), 230, SKIN)
    rnd = random.Random(5)
    for i in range(34):
        x, yy = rnd.uniform(200, 760), rnd.uniform(y - 80, y + 80); k = ease((bumps * 1.6) - rnd.random() * 0.6)
        if k > 0.02:
            r = 11 * k; cv.ell(x, yy, r, r, fill=(238, 190, 146)); cv.ell(x - r * 0.25, yy - r * 0.25, r * 0.4, r * 0.4, fill=(255, 232, 205))
            cv.line([(x, yy - r), (x, yy - r - 12 * k)], HAIR, 2)

def sc_goose_hook(cv, t, dur, p):
    arm(cv, ease((t - 0.6) / 2.5), 470, t)
    snow(cv, 170, 170 + 10 * math.sin(t * 2), 70); note(cv, 780, 200 + 10 * math.sin(t * 2 + 1), 60, (255, 220, 90))
    cv.text(480, 150, "?", int(110 + 14 * wave01(t, 1.0)), (255, 220, 90)); cv.text(480, 760, "bulu kuduk tiba-tiba berdiri", 36, WHITE)

def sc_follicle(cv, t, dur, p):
    k = ease((t - 0.8) / 1.8)
    bump = lambda x: 26 * k * math.exp(-((x - 480) / 70) ** 2)
    top = [(80 + i * 10, 360 - bump(80 + i * 10)) for i in range(0, 81)]
    cv.poly(top + [(880, 440), (80, 440)], SKIN); cv.line(top, SKIN_D, 5)
    cv.rr(80, 440, 880, 700, 8, fill=DERM); cv.rr(80, 700, 880, 800, 8, fill=FAT)
    cv.line([(480, 700), (480, 470)], (180, 90, 80), 22)
    ang = math.radians((1 - k) * 62)
    base = (480, 360 - bump(480)); tip = (base[0] + 260 * math.sin(ang), base[1] - 260 * math.cos(ang))
    cv.line([(480, 640), base], HAIR, 8); cv.line([base, tip], HAIR, 8)
    mw = 14 + 10 * k; ex = 330 + 50 * k
    cv.line([(468, 560), (ex, 452)], MUSC, mw); cv.ell(ex, 452, 12, 12, fill=MUSC)
    cv.pill(210, 590, "otot kecil", 32, MUSC, WHITE); arrow(cv, 270, 570, 360, 520, MUSC, 5, 18)
    cv.pill(740, 250, "rambut", 32, (255, 255, 255, 235)); arrow(cv, 700, 270, tip[0] + 20, tip[1] + 40, WHITE, 5, 18)
    cv.text(480, 100, "otot ini menarik rambut berdiri", 34, (255, 235, 140))

def sc_bump_skin(cv, t, dur, p):
    cv.rr(80, 130, 880, 740, 40, fill=SKIN)
    for r_ in range(5):
        for c in range(7):
            x, y = 170 + c * 110 + (r_ % 2) * 40, 210 + r_ * 112; k = ease((t - 0.3 - (r_ * 7 + c) * 0.06) / 0.6)
            rr_ = 34 * k; cv.ell(x, y, rr_, rr_, fill=(238, 190, 146), outline=(214, 160, 118), w=2); cv.ell(x - 9 * k, y - 9 * k, 11 * k, 11 * k, fill=(255, 234, 208))
            cv.line([(x, y - rr_), (x + 4, y - rr_ - 26 * k)], HAIR, 3)
    cv.text(480, 790, "kulit menonjol seperti kulit ayam", 34, WHITE)

def sc_fur_warm(cv, t, dur, p):
    for side, x0, up in (("bulu rebah", 60, False), ("bulu berdiri", 500, True)):
        if up: cv.rr(x0, 480, x0 + 400, 640, 14, fill=(255, 220, 120, 70))
        cv.rr(x0, 640, x0 + 400, 740, 14, fill=SKIN)
        for i in range(10):
            x = x0 + 25 + i * 38; h = 150 if up else 60
            cv.line([(x, 640), (x + (4 if up else 38), 640 - h)], FUR, 7)
        cv.text(x0 + 200, 790, side, 32, WHITE)
        for j in range(3):
            ph = (t * 0.6 + j / 3) % 1; xx = x0 + 70 + j * 130
            arrow(cv, xx, 220 + ph * 120, xx, 300 + ph * 120, COLD, 7, 22)
            if up: cross(cv, xx, 470, 28, LOW, 6)
    cv.text(700, 560, "udara hangat tertahan", 30, (255, 235, 140)); cv.text(480, 110, "bulu berdiri menahan udara hangat", 34, WHITE)

def sc_cat_puff(cv, t, dur, p):
    k = ease((t - 0.5) / 1.5)
    rnd = random.Random(9)
    cx, cy = 480, 500
    for i in range(46):
        a = i * 2 * math.pi / 46; r0 = 210; r1 = r0 + (40 + rnd.random() * 24) * k
        cv.poly([(cx + (r0 - 6) * math.cos(a - 0.06) * 1.25, cy + (r0 - 6) * math.sin(a - 0.06) * 0.78), (cx + r1 * math.cos(a) * 1.25, cy + r1 * math.sin(a) * 0.78), (cx + (r0 - 6) * math.cos(a + 0.06) * 1.25, cy + (r0 - 6) * math.sin(a + 0.06) * 0.78)], (70, 70, 84))
    cv.ell(cx, cy, 262, 166, fill=(70, 70, 84)); cv.ell(cx + 230, cy - 120, 92, 82, fill=(70, 70, 84))
    cv.poly([(cx + 170, cy - 190), (cx + 200, cy - 290), (cx + 250, cy - 200)], (70, 70, 84)); cv.poly([(cx + 250, cy - 200), (cx + 290, cy - 290), (cx + 320, cy - 170)], (70, 70, 84))
    cv.ell(cx + 214, cy - 128, 16, 22, fill=(255, 230, 90)); cv.ell(cx + 262, cy - 128, 16, 22, fill=(255, 230, 90))
    cv.line([(cx - 250, cy), (cx - 350, cy - 130 - 20 * k)], (70, 70, 84), 30)
    cv.text(480, 790, "tampak lebih besar saat terancam", 34, (255, 235, 140))

def sc_evolution(cv, t, dur, p):
    cv.ell(220, 400, 150, 150, fill=FUR)
    for i in range(24):
        a = i * math.pi / 12; cv.line([(220 + 140 * math.cos(a), 400 + 140 * math.sin(a)), (220 + 178 * math.cos(a), 400 + 178 * math.sin(a))], FUR, 9)
    cv.ell(220, 430, 92, 84, fill=(222, 176, 134)); cv.ell(190, 400, 11, 11, fill=INK); cv.ell(250, 400, 11, 11, fill=INK); cv.line([(190, 460), (250, 460)], INK, 5)
    arrow(cv, 400, 400, 560, 400, (255, 235, 140), 10, 30)
    cv.ell(730, 400, 128, 136, fill=SKIN); cv.ell(695, 380, 10, 10, fill=INK); cv.ell(765, 380, 10, 10, fill=INK); cv.line([(690, 450), (770, 450)], (150, 60, 70), 5)
    cv.pie(730, 372, 128, 140, 180, 360, HAIR)
    cv.text(220, 650, "bulu lebat", 36, WHITE); cv.text(730, 650, "rambut halus", 36, WHITE)
    cv.text(480, 110, "warisan nenek moyang", 40, (255, 235, 140)); cv.text(480, 780, "fungsi hangat & menakuti hampir hilang", 30, WHITE)

def sc_triggers(cv, t, dur, p):
    items = [("dingin", COLD), ("takut", (255, 180, 100)), ("terharu", (255, 150, 190))]
    for i, (name, col) in enumerate(items):
        k = ease((t - 0.4 - i * 0.8) / 0.6); x = 170 + i * 310
        cv.ell(x, 400, 130 * k, 130 * k, fill=with_alpha(col, 235 * k))
        if k > 0.5:
            if i == 0: snow(cv, x, 400, 78, WHITE, 9)
            if i == 1:
                cv.ell(x - 38, 380, 16, 20, fill=INK); cv.ell(x + 38, 380, 16, 20, fill=INK); cv.ell(x, 450, 30, 38, fill=INK)
            if i == 2: heart(cv, x, 395, 58, WHITE)
        cv.text(x, 600, name, 40, WHITE)
    cv.text(480, 130, "pemicu merinding", 42, (255, 235, 140))

def sc_music(cv, t, dur, p):
    headphones(cv, 480, 520, 1.6)
    for i in range(5):
        ph = (t * 0.45 + i / 5) % 1; note(cv, 220 + i * 130, 400 - ph * 300, 44, with_alpha((255, 220, 90), 255 * (1 - ph)))
    cv.rr(320, 680, 640, 760, 36, fill=with_alpha(HIGH, 235)); cv.text(480, 720, "merinding", 40, INK)

def sc_jacket(cv, t, dur, p):
    cv.rr(300, 250, 620, 640, 40, fill=(70, 112, 222)); cv.poly([(300, 280), (160, 520), (230, 560), (320, 420)], (60, 100, 205)); cv.poly([(620, 280), (760, 520), (690, 560), (600, 420)], (60, 100, 205))
    cv.line([(460, 250), (460, 640)], (230, 235, 250), 8)
    lv = 0.25 + 0.6 * ease(t / 2.5)
    cv.rr(790, 190, 850, 700, 30, fill=(255, 255, 255, 60), outline=(230, 235, 250), w=4); cv.rr(800, 700 - 500 * lv, 840, 692, 24, fill=(255, 110, 90))
    cv.ell(820, 710, 42, 42, fill=(255, 110, 90)); cv.text(460, 740, "pakaian hangat", 36, WHITE)

def sc_heart_ok(cv, t, dur, p):
    s = 150 * (1 + 0.08 * wave01(t, 1.4)); heart(cv, 480, 360, s)
    k = ease((t - 0.6) / 0.6); cv.ell(480, 380, 60 * k, 60 * k, fill=with_alpha(WHITE, 255 * k)); check(cv, 480, 385, 46 * k, (255, 100, 140), 12)
    stars(cv, 480, 380, t, n=8, r=280); cv.text(480, 740, "tubuhmu merespons normal", 36, WHITE)

def sc_goose_check(cv, t, dur, p):
    k = ease(t / 0.6)
    capsule(cv, (60, 470), (520, 470), 200, SKIN)
    rnd = random.Random(5)
    for i in range(18):
        x, yy = rnd.uniform(100, 460), rnd.uniform(400, 540); cv.ell(x, yy, 9, 9, fill=(238, 190, 146)); cv.ell(x - 2, yy - 2, 4, 4, fill=(255, 232, 205))
    r = 160 * k; cv.ell(730, 440, r, r, fill=with_alpha(HIGH, 255 * k)); check(cv, 730, 445, 130 * k, INK, 22)
    stars(cv, 730, 440, t, n=8, r=230); cv.text(730, 700, "Normal", 56, WHITE)

for _n, _f in list(globals().items()):
    if _n.startswith("sc_"): _sc.SCENES[_n[3:]] = _f
