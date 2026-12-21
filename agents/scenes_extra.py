"""Scene tambahan: topik 'Kenapa kopi bikin melek?'. Mendaftar sendiri ke scenes.SCENES."""
import math
from .scenes import *
from . import scenes as _sc

COFFEE, CREAM, CUPC = (120, 78, 52), (236, 222, 204), (240, 240, 250)
ADEN, CAFF = (255, 150, 70), (90, 210, 255)

def hexa(cv, x, y, r, color, outline=(255, 255, 255, 200)):
    cv.poly([(x + r * math.cos(math.pi / 3 * i + math.pi / 6), y + r * math.sin(math.pi / 3 * i + math.pi / 6)) for i in range(6)], color, outline)

def cup(cv, cx, cy, s=1.0, t=0.0, steam=True):
    cv.arc(cx + 95 * s, cy - 10 * s, 52 * s, 270, 90, CUPC, 14)
    cv.poly([(cx - 105 * s, cy - 70 * s), (cx + 105 * s, cy - 70 * s), (cx + 78 * s, cy + 85 * s), (cx - 78 * s, cy + 85 * s)], CUPC)
    cv.ell(cx, cy - 70 * s, 105 * s, 20 * s, fill=COFFEE, outline=(200, 200, 215), w=3)
    cv.ell(cx, cy + 92 * s, 120 * s, 14 * s, fill=(190, 192, 214))
    if steam:
        for k in range(3):
            pts = []
            for i in range(0, 31):
                u = i / 30; ph = (t * 0.7 + k * 0.33) % 1.0
                pts.append((cx + (k - 1) * 48 * s + 14 * s * math.sin(u * 8 + t * 3 + k), cy - 100 * s - u * 120 * s - ph * 20 * s))
            cv.line(pts, with_alpha(WHITE, 150), 6)

def membrane(cv, y=470, n=4, x0=170, gap=190, lit=None):
    """Membran sel saraf + soket reseptor. Mengembalikan posisi soket."""
    cv.rr(40, y, 920, y + 34, 17, fill=(150, 120, 200))
    xs = [x0 + i * gap for i in range(n)]
    for x in xs: cv.rr(x - 38, y - 4, x + 38, y + 38, 12, fill=(30, 30, 70), outline=(200, 180, 255), w=3)
    return xs

def sc_cup_steam(cv, t, dur, p):
    cup(cv, 480, 470, 1.9, t)
    if p.get("bolt"):
        pts = [(780, 150), (700, 330), (770, 330), (700, 520), (870, 290), (795, 290), (860, 150)]
        cv.poly(pts, (255, 220, 70)); cv.text(840, 560 + 10 * math.sin(t * 3), "?", 100, (255, 140, 120))
    else:
        cv.text(790, 230 + 14 * math.sin(t * 2.4), "?", 110, (255, 220, 90)); cv.text(160, 340 + 12 * math.sin(t * 2 + 1), "?", 80, (160, 230, 255))

def sc_adenosine_buildup(cv, t, dur, p):
    lvl = 0.12 + 0.78 * ease(t / max(2.5, dur * 0.8))
    cv.rr(560, 140, 760, 730, 50, fill=(255, 255, 255, 40), outline=(220, 220, 240), w=5)
    top = 730 - 590 * lvl
    cv.rr(570, top, 750, 722, 42, fill=with_alpha(ADEN, 235))
    for i in range(8):
        ph = (t * 0.6 + i / 8) % 1; hexa(cv, 600 + (i * 37) % 120, 700 - ph * (700 - top), 14, with_alpha(ADEN, 255))
    brain(cv, 230, 330, 105, glow=wave01(t, 0.7))
    for i in range(4):
        ph = (t * 0.5 + i / 4) % 1; hexa(cv, 330 + ph * 220, 340 + 40 * math.sin(ph * 6 + i), 15, ADEN)
    cv.text(660, 105, "Adenosin", 34, ADEN); cv.text(230, 560, "otak yang terjaga", 30, WHITE)
    cv.text(230, 610, "seharian", 30, WHITE)
    cv.text(840, 150, "menumpuk", 26, ADEN, "mm"); arrow(cv, 840, 190, 840, 260, ADEN, 6, 20)

def sc_receptor_lock(cv, t, dur, p):
    xs = membrane(cv, 470, 4)
    for i, x in enumerate(xs):
        k = ease((t - 0.4 - i * 0.55) / 1.1); y = 130 + (470 - 130) * k - 30 * (1 - k)
        hexa(cv, x, y if k < 1 else 452, 30, ADEN)
    done = ease((t - 2.8) / 1.0)
    cv.ell(480, 700, 230, 110, fill=(int(90 - 40 * done), int(120 - 60 * done), int(220 - 110 * done), 255), outline=(220, 220, 255), w=4)
    cv.text(480, 700, "sel saraf melambat" if done > 0.5 else "sel saraf aktif", 34, WHITE)
    if done > 0.3: cv.text(800 + 20 * math.sin(t * 2), 620 - 10 * math.sin(t * 2), "Zzz", int(70 * done), (200, 210, 255))
    cv.text(480, 80, "adenosin menempel di reseptor", 32, ADEN)

def sc_caffeine_block(cv, t, dur, p):
    xs = membrane(cv, 470, 4)
    for i, x in enumerate(xs):
        k = ease((t - 0.2 - i * 0.4) / 0.9); y = 130 + (470 - 130) * k
        hexa(cv, x, y if k < 1 else 452, 30, CAFF)
    for i, x in enumerate(xs):
        ph = (t * 0.55 + i * 0.25) % 1.0; yy = 90 + 260 * (1 - abs(2 * ph - 1)) ** 0.8
        if t > 1.8:
            hexa(cv, x + 70 * math.sin(ph * 6), yy, 22, with_alpha(ADEN, 230)); cross(cv, x + 70 * math.sin(ph * 6), yy + 50, 20, LOW, 6)
    cv.ell(480, 700, 230, 110, fill=(255, 214, 90), outline=(255, 245, 190), w=4); cv.text(480, 700, "sel saraf tetap aktif", 32, INK)
    cv.text(480, 80, "kafein menutup reseptor", 32, CAFF)

def sc_dam(cv, t, dur, p):
    lvl = 0.25 + 0.5 * ease(t / max(3.0, dur * 0.9))
    cv.rr(470, 190, 540, 720, 8, fill=(150, 150, 175), outline=(210, 210, 230), w=3)
    top = 720 - 520 * lvl
    pts = [(60, 720), (60, top)] + [(60 + i * 24, top + 8 * math.sin(i * 0.6 + t * 3)) for i in range(0, 19)] + [(470, 720)]
    cv.poly(pts, with_alpha(ADEN, 200))
    cv.ell(505, 330, 44, 44, fill=CAFF, outline=WHITE, w=3); cv.text(505, 330, "K", 40, INK)
    cv.text(260, 150, "adenosin tetap menumpuk", 32, ADEN); cv.text(720, 560, "kantuk tertahan", 32, WHITE)
    cv.rr(560, 690, 920, 720, 10, fill=(255, 255, 255, 40))

def sc_timeline(cv, t, dur, p):
    cv.line([(110, 700), (110, 170)], (220, 220, 240), 6); cv.line([(110, 700), (880, 700)], (220, 220, 240), 6)
    cv.text(150, 150, "kadar kafein", 26, WHITE, "lm"); cv.text(870, 745, "waktu", 26, WHITE, "rm")
    prog = ease(t / max(2.5, dur * 0.75)); pts = []
    for i in range(0, 101):
        u = i / 100
        if u > prog: break
        x = 110 + u * 760; y = 700 - 470 * (1 - math.exp(-u * 9)) * math.exp(-max(0, u - 0.18) * 2.3) * 1.0
        pts.append((x, y))
    if len(pts) > 1: cv.line(pts, CAFF, 10)
    if prog > 0.18: cv.text(290, 610, "30 menit", 30, (255, 235, 140)); arrow(cv, 270, 585, 200, 480, (255, 235, 140), 5, 18)
    if prog > 0.6: cv.text(610, 250, "bertahan beberapa jam", 32, WHITE)
    cup(cv, 800, 190, 0.5, t, steam=False)

def sc_crash(cv, t, dur, p):
    cv.poly([(470, 190), (540, 190), (540, 720), (470, 720)], (150, 150, 175))
    cv.line([(470, 300), (500, 360), (480, 420), (520, 500)], LOW, 6)
    for i in range(7):
        ph = (t * 0.7 + i / 7) % 1; y = 250 + i * 60
        cv.ell(540 + ph * 260, y + 8 * math.sin(ph * 9), 26 * (1 - ph * 0.3), 14, fill=with_alpha(ADEN, 255 * (1 - ph * 0.6)))
    cv.rr(60, 340, 470, 720, 8, fill=with_alpha(ADEN, 210))
    cv.ell(740, 520, 130, 130, fill=(255, 214, 90), outline=(255, 245, 190), w=4)
    cv.line([(690, 500), (725, 515)], INK, 6); cv.line([(755, 515), (790, 500)], INK, 6); cv.arc(740, 585, 34, 200, 340, INK, 6)
    cv.text(840 + 10 * math.sin(t * 2), 360, "Zzz", 60, (200, 210, 255)); cv.text(260, 260, "kantuk datang sekaligus", 30, ADEN)

def sc_clock_moon(cv, t, dur, p):
    cx, cy, r = 360, 450, 250
    cv.ell(cx, cy, r, r, fill=(255, 255, 255, 235), outline=(220, 220, 240), w=6)
    k = ease(t / 1.5)
    cv.pie(cx, cy, r - 8, r - 8, 120, 120 + 180 * k, with_alpha(ADEN, 200))
    for i in range(12):
        a = math.radians(i * 30 - 90); cv.line([(cx + (r - 30) * math.cos(a), cy + (r - 30) * math.sin(a)), (cx + (r - 8) * math.cos(a), cy + (r - 8) * math.sin(a))], INK, 5)
    cv.line([(cx, cy), (cx + 150 * math.cos(math.radians(-60)), cy + 150 * math.sin(math.radians(-60)))], INK, 12)
    cv.line([(cx, cy), (cx + 190 * math.cos(math.radians(-90)), cy + 190 * math.sin(math.radians(-90)))], INK, 8); cv.ell(cx, cy, 14, 14, fill=INK)
    cv.arc(780, 220, 90, 40, 320, (255, 235, 140), 26); stars(cv, 780, 220, t, n=5, r=130)
    cup(cv, 780, 560, 0.7, t, steam=False); cross(cv, 780, 560, 130, LOW, 16)
    cv.text(780, 700, "6 jam sebelum tidur", 30, WHITE)

def sc_sleep(cv, t, dur, p):
    cv.rr(60, 520, 620, 640, 20, fill=(90, 110, 190)); cv.rr(60, 600, 620, 660, 10, fill=(70, 86, 160)); cv.rr(80, 470, 230, 540, 28, fill=(235, 238, 255))
    cv.ell(160, 498, 44, 44, fill=SKIN); cv.rr(230, 480, 620, 600, 26, fill=(120, 140, 230))
    for i in range(3): cv.text(300 + i * 70 + 10 * math.sin(t * 2 + i), 420 - i * 55 - ((t * 20 + i * 15) % 30), "Z", 52 - i * 8, (200, 210, 255))
    cv.rr(740, 140, 880, 700, 36, fill=(255, 255, 255, 40), outline=(220, 220, 240), w=4)
    lvl = 0.9 - 0.7 * ease(t / max(2.5, dur * 0.8)); top = 700 - 540 * lvl
    cv.rr(748, top, 872, 692, 30, fill=with_alpha(ADEN, 235)); cv.text(810, 105, "Adenosin", 28, ADEN)
    arrow(cv, 810, 740, 810, 780, (255, 235, 140), 5, 16)
    cv.text(340, 740, "turun saat tidur", 32, WHITE)

def sc_cups_limit(cv, t, dur, p):
    for i in range(3):
        k = ease((t - i * 0.4) / 0.6); cup(cv, 150 + i * 210, 430, 0.62 * k + 0.001, t, steam=False)
        if k > 0.9: check(cv, 150 + i * 210, 600, 46, HIGH, 12)
    cv.line([(690, 250), (690, 560)], (255, 235, 140), 5)
    cv.text(340, 150, "secukupnya", 40, (255, 235, 140))
    cv.rr(700, 330, 840, 560, 24, fill=(255, 255, 255, 50), outline=(220, 230, 250), w=4)
    cv.rr(710, 400 + 8 * math.sin(t * 2), 830, 552, 18, fill=with_alpha(AIR, 200)); cv.text(770, 620, "air putih", 28, AIR)

def sc_cup_check(cv, t, dur, p):
    k = ease(t / 0.6)
    cup(cv, 320, 470, 1.45, t)
    r = 160 * k; cv.ell(720, 440, r, r, fill=with_alpha(HIGH, 255 * k)); check(cv, 720, 445, 130 * k, INK, 22)
    stars(cv, 720, 440, t, n=8, r=230); cv.text(720, 700, "Bijak", 56, WHITE)

for _n, _f in list(globals().items()):
    if _n.startswith("sc_"): _sc.SCENES[_n[3:]] = _f
