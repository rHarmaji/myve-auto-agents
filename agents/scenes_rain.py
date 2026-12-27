"""Scene topik 'Kenapa tanah beraroma setelah hujan?'. Mendaftar sendiri ke scenes.SCENES."""
import math, random
from .scenes import *
from . import scenes as _sc

SOIL, SOIL_D, DROP = (112, 78, 56), (84, 58, 42), (110, 198, 255)
GEO = (190, 235, 120)

def cloud(cv, cx, cy, s=1.0, col=(214, 222, 240)):
    for dx, dy, r in ((-90, 20, 62), (-20, -20, 82), (70, -4, 68), (130, 30, 52), (20, 36, 70)): cv.ell(cx + dx * s, cy + dy * s, r * s, r * s, fill=col)

def drop(cv, x, y, s=1.0, col=DROP):
    cv.poly([(x, y - 30 * s), (x - 16 * s, y + 4 * s), (x + 16 * s, y + 4 * s)], col); cv.ell(x, y + 6 * s, 17 * s, 17 * s, fill=col)

def molecule(cv, x, y, r=11, col=GEO): cv.poly([(x + r * math.cos(math.pi / 3 * i + 0.5), y + r * math.sin(math.pi / 3 * i + 0.5)) for i in range(6)], col, (255, 255, 255, 180))

def bacterium(cv, x, y, a, t, col=(255, 190, 110)):
    c, s = math.cos(a), math.sin(a)
    cv.line([(x - 26 * c, y - 26 * s), (x + 26 * c, y + 26 * s)], col, 26); cv.ell(x - 26 * c, y - 26 * s, 13, 13, fill=col); cv.ell(x + 26 * c, y + 26 * s, 13, 13, fill=col)
    cv.line([(x - 30 * c, y - 30 * s), (x - 52 * c, y - 52 * s + 8 * math.sin(t * 6))], col, 4)

def nose(cv, x, y, s=1.0):
    cv.ell(x, y, 120 * s, 150 * s, fill=SKIN); cv.poly([(x + 60 * s, y - 20 * s), (x + 190 * s, y + 70 * s), (x + 70 * s, y + 90 * s)], SKIN); cv.ell(x + 120 * s, y + 70 * s, 12 * s, 9 * s, fill=SKIN_D)
    cv.ell(x - 10 * s, y - 40 * s, 12 * s, 12 * s, fill=INK)

def ground(cv, y, dry=False):
    cv.rr(0, y, 960, 870, 0, fill=SOIL); cv.rr(0, y, 960, y + 26, 0, fill=SOIL_D)
    if dry:
        for pts in (((100, y + 30), (150, y + 80), (130, y + 140)), ((400, y + 30), (440, y + 90), (420, y + 150), (460, y + 190)), ((700, y + 30), (740, y + 70), (720, y + 130))): cv.line(pts, (60, 38, 28), 6)

def sc_rain_hook(cv, t, dur, p):
    cloud(cv, 360, 190, 1.2); ground(cv, 640)
    for i in range(14):
        ph = (t * 0.7 + i / 14) % 1; drop(cv, 150 + (i * 53) % 440, 300 + ph * 330, 0.7)
    nose(cv, 740, 430, 0.8)
    for i in range(5):
        ph = (t * 0.5 + i / 5) % 1; molecule(cv, 560 + ph * 90, 600 - ph * 170 + 10 * math.sin(i * 3), 9, with_alpha(GEO, 255 * (1 - ph)))
    cv.text(860, 200, "?", int(100 + 14 * wave01(t, 1.0)), (255, 220, 90))

def sc_word(cv, t, dur, p):
    k1, k2 = ease((t - 0.5) / 0.6), ease((t - 1.6) / 0.6)
    cv.text(480, 260, "petrichor", 110, WHITE)
    cv.rr(90, 380, 450, 520, 36, fill=with_alpha((255, 214, 90), 235 * k1)); cv.text(270, 435, "petra", 50, INK); cv.text(270, 490, "= batu", 36, INK)
    cv.rr(510, 380, 870, 520, 36, fill=with_alpha(AIR, 235 * k2)); cv.text(690, 435, "ichor", 50, INK); cv.text(690, 490, "= cairan para dewa", 30, INK)
    cv.text(480, 670, "istilah dari dua peneliti Australia, 1964", 34, (255, 235, 140))

def sc_soil_bact(cv, t, dur, p):
    ground(cv, 330); rnd = random.Random(8)
    for i in range(14): cv.ell(rnd.uniform(40, 920), rnd.uniform(400, 840), rnd.uniform(10, 26), rnd.uniform(8, 18), fill=(150, 112, 86))
    for i, (x, y) in enumerate(((250, 520), (520, 620), (760, 500))):
        bacterium(cv, x, y, 0.4 + i, t)
        for j in range(3):
            ph = (t * 0.45 + i * 0.3 + j / 3) % 1; molecule(cv, x + 20 + 40 * ph * math.cos(j * 2.1), y - 30 - 130 * ph, 11, with_alpha(GEO, 255 * (1 - ph)))
    cv.pill(300, 200, "bakteri tanah", 36, (255, 190, 110)); cv.pill(700, 200, "geosmin", 36, GEO); arrow(cv, 340, 235, 270, 440, (255, 190, 110), 5, 18)

def sc_dry_soil(cv, t, dur, p):
    cv.ell(800, 140, 70, 70, fill=(255, 220, 90))
    for i in range(10):
        a = i * math.pi / 5; cv.line([(800 + 90 * math.cos(a), 140 + 90 * math.sin(a)), (800 + 120 * math.cos(a), 140 + 120 * math.sin(a))], (255, 220, 90), 6)
    ground(cv, 520, dry=True)
    n = int(4 + 22 * ease(t / max(3.0, dur * 0.8))); rnd = random.Random(2)
    for i in range(n): molecule(cv, rnd.uniform(60, 900), rnd.uniform(580, 800), 10)
    cv.text(480, 250, "tanah lama kering", 44, WHITE); cv.text(480, 330, "senyawa menumpuk", 38, GEO)

def sc_drop_bubble(cv, t, dur, p):
    ground(cv, 560); rnd = random.Random(6)
    for i in range(18): cv.ell(60 + i * 50, 600 + rnd.uniform(0, 60), 9, 9, fill=(60, 40, 30))
    ph = (t * 0.4) % 1; y = 130 + 410 * min(1, ph / 0.55)
    if ph < 0.55: drop(cv, 480, y, 1.4)
    else:
        sp = (ph - 0.55) / 0.45; cv.ell(480, 545, 80 + 40 * sp, 18, fill=with_alpha(DROP, 220 - 100 * sp))
        for i in range(5): cv.ell(420 + i * 30, 590 + 8 * sp * (i % 2), 6 + 6 * sp, 6 + 6 * sp, outline=WHITE, w=2)
    cv.text(480, 80, "tetes hujan menjebak gelembung udara", 34, WHITE)

def sc_aerosol(cv, t, dur, p):
    cv.rr(60, 600, 900, 760, 20, fill=with_alpha(DROP, 150))
    for i in range(6):
        ph = (t * 0.5 + i / 6) % 1; x = 160 + i * 130
        if ph < 0.5: cv.ell(x, 680 - ph * 120, 18 + 10 * ph, 18 + 10 * ph, outline=WHITE, w=3, fill=(255, 255, 255, 40))
        else:
            sp = (ph - 0.5) / 0.5
            for j in range(5): a = -math.pi / 2 + (j - 2) * 0.45; cv.ell(x + math.cos(a) * 140 * sp, 620 + math.sin(a) * 260 * sp, 6, 6, fill=with_alpha(GEO, 255 * (1 - sp)))
    cv.text(480, 150, "gelembung pecah", 44, WHITE); cv.text(480, 220, "melepas butiran aroma ke udara", 34, GEO)

def sc_wind_nose(cv, t, dur, p):
    for j in range(5):
        y = 200 + j * 110; cv.line([(40 + (t * 120 + j * 60) % 200, y), (200 + (t * 120 + j * 60) % 200, y)], with_alpha(WHITE, 130), 6)
    for i in range(8):
        u = (t * 0.3 + i / 8) % 1; molecule(cv, 60 + u * 560, 330 + 60 * math.sin(u * 8 + i) + i * 12, 10, with_alpha(GEO, 255))
    nose(cv, 760, 440, 1.0); cv.text(480, 790, "angin membawa aroma ke hidung", 34, (255, 235, 140))

def sc_sensitivity(cv, t, dur, p):
    cv.ell(310, 430, 250, 250, fill=with_alpha(DROP, 110), outline=with_alpha(WHITE, 160), w=5)
    cv.ell(310, 430, 5, 5, fill=GEO)
    k = ease((t - 0.6) / 0.8); cv.ell(710, 300, 100 * k, 100 * k, fill=(30, 36, 70), outline=WHITE, w=4); molecule(cv, 710, 300, 30 * k)
    arrow(cv, 330, 410, 620, 320, (255, 235, 140), 5, 18); nose(cv, 700, 600, 0.55)
    cv.text(310, 730, "kadar yang sangat kecil", 34, WHITE); cv.text(480, 100, "hidung manusia sangat peka", 40, (255, 235, 140))

def sc_window(cv, t, dur, p):
    cv.rr(240, 150, 720, 700, 20, fill=(70, 80, 140), outline=(220, 225, 245), w=10); cv.rr(255, 165, 705, 685, 10, fill=(40, 52, 100))
    cloud(cv, 480, 290, 0.9)
    for i in range(10):
        ph = (t * 0.8 + i / 10) % 1; drop(cv, 290 + (i * 47) % 380, 340 + ph * 300, 0.6)
    cv.line([(480, 150), (480, 700)], (220, 225, 245), 8)
    for i in range(4): molecule(cv, 480 + 30 * i, 640 - ((t * 60 + i * 40) % 160), 9, with_alpha(GEO, 220))
    cv.text(480, 790, "buka jendela saat gerimis pertama", 34, (255, 235, 140))

def sc_first_rain(cv, t, dur, p):
    cv.line([(110, 700), (850, 700)], (220, 220, 240), 5)
    k = ease(t / 1.4)
    cv.rr(190, 700 - 440 * k, 380, 700, 18, fill=with_alpha(GEO, 240)); cv.text(285, 740, "lama kering", 30, WHITE); cv.text(285, 700 - 440 * k - 40, "aroma kuat", 32, (255, 235, 140))
    cv.rr(560, 700 - 170 * k, 750, 700, 18, fill=with_alpha(AIR, 240)); cv.text(655, 740, "sering basah", 30, WHITE); cv.text(655, 700 - 170 * k - 40, "lebih lemah", 32, WHITE)
    cv.text(480, 110, "hujan pertama setelah kemarau", 38, WHITE)

def sc_mask(cv, t, dur, p):
    cv.ell(380, 440, 190, 220, fill=SKIN); cv.ell(320, 390, 16, 16, fill=INK); cv.ell(440, 390, 16, 16, fill=INK)
    cv.rr(250, 450, 510, 600, 50, fill=(130, 200, 235), outline=WHITE, w=4)
    for i in range(7):
        ph = (t * 0.5 + i / 7) % 1; x = 640 - ph * 200; y = 330 + i * 40
        if x > 520: cv.ell(x, y, 8, 8, fill=(190, 160, 120))
        else: cv.ell(520 - (i % 2) * 10, y, 8, 8, fill=(190, 160, 120, 100))
    cross(cv, 560, 300, 50, LOW, 10); cv.text(700, 520, "debu tertahan", 32, WHITE); cv.text(480, 780, "masker untuk yang mudah bersin", 34, (255, 235, 140))

def sc_rain_check(cv, t, dur, p):
    k = ease(t / 0.6)
    cloud(cv, 300, 330, 1.1)
    for i in range(7):
        ph = (t * 0.7 + i / 7) % 1; drop(cv, 180 + i * 50, 440 + ph * 260, 0.6)
    r = 160 * k; cv.ell(730, 440, r, r, fill=with_alpha(HIGH, 255 * k)); check(cv, 730, 445, 130 * k, INK, 22)
    stars(cv, 730, 440, t, n=8, r=230); cv.text(730, 700, "Gratis", 56, WHITE)

for _n, _f in list(globals().items()):
    if _n.startswith("sc_"): _sc.SCENES[_n[3:]] = _f
