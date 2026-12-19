"""Pustaka ilustrasi animasi (PIL, supersampling 2x). Tiap scene menggambar di kanvas panel 960x870."""
import math
from PIL import Image, ImageDraw, ImageFont
import os

S = 2
PW, PH = 960, 870
SKIN, SKIN_D, HAIR = (255, 214, 170), (226, 170, 124), (74, 52, 42)
AIR, BONE, LOW, HIGH, WHITE, INK = (88, 200, 255), (255, 170, 60), (255, 112, 112), (120, 232, 172), (255, 255, 255), (28, 30, 46)
GREY = (150, 156, 180)
FONTS = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]
_fc = {}

def font(sz):
    sz = int(sz)
    if sz not in _fc:
        for p in FONTS:
            if os.path.exists(p):
                _fc[sz] = ImageFont.truetype(p, sz); break
        else:
            _fc[sz] = ImageFont.load_default(sz)
    return _fc[sz]

def ease(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

def wave01(t, f=1.0, ph=0.0):
    return 0.5 + 0.5 * math.sin(2 * math.pi * f * t + ph)

class Cv:
    def __init__(self):
        self.im = Image.new("RGBA", (PW * S, PH * S), (0, 0, 0, 0)); self.d = ImageDraw.Draw(self.im)
    def _p(self, pts): return [(x * S, y * S) for x, y in pts]
    def line(self, pts, fill, w=6): self.d.line(self._p(pts), fill=fill, width=max(1, int(w * S)), joint="curve")
    def poly(self, pts, fill, outline=None): self.d.polygon(self._p(pts), fill=fill, outline=outline)
    def ell(self, cx, cy, rx, ry, fill=None, outline=None, w=4):
        self.d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], fill=fill, outline=outline, width=int(w * S))
    def rr(self, x0, y0, x1, y1, r, fill=None, outline=None, w=4):
        self.d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], r * S, fill=fill, outline=outline, width=int(w * S))
    def arc(self, cx, cy, r, a0, a1, fill, w=6):
        self.d.arc([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], a0, a1, fill=fill, width=max(1, int(w * S)))
    def pie(self, cx, cy, rx, ry, a0, a1, fill):
        self.d.pieslice([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], a0, a1, fill=fill)
    def text(self, x, y, s, size, fill=WHITE, anchor="mm"):
        self.d.text((x * S, y * S), s, font=font(size * S), fill=fill, anchor=anchor)
    def pill(self, x, y, s, size, bg, fg=INK, padx=26):
        w = self.d.textlength(s, font=font(size * S)) / S + 2 * padx
        self.rr(x - w / 2, y - size * 0.95, x + w / 2, y + size * 0.95, size, fill=bg)
        self.text(x, y, s, size, fg)
    def out(self): return self.im.reduce(S)

def bez(p0, p1, p2, p3, u):
    a = (1 - u) ** 3; b = 3 * (1 - u) ** 2 * u; c = 3 * (1 - u) * u ** 2; d = u ** 3
    return (a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1])

def with_alpha(c, a): return (c[0], c[1], c[2], int(max(0, min(255, a))))

def head(cv, cx, cy, s, f=1, mouth=0.0, ear_glow=0.0, hair=True):
    """Kepala tampak samping. f=+1 menghadap kanan, -1 kiri."""
    cv.poly([(cx - 0.45 * s * f, cy + 0.7 * s), (cx + 0.3 * s * f, cy + 0.7 * s), (cx + 0.45 * s * f, cy + 1.7 * s), (cx - 0.8 * s * f, cy + 1.7 * s)], SKIN_D)
    cv.ell(cx, cy, s, 1.1 * s, fill=SKIN)
    cv.poly([(cx + 0.9 * s * f, cy - 0.12 * s), (cx + 1.3 * s * f, cy + 0.3 * s), (cx + 0.88 * s * f, cy + 0.36 * s)], SKIN)
    if hair:
        a0, a1 = (160, 335) if f > 0 else (205, 20 + 360)
        cv.pie(cx, cy - 0.02 * s, 1.03 * s, 1.12 * s, a0, a1, HAIR)
    cv.ell(cx + 0.52 * s * f, cy - 0.12 * s, 0.1 * s, 0.1 * s, fill=WHITE); cv.ell(cx + 0.56 * s * f, cy - 0.12 * s, 0.05 * s, 0.05 * s, fill=INK)
    if ear_glow > 0:
        cv.ell(cx - 0.12 * s * f, cy + 0.12 * s, 0.46 * s, 0.56 * s, fill=None, outline=with_alpha(AIR, 255 * ear_glow), w=5)
    cv.ell(cx - 0.12 * s * f, cy + 0.12 * s, 0.17 * s, 0.28 * s, fill=SKIN_D, outline=(190, 130, 90), w=2)
    mx, my = cx + 0.86 * s * f, cy + 0.62 * s
    if mouth > 0.05: cv.ell(mx, my, 0.1 * s, 0.05 * s + 0.1 * s * mouth, fill=(150, 60, 70))
    else: cv.line([(mx - 0.1 * s * f, my), (mx + 0.1 * s * f, my)], (150, 60, 70), 3)
    return {"mouth": (mx + 0.1 * s * f, my), "ear": (cx - 0.12 * s * f, cy + 0.12 * s), "top": (cx, cy - 1.1 * s)}

def waves(cv, x, y, t, color, direction=0, n=4, r0=40, gap=46, spread=70, w=6, speed=0.9):
    """Busur gelombang suara yang merambat dari (x,y); direction dalam derajat (0=kanan)."""
    for i in range(n):
        ph = (t * speed + i / n) % 1.0
        r = r0 + ph * gap * n
        a = 255 * (1 - ph) ** 1.2
        cv.arc(x, y, r, direction - spread, direction + spread, with_alpha(color, a), w)

def mic(cv, cx, cy, s=1.0, glow=0.0):
    if glow > 0: cv.ell(cx, cy - 30 * s, 110 * s, 110 * s, fill=with_alpha(AIR, 55 * glow))
    cv.rr(cx - 42 * s, cy - 120 * s, cx + 42 * s, cy + 20 * s, 42 * s, fill=(70, 76, 108), outline=(190, 196, 220), w=4)
    for k in range(5): cv.line([(cx - 34 * s, cy - 100 * s + k * 22 * s), (cx + 34 * s, cy - 100 * s + k * 22 * s)], (130, 138, 170), 3)
    cv.arc(cx, cy - 10 * s, 70 * s, 20, 160, (190, 196, 220), 6)
    cv.line([(cx, cy + 60 * s), (cx, cy + 120 * s)], (190, 196, 220), 8); cv.line([(cx - 50 * s, cy + 124 * s), (cx + 50 * s, cy + 124 * s)], (190, 196, 220), 9)

def wavef(cv, x0, y0, w, amp, freq, t, color, th=6, jitter=0.0, speed=1.0, thick_env=True):
    pts = []
    for i in range(0, 121):
        u = i / 120; x = x0 + u * w
        env = math.sin(math.pi * u) if thick_env else 1.0
        y = y0 + amp * env * (math.sin(2 * math.pi * (freq * u - speed * t)) + jitter * math.sin(2 * math.pi * (freq * 3.7 * u - 2 * t)))
        pts.append((x, y))
    cv.line(pts, color, th)

def brain(cv, cx, cy, s, glow=0.0):
    if glow > 0: cv.ell(cx, cy, 1.5 * s, 1.2 * s, fill=with_alpha((255, 150, 200), 60 * glow))
    for dx in (-0.45, 0.45):
        cv.ell(cx + dx * s, cy, 0.62 * s, 0.82 * s, fill=(255, 168, 196), outline=(210, 110, 150), w=3)
    for k in range(4):
        yy = cy - 0.5 * s + k * 0.33 * s
        cv.line([(cx - 0.9 * s, yy), (cx - 0.55 * s, yy + 0.1 * s), (cx - 0.25 * s, yy)], (210, 110, 150), 3)
        cv.line([(cx + 0.25 * s, yy), (cx + 0.55 * s, yy + 0.1 * s), (cx + 0.9 * s, yy)], (210, 110, 150), 3)

def headphones(cv, cx, cy, s):
    cv.arc(cx, cy, 90 * s, 180, 360, (210, 214, 236), 16)
    for sx in (-1, 1):
        cv.rr(cx + sx * 90 * s - 30 * s, cy - 10 * s, cx + sx * 90 * s + 30 * s, cy + 90 * s, 20 * s, fill=(110, 118, 160), outline=(210, 214, 236), w=4)

def check(cv, cx, cy, s, color=HIGH, w=16):
    cv.line([(cx - 0.5 * s, cy), (cx - 0.1 * s, cy + 0.4 * s), (cx + 0.6 * s, cy - 0.45 * s)], color, w)

def cross(cv, cx, cy, s, color=LOW, w=14):
    cv.line([(cx - 0.5 * s, cy - 0.5 * s), (cx + 0.5 * s, cy + 0.5 * s)], color, w); cv.line([(cx - 0.5 * s, cy + 0.5 * s), (cx + 0.5 * s, cy - 0.5 * s)], color, w)

def person(cv, cx, cy, s, color):
    cv.ell(cx, cy - 0.55 * s, 0.34 * s, 0.34 * s, fill=color); cv.pie(cx, cy + 0.55 * s, 0.7 * s, 0.7 * s, 180, 360, color)

def arrow(cv, x0, y0, x1, y1, color, w=8, head_sz=26):
    ang = math.atan2(y1 - y0, x1 - x0)
    cv.line([(x0, y0), (x1 - head_sz * 0.6 * math.cos(ang), y1 - head_sz * 0.6 * math.sin(ang))], color, w)
    cv.poly([(x1, y1), (x1 - head_sz * math.cos(ang - 0.45), y1 - head_sz * math.sin(ang - 0.45)), (x1 - head_sz * math.cos(ang + 0.45), y1 - head_sz * math.sin(ang + 0.45))], color)

def travel(cv, p0, p1, p2, p3, t, color, n=5, r=9, speed=0.5):
    for i in range(n):
        u = (t * speed + i / n) % 1.0; x, y = bez(p0, p1, p2, p3, u)
        cv.ell(x, y, r, r, fill=with_alpha(color, 255 * math.sin(math.pi * u)))

def stars(cv, cx, cy, t, n=6, r=150, color=(255, 235, 140)):
    for i in range(n):
        a = i * 2 * math.pi / n + t * 0.6; rr_ = r * (0.75 + 0.25 * math.sin(t * 2 + i))
        x, y = cx + rr_ * math.cos(a), cy + rr_ * math.sin(a); k = 10 + 6 * wave01(t, 1.2, i)
        cv.poly([(x, y - k), (x + k * 0.3, y - k * 0.3), (x + k, y), (x + k * 0.3, y + k * 0.3), (x, y + k), (x - k * 0.3, y + k * 0.3), (x - k, y), (x - k * 0.3, y - k * 0.3)], color)

def sc_hook_head(cv, t, dur, p):
    h = head(cv, 360, 470, 150, 1, mouth=wave01(t, 3.0))
    waves(cv, h["mouth"][0] + 10, h["mouth"][1], t, AIR, 0, n=3, r0=30, gap=36, spread=50)
    bx = 700 + 6 * math.sin(t * 2)
    cv.rr(bx - 190, 170, bx + 190, 380, 60, fill=(255, 255, 255, 235)); cv.poly([(bx - 110, 376), (bx - 150, 440), (bx - 60, 378)], (255, 255, 255, 235))
    wavef(cv, bx - 150, 275, 300, 42, 3.2, t, (70, 110, 220), 8, jitter=0.35, speed=1.2)
    cv.text(560, 118, "?", int(90 + 18 * wave01(t, 1.0)), (255, 220, 90))
    cv.text(850, 480 + 14 * math.sin(t * 2.5), "?", 80, (255, 140, 120)); cv.text(150, 250 + 12 * math.sin(t * 2 + 1), "?", 64, (160, 230, 255))

def sc_crowd(cv, t, dur, p):
    cols = [(255, 150, 120), (120, 200, 255), (160, 230, 150), (255, 210, 110), (210, 160, 255), (255, 160, 200)]
    for i in range(6):
        cx = 220 + (i % 3) * 260; cy = 330 + (i // 3) * 300; k = ease((t - i * 0.18) / 0.5)
        cv.ell(cx, cy, 108 * k, 108 * k, fill=with_alpha(cols[i], 60)); person(cv, cx, cy + 10, 110 * k, cols[i])
        cv.text(cx + 80 * k, cy - 100 * k, "?", int(60 * k) + 1, (255, 235, 140))
    cv.text(480, 760, "Hampir semua orang mengalaminya", 40, WHITE)

def sc_head_paths(cv, t, dur, p):
    cx, cy, s = 380, 520, 160
    h = head(cv, cx, cy, s, 1, mouth=wave01(t, 3.0), ear_glow=wave01(t, 1.0))
    m, e = h["mouth"], h["ear"]
    P = (m, (m[0] + 330, m[1] - 120), (cx - 520, cy - 560), (e[0] - 70, e[1] - 20))
    pts = [bez(*P, i / 60) for i in range(61)]
    cv.line(pts, with_alpha(AIR, 120), 6); travel(cv, *P, t, AIR, n=6, r=11, speed=0.45)
    waves(cv, m[0] + 8, m[1], t, AIR, 0, n=2, r0=26, gap=32, spread=45, w=5)
    pts2 = []
    for i in range(0, 41):
        u = i / 40; x = m[0] + (e[0] - m[0]) * u; y = m[1] + (e[1] - m[1]) * u
        pts2.append((x, y + 10 * math.sin(u * 30 - t * 14) * math.sin(math.pi * u)))
    cv.line(pts2, BONE, 7)
    cv.pill(750, 250, "Lewat udara", 36, AIR); cv.pill(760, 690, "Lewat tulang", 36, BONE)
    arrow(cv, 680, 280, 590, 330, AIR, 5, 18); arrow(cv, 690, 655, 600, 610, BONE, 5, 18)

def sc_two_heads(cv, t, dur, p):
    a = head(cv, 230, 520, 135, 1, mouth=wave01(t, 3.0)); b = head(cv, 730, 520, 135, -1, ear_glow=wave01(t, 1.2))
    waves(cv, a["mouth"][0] + 8, a["mouth"][1], t, AIR, 0, n=5, r0=30, gap=70, spread=34, w=7, speed=0.7)
    cv.pill(480, 250, "Cara orang lain mendengarmu", 34, (255, 255, 255, 230))

def sc_bone(cv, t, dur, p):
    cx, cy, s = 330, 380, 150
    h = head(cv, cx, cy, s, 1, mouth=wave01(t, 3.0), hair=False)
    cv.ell(cx, cy, s * 0.98, s * 1.08, fill=(240, 236, 226, 70), outline=(230, 226, 214), w=3)
    for k in range(3):
        r = 60 + k * 45 + 14 * math.sin(t * 8 - k)
        cv.arc(cx - 10, cy + 20, r, 0, 360, with_alpha(BONE, 200 - k * 55), 6)
    m, e = h["mouth"], h["ear"]
    pts = [(m[0] + (e[0] - m[0]) * i / 40, m[1] + (e[1] - m[1]) * i / 40 + 12 * math.sin(i * 0.9 - t * 14)) for i in range(41)]
    cv.line(pts, BONE, 8)
    wavef(cv, 120, 700, 720, 70, 2.0, t, LOW, 14, speed=0.8)

def sc_inner_vs_rec(cv, t, dur, p):
    k = ease(t / 0.6)
    cv.rr(60, 120, 900, 400, 40, fill=(255, 112, 112, 50)); cv.rr(60, 460, 900, 740, 40, fill=(120, 232, 172, 45))
    cv.text(170, 160, "Di kepalamu", 34, LOW, "lm"); cv.text(170, 500, "Di rekaman", 34, HIGH, "lm")
    wavef(cv, 100, 290, 760, 85 * k, 2.2, t, LOW, 16, speed=0.8)
    wavef(cv, 100, 620, 760, 60 * k, 7.0, t, HIGH, 5, jitter=0.5, speed=1.6)
    cv.text(780, 160, "dalam & berat", 30, WHITE, "rm"); cv.text(780, 500, "tipis & tinggi", 30, WHITE, "rm")

def sc_mic_air(cv, t, dur, p):
    mic(cv, 700, 480, 1.35, glow=wave01(t, 1.0))
    h = head(cv, 220, 470, 120, 1, mouth=wave01(t, 3.0))
    waves(cv, h["mouth"][0] + 8, h["mouth"][1], t, AIR, 0, n=5, r0=26, gap=62, spread=30, w=6, speed=0.7)
    cv.rr(60, 150, 520, 245, 30, fill=(255, 255, 255, 30))
    cv.line([(130, 200), (200, 200)], BONE, 8); cross(cv, 330, 198, 60, LOW, 10); cv.text(420, 200, "tulang", 30, BONE, "lm")

def sc_brain(cv, t, dur, p):
    brain(cv, 230, 470, 130, glow=wave01(t, 0.8))
    k1, k2 = ease(t / 0.5), ease((t - 0.7) / 0.5)
    cv.rr(470, 190, 910, 340, 40, fill=with_alpha(BONE, 235 * k1)); cv.text(690, 265, "Suara dari tulang", 32, INK)
    cv.text(690, 315, "sudah terbiasa", 28, INK)
    cv.rr(470, 450, 910, 600, 40, fill=with_alpha(AIR, 235 * k2)); cv.text(690, 525, "Suara rekaman", 32, INK)
    cv.text(690, 568, "terasa asing", 28, INK)
    cv.text(880, 440 + 8 * math.sin(t * 3), "?", int(70 * k2) + 1, (255, 235, 140))
    arrow(cv, 330, 430, 460, 300, BONE, 6, 22); arrow(cv, 330, 520, 460, 520, AIR, 6, 22)

def sc_headphones(cv, t, dur, p):
    headphones(cv, 480, 350, 1.8)
    pl = 1 + 0.08 * wave01(t, 1.2)
    cv.ell(480, 330, 62 * pl, 62 * pl, fill=(255, 255, 255, 240)); cv.poly([(462, 300), (462, 360), (512, 330)], (60, 90, 220))
    for i in range(7):
        x = 150 + i * 110; on = ease((t - 0.3 - i * 0.35) / 0.4)
        cv.ell(x, 690, 38, 38, fill=with_alpha(HIGH, 255) if on > 0.5 else (255, 255, 255, 40), outline=(255, 255, 255, 120), w=3)
        if on > 0.5: check(cv, x, 690, 38, INK, 7)
    cv.text(480, 790, "setiap hari, sedikit demi sedikit", 32, WHITE)

def sc_progress(cv, t, dur, p):
    for i in range(3):
        k = ease((t - i * 0.5) / 0.7); x0 = 130 + i * 270; hgt = (170 + 140 * i) * k
        cv.rr(x0, 650 - hgt, x0 + 190, 650, 24, fill=with_alpha((HIGH if i == 2 else AIR), 230))
        cv.text(x0 + 95, 700, f"Rekaman {i + 1}", 30, WHITE)
        wavef(cv, x0 + 8, 650 - hgt / 2, 174, 28 * k, 2 + i, t, INK, 5, jitter=0.9 - 0.4 * i, speed=1.4)
    arrow(cv, 140, 200, 780, 150, (255, 235, 140), 8, 30); cv.text(480, 120, "makin lancar", 36, (255, 235, 140))

def sc_mic_quiet(cv, t, dur, p):
    mic(cv, 480, 440, 1.6, glow=wave01(t, 1.0)); stars(cv, 480, 400, t, n=7, r=250)
    wavef(cv, 120, 760, 720, 30, 4, t, HIGH, 8, speed=1.0)
    cv.text(480, 150, "ruangan tenang + mikrofon bagus", 34, WHITE)

def sc_big_check(cv, t, dur, p):
    k = ease(t / 0.6)
    h = head(cv, 330, 450, 150, 1)
    r = 170 * k
    cv.ell(700, 450, r, r, fill=with_alpha(HIGH, 255 * k)); check(cv, 700, 455, 140 * k, INK, 22)
    stars(cv, 700, 450, t, n=8, r=240)
    cv.text(700, 720, "Normal", 56, WHITE)

def sc_pulse(cv, t, dur, p):
    """Cadangan generik: lingkaran berdenyut + kata kunci besar."""
    for i in range(4):
        ph = (t * 0.5 + i / 4) % 1; cv.ell(480, 400, 80 + 300 * ph, 80 + 300 * ph, outline=with_alpha(WHITE, 200 * (1 - ph)), w=6)
    cv.ell(480, 400, 90, 90, fill=with_alpha(p.get("color", AIR), 255)); cv.text(480, 400, p.get("glyph", "?"), 90, INK)
    if p.get("label"): cv.text(480, 720, p["label"], 44, WHITE)

SCENES = {k[3:]: v for k, v in globals().items() if k.startswith("sc_")}

def render_scene(name, t, dur, params=None):
    cv = Cv(); (SCENES.get(name) or sc_pulse)(cv, t, dur, params or {}); return cv.out()
