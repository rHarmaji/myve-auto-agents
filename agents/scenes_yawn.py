"""Scene topik 'Kenapa menguap menular?'. Mendaftar sendiri ke scenes.SCENES."""
import math
from .scenes import *
from . import scenes as _sc

CHIMP, CHIMP_L, DOG = (110, 80, 62), (214, 170, 132), (206, 160, 104)
COLD = (150, 215, 255)

def pace(t, delay=0.0, period=3.2):
    """0..1: mulut terbuka lebar saat menguap (siklus berulang)."""
    ph = ((t - delay) % period) / period
    return math.sin(math.pi * min(1, ph / 0.55)) if 0 < ph < 0.55 and t > delay else 0.0

def face(cv, cx, cy, r, y=0.0, kind="human"):
    col = {"human": SKIN, "chimp": CHIMP, "dog": DOG}[kind]
    if kind == "chimp":
        cv.ell(cx - r * 0.98, cy - r * 0.1, r * 0.3, r * 0.3, fill=CHIMP); cv.ell(cx + r * 0.98, cy - r * 0.1, r * 0.3, r * 0.3, fill=CHIMP)
    if kind == "dog":
        cv.ell(cx - r * 0.92, cy - r * 0.2, r * 0.3, r * 0.62, fill=(150, 104, 62)); cv.ell(cx + r * 0.92, cy - r * 0.2, r * 0.3, r * 0.62, fill=(150, 104, 62))
    cv.ell(cx, cy, r, r, fill=col)
    if kind == "chimp": cv.ell(cx, cy + r * 0.22, r * 0.66, r * 0.58, fill=CHIMP_L)
    if kind == "dog": cv.ell(cx, cy + r * 0.28, r * 0.5, r * 0.4, fill=(236, 210, 170))
    ey = cy - r * 0.2; sq = 1 - 0.85 * y
    for sx in (-1, 1):
        cv.ell(cx + sx * r * 0.36, ey, r * 0.12, r * 0.12 * sq + 1, fill=INK)
        if y > 0.4: cv.line([(cx + sx * r * 0.5, ey), (cx + sx * r * 0.24, ey)], INK, 5)
    if kind == "dog": cv.ell(cx, cy + r * 0.12, r * 0.14, r * 0.1, fill=INK)
    my = cy + r * (0.5 if kind == "human" else 0.55)
    if y > 0.05: cv.ell(cx, my, r * (0.16 + 0.14 * y), r * (0.05 + 0.3 * y), fill=(120, 40, 56))
    else: cv.line([(cx - r * 0.2, my), (cx + r * 0.2, my)], (140, 60, 70), 4)

def sc_yawn_hook(cv, t, dur, p):
    face(cv, 480, 430, 190, pace(t, 0.5))
    for i, (x, y) in enumerate(((150, 220), (810, 230), (170, 650), (800, 640))):
        face(cv, x, y, 80, pace(t, 1.3 + i * 0.45), "human")
    cv.text(480, 100, "?", int(100 + 14 * wave01(t, 1.0)), (255, 220, 90)); cv.text(480, 790, "ikut menguap?", 38, WHITE)

def sc_species(cv, t, dur, p):
    for i, (k, name) in enumerate((("human", "manusia"), ("chimp", "simpanse"), ("dog", "anjing"))):
        x = 170 + i * 310; face(cv, x, 400, 125, pace(t, 0.4 + i * 0.9), k); cv.text(x, 610, name, 40, WHITE)
    cv.text(480, 130, "menguap menular pada...", 40, (255, 235, 140))

def sc_triggers(cv, t, dur, p):
    cv.ell(170, 270, 80, 50, fill=WHITE, outline=INK, w=4); cv.ell(170, 270, 30, 30, fill=(64, 140, 210)); cv.ell(170, 270, 14, 14, fill=INK); cv.text(170, 370, "lihat", 34, WHITE)
    cv.ell(170, 560, 60, 80, fill=SKIN_D, outline=(190, 130, 90), w=4); cv.arc(170, 560, 28, 40, 300, (190, 130, 90), 6)
    for i in range(3): cv.arc(256, 560, 30 + i * 22 + 10 * math.sin(t * 5 - i), -40, 40, with_alpha(AIR, 220 - i * 60), 5)
    cv.text(170, 680, "dengar", 34, WHITE)
    cv.rr(120, 740, 220, 800, 10, fill=(240, 240, 250))
    for i in range(3): cv.line([(135, 758 + i * 14), (205, 758 + i * 14)], GREY, 4)
    cv.text(360, 770, "baca", 34, WHITE, "lm")
    for y in (270, 560, 770): arrow(cv, 300, y if y != 770 else 740, 470, 470, (255, 235, 140), 6, 22)
    face(cv, 700, 470, 150, pace(t, 0.8))

def sc_mirror(cv, t, dur, p):
    face(cv, 190, 440, 135, pace(t, 0.4)); face(cv, 770, 440, 135, pace(t, 1.3))
    brain(cv, 480, 360, 80, glow=wave01(t, 1.0))
    arrow(cv, 340, 420, 400, 380, (255, 235, 140), 6, 20); arrow(cv, 620, 380, 560, 420, (255, 235, 140), 6, 20)
    cv.text(480, 560, "meniru otomatis", 36, (255, 235, 140)); cv.line([(480, 140), (480, 700)], with_alpha(WHITE, 90), 3)
    cv.text(480, 120, "otak meniru orang lain", 38, WHITE)

def sc_kid_adult(cv, t, dur, p):
    face(cv, 250, 450, 90, 0.0); cv.text(250, 600, "anak kecil", 38, WHITE); cross(cv, 250, 280, 60, LOW, 12)
    cv.rr(150, 180, 350, 250, 30, fill=(255, 255, 255, 235)); cv.text(250, 215, "belum ikut", 32, INK)
    face(cv, 710, 410, 150, pace(t, 0.6)); cv.text(710, 640, "orang dewasa", 38, WHITE); check(cv, 710, 250, 60, HIGH, 12)
    cv.text(480, 790, "kemampuan ini berkembang seiring usia", 30, (255, 235, 140))

def sc_close(cv, t, dur, p):
    cx, cy = 480, 440
    face(cv, cx, cy, 90, pace(t, 0.4))
    for x, y, close, nm in ((170, 220, True, "orang dekat"), (170, 660, False, "orang asing"), (790, 220, True, "orang dekat"), (790, 660, False, "orang asing")):
        col = (255, 120, 160) if close else GREY
        cv.line([(cx, cy), (x, y)], with_alpha(col, 255 if close else 140), 14 if close else 4)
        ph = (t * 0.6) % 1
        if close: cv.ell(cx + (x - cx) * ph, cy + (y - cy) * ph, 14, 14, fill=(255, 235, 140))
        face(cv, x, y, 62, pace(t, 1.2) if close else 0.0); cv.text(x, y + 100, nm, 28, WHITE)
    cv.text(480, 100, "lebih mudah tertular dari orang dekat", 34, (255, 235, 140))

def sc_qbrain(cv, t, dur, p):
    brain(cv, 480, 440, 190, glow=wave01(t, 0.8))
    for i, (x, y) in enumerate(((220, 200), (740, 230), (200, 680), (760, 660), (480, 130))):
        cv.text(x, y + 14 * math.sin(t * 2 + i), "?", 90, (255, 220, 90))
    cv.text(480, 790, "penyebab menguap belum sepenuhnya dipahami", 30, WHITE)

def sc_brain_temp(cv, t, dur, p):
    k = wave01(t, 0.4)
    cv.ell(330, 430, 215, 175, fill=with_alpha((255, int(110 + 100 * k), int(90 + 130 * k)), 70)); brain(cv, 330, 430, 150)
    for i in range(3): arrow(cv, 330 + (i - 1) * 90, 120 + (t * 40 % 40), 330 + (i - 1) * 90, 190 + (t * 40 % 40), COLD, 8, 24)
    cv.rr(740, 190, 800, 690, 30, fill=(255, 255, 255, 60), outline=(230, 235, 250), w=4)
    cv.rr(750, 690 - 480 * (0.85 - 0.45 * k), 790, 682, 22, fill=(255, 110, 90)); cv.ell(770, 700, 40, 40, fill=(255, 110, 90))
    cv.text(480, 790, "dugaan: membantu mendinginkan otak", 32, (255, 235, 140)); cv.text(480, 100, "masih diteliti", 36, WHITE)

def sc_breath(cv, t, dur, p):
    cv.ell(330, 430, 190, 210, fill=SKIN); cv.poly([(330, 400), (290, 520), (370, 520)], SKIN_D)
    cv.ell(260, 380, 18, 18, fill=INK); cv.ell(400, 380, 18, 18, fill=INK); cv.line([(280, 600), (380, 600)], (150, 60, 70), 6)
    for i in range(4):
        ph = (t * 0.7 + i / 4) % 1; arrow(cv, 160 + i * 30, 300 + ph * 220 + 160, 300 + i * 20, 500 - 10, with_alpha(COLD, 255 * (1 - ph)), 7, 22)
    cv.rr(520, 300, 930, 560, 40, fill=with_alpha(AIR, 235)); cv.text(725, 390, "tarik napas dalam", 36, INK); cv.text(725, 450, "lewat hidung", 36, INK)

def sc_water(cv, t, dur, p):
    cv.rr(120, 330, 300, 640, 22, fill=(255, 255, 255, 70), outline=WHITE, w=4); cv.rr(130, 400 + 6 * math.sin(t * 3), 290, 632, 16, fill=with_alpha(AIR, 210))
    cv.text(210, 720, "minum air", 34, WHITE)
    x = 640 + 40 * math.sin(t * 2)
    cv.ell(x, 300, 46, 46, fill=SKIN); cv.line([(x, 346), (x, 520)], WHITE, 12)
    sw = 40 * math.sin(t * 6); cv.line([(x, 520), (x - 50 + sw, 640)], WHITE, 12); cv.line([(x, 520), (x + 50 - sw, 640)], WHITE, 12)
    cv.line([(x, 390), (x - 70 - sw, 470)], WHITE, 10); cv.line([(x, 390), (x + 70 + sw, 470)], WHITE, 10)
    cv.text(640, 720, "bergerak sebentar", 34, WHITE)

def sc_moon(cv, t, dur, p):
    cv.arc(300, 330, 140, 40, 320, (255, 235, 140), 40); stars(cv, 300, 330, t, n=6, r=220)
    for i in range(3): cv.text(500 + i * 70 + 8 * math.sin(t * 2 + i), 220 - i * 50 - ((t * 20 + i * 12) % 26), "Z", 60 - i * 10, (200, 210, 255))
    lv = 0.15 + 0.7 * ease(t / max(3.0, dur * 0.8))
    cv.rr(540, 440, 860, 600, 26, fill=(255, 255, 255, 50), outline=WHITE, w=5); cv.rr(552, 452, 552 + 296 * lv, 588, 18, fill=with_alpha(HIGH, 240)); cv.rr(860, 490, 884, 550, 8, fill=WHITE)
    cv.text(700, 680, "isi ulang energi", 34, WHITE); cv.text(480, 780, "istirahat yang cukup", 34, (255, 235, 140))

def sc_yawn_check(cv, t, dur, p):
    k = ease(t / 0.6)
    face(cv, 300, 450, 170, pace(t, 0.8))
    r = 160 * k; cv.ell(730, 440, r, r, fill=with_alpha(HIGH, 255 * k)); check(cv, 730, 445, 130 * k, INK, 22)
    stars(cv, 730, 440, t, n=8, r=230); cv.text(730, 700, "Peka", 56, WHITE)

for _n, _f in list(globals().items()):
    if _n.startswith("sc_"): _sc.SCENES["yw_" + _n[3:] if _n[3:] in ("triggers",) else _n[3:]] = _f
