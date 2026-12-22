"""Scene topik 'Kenapa jari keriput saat direndam?'. Mendaftar sendiri ke scenes.SCENES."""
import math, random
from .scenes import *
from . import scenes as _sc

WATER = (96, 190, 255)
BLOOD = (220, 60, 70)
TISSUE = (236, 170, 160)
WR = (186, 126, 92)

def capsule(cv, p0, p1, w, color):
    cv.line([p0, p1], color, w); cv.ell(p0[0], p0[1], w / 2, w / 2, fill=color); cv.ell(p1[0], p1[1], w / 2, w / 2, fill=color)

def finger(cv, cx, yb, w, h, wr=0.0, t=0.0):
    cv.rr(cx - w / 2, yb - h, cx + w / 2, yb, w / 2, fill=SKIN)
    cv.rr(cx - w * 0.28, yb - h + w * 0.16, cx + w * 0.28, yb - h + w * 0.68, w * 0.2, fill=(255, 238, 228))
    if wr > 0.04:
        for k in range(6):
            y = yb - h * 0.62 + k * h * 0.075
            pts = [(cx - w * 0.42 + u * w * 0.84, y + math.sin(u * 8 + k * 1.3) * w * 0.07 * wr) for u in [i / 14 for i in range(15)]]
            cv.line(pts, with_alpha(WR, 255 * min(1, wr * 1.2)), 3)

def hand(cv, cx, cy, s, wr=0.0, t=0.0):
    cv.rr(cx - 125 * s, cy - 10 * s, cx + 125 * s, cy + 190 * s, 56 * s, fill=SKIN)
    capsule(cv, (cx - 105 * s, cy + 70 * s), (cx - 190 * s, cy - 40 * s), 58 * s, SKIN)
    for i, (dx, h) in enumerate([(-84, 150), (-28, 185), (28, 172), (84, 138)]):
        finger(cv, cx + dx * s, cy + 10 * s, 52 * s, h * s, wr, t)

def waterline(cv, y, t, color=WATER, amp=10):
    pts = [(0, 870), (0, y)] + [(i * 24, y + amp * math.sin(i * 0.5 + t * 2.5)) for i in range(0, 41)] + [(960, 870)]
    cv.poly(pts, with_alpha(color, 130))

def sc_finger_hook(cv, t, dur, p):
    wr = ease(t / 3.0)
    hand(cv, 480, 330, 1.45, wr, t); waterline(cv, 640, t)
    for x, y in ((120, 170), (850, 210), (860, 520)): cv.text(x, y + 12 * math.sin(t * 2 + x), "?", 80, (255, 220, 90))

def sc_swell_myth(cv, t, dur, p):
    k = 1 + 0.06 * wave01(t, 1.2)
    finger(cv, 480, 700, 170 * k, 520 * k, 0.0, t)
    for i in range(4):
        ph = (t * 0.6 + i / 4) % 1
        arrow(cv, 170 + ph * 100, 330 + i * 80, 280 + ph * 100, 330 + i * 80, WATER, 8, 24)
        arrow(cv, 790 - ph * 100, 330 + i * 80, 680 - ph * 100, 330 + i * 80, WATER, 8, 24)
    cv.text(480, 100, "dikira kulit menyerap air", 40, WHITE); cross(cv, 480, 470, 400, with_alpha(LOW, 150), 24)
    cv.pill(480, 800, "anggapan lama", 34, (255, 214, 90))

def sc_nerve_brain(cv, t, dur, p):
    brain(cv, 220, 200, 95, glow=wave01(t, 0.9))
    P = ((300, 250), (520, 200), (560, 420), (700, 520))
    cv.line([bez(*P, i / 40) for i in range(41)], (255, 235, 140), 8); travel(cv, *P, t, (255, 245, 190), n=6, r=11, speed=0.55)
    finger(cv, 740, 780, 120, 330, ease((t - 1.0) / 2.0), t); waterline(cv, 700, t, amp=7)
    cv.text(300, 450, "sinyal saraf", 36, (255, 235, 140), "mm"); cv.text(230, 330, "otak", 30, WHITE)

def sc_vessel_squeeze(cv, t, dur, p):
    k = ease((t - 0.6) / 2.2)
    cv.rr(80, 160, 880, 700, 120, fill=SKIN, outline=SKIN_D, w=6); cv.rr(150, 240, 810, 620, 90, fill=TISSUE)
    th = 70 - 48 * k
    cv.rr(100, 430 - th / 2, 860, 430 + th / 2, th / 2, fill=with_alpha(BLOOD, 255))
    for i in range(8):
        x = 130 + ((t * 120 + i * 95) % 700); cv.ell(x, 430, 12, min(12, th / 2 - 3) + 1, fill=(255, 150, 150))
    cv.text(480, 115, "pembuluh darah di ujung jari", 36, WHITE)
    cv.text(480, 770, "menyempit" if k > 0.5 else "normal", 48, (255, 235, 140))
    if k > 0.2: arrow(cv, 480, 330, 480, 395, (255, 235, 140), 8, 24); arrow(cv, 480, 530, 480, 465, (255, 235, 140), 8, 24)

def sc_skin_fold(cv, t, dur, p):
    k = ease((t - 0.5) / 2.5); top = 330 + 70 * k
    cv.rr(120, top, 840, 640, 20, fill=TISSUE)
    pts = [(120 + i * 12, top - 6 + 34 * k * math.sin(i * 0.55)) for i in range(0, 61)]
    cv.line(pts, SKIN, 26)
    cv.line(pts, WR, 3)
    cv.text(480, 700, "jaringan menyusut", 36, WHITE); cv.text(480, 755, "kulit tertarik & berlipat", 36, (255, 235, 140))
    arrow(cv, 480, 190, 480, 280, (255, 235, 140), 8, 24); cv.text(480, 150, "kulit", 34, WHITE)

def sc_nerve_cut(cv, t, dur, p):
    for x, ok in ((270, True), (690, False)):
        finger(cv, x, 700, 150, 430, ease(t / 2.0) if ok else 0.0, t)
        cv.line([(x, 170), (x, 255 if not ok else 270)], (255, 235, 140), 8)
        if not ok:
            cv.line([(x, 330), (x, 270)], (255, 235, 140), 8); cross(cv, x, 300, 60, LOW, 12)
    cv.text(270, 120, "saraf normal", 34, HIGH); cv.text(690, 120, "saraf rusak", 34, LOW)
    cv.pill(270, 790, "keriput", 34, HIGH); cv.pill(690, 790, "tidak keriput", 34, LOW)

def sc_river(cv, t, dur, p):
    finger(cv, 480, 800, 330, 700, 0.0, t)
    rnd = random.Random(3)
    branches = []
    for b in range(5):
        x0 = 340 + b * 70; pts = [(x0, 340)]
        for j in range(1, 7): pts.append((pts[-1][0] + rnd.uniform(-26, 26), 340 + j * 52))
        branches.append(pts); cv.line(pts, WR, 7)
    for b in range(3):
        pts = [(380 + b * 100, 520), (440 + b * 100, 560), (500 + b * 100, 600)]; cv.line(pts, WR, 5)
    for i, pts in enumerate(branches):
        ph = (t * 0.45 + i * 0.2) % 1; idx = ph * (len(pts) - 1); a = int(idx); f = idx - a
        x = pts[a][0] + (pts[min(a + 1, len(pts) - 1)][0] - pts[a][0]) * f; y = pts[a][1] + (pts[min(a + 1, len(pts) - 1)][1] - pts[a][1]) * f
        cv.ell(x, y, 11, 11, fill=with_alpha(WATER, 255))
    cv.text(480, 100, "pola keriput = alur cabang sungai", 36, WHITE)

def sc_grip(cv, t, dur, p):
    cv.text(260, 120, "jari licin", 36, LOW); cv.text(700, 120, "jari keriput", 36, HIGH)
    slip = 90 * ((t * 0.5) % 1)
    cv.rr(140, 250 + slip, 260, 470 + slip, 26, fill=(190, 225, 255, 200), outline=WHITE, w=3)
    capsule(cv, (40, 360), (140, 360), 70, SKIN); capsule(cv, (380, 360), (260, 360), 70, SKIN)
    arrow(cv, 200, 500 + slip, 200, 600 + slip, LOW, 8, 24)
    cv.rr(580, 250, 700, 470, 26, fill=(190, 225, 255, 200), outline=WHITE, w=3)
    capsule(cv, (480, 360), (580, 360), 70, SKIN); capsule(cv, (820, 360), (700, 360), 70, SKIN)
    for k in range(5):
        cv.line([(515, 335 + k * 12), (550, 335 + k * 12 + 4)], WR, 3); cv.line([(745, 335 + k * 12), (780, 335 + k * 12 + 4)], WR, 3)
    check(cv, 640, 620, 70, HIGH, 14)
    cv.text(480, 790, "seperti ban bertapak di jalan basah", 34, (255, 235, 140))

def sc_calm(cv, t, dur, p):
    wr = 1 - ease((t - 0.8) / 4.0)
    hand(cv, 340, 330, 1.15, wr, t)
    cv.arc(740, 330, 120, 270, 270 + 360 * min(1, t / max(3.0, dur * 0.7)), (255, 235, 140), 20)
    cv.text(740, 330, "hilang", 40, WHITE); cv.text(740, 400, "sendiri", 40, WHITE)
    check(cv, 740, 600, 70, HIGH, 16); cv.text(480, 790, "normal dan sementara", 34, WHITE)

def sc_towel(cv, t, dur, p):
    sw = 30 * math.sin(t * 3)
    cv.rr(100 + sw, 220, 420 + sw, 620, 24, fill=(120, 170, 235))
    for i in range(6): cv.line([(100 + sw, 270 + i * 60), (420 + sw, 270 + i * 60)], (190, 215, 250), 6)
    cv.rr(560, 420, 760, 620, 30, fill=(250, 230, 240)); cv.rr(550, 380, 770, 440, 18, fill=(230, 120, 170))
    for i in range(3): cv.ell(660 + (i - 1) * 50, 330 - 20 * wave01(t, 1.2, i), 14, 20, fill=with_alpha(WATER, 220))
    cv.text(260, 700, "handuk bersih", 32, WHITE); cv.text(660, 700, "pelembap", 32, WHITE)

def sc_doctor(cv, t, dur, p):
    k = 1 + 0.05 * wave01(t, 1.2)
    cv.ell(480, 400, 200 * k, 200 * k, fill=WHITE)
    cv.rr(440, 290, 520, 510, 14, fill=(230, 60, 70)); cv.rr(370, 360, 590, 440, 14, fill=(230, 60, 70))
    cv.pill(480, 700, "ada yang janggal? periksakan", 36, (255, 214, 90)); cv.text(480, 780, "ke dokter", 40, WHITE)

def sc_hand_check(cv, t, dur, p):
    k = ease(t / 0.6)
    hand(cv, 300, 330, 1.2, 0.8, t)
    r = 150 * k; cv.ell(720, 440, r, r, fill=with_alpha(HIGH, 255 * k)); check(cv, 720, 445, 120 * k, INK, 22)
    stars(cv, 720, 440, t, n=8, r=220); cv.text(720, 690, "Aman", 56, WHITE)

for _n, _f in list(globals().items()):
    if _n.startswith("sc_"): _sc.SCENES[_n[3:]] = _f
