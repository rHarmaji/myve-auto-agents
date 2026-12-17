"""Agent Coding: LLM menulis fungsi animasi latar, lalu DIUJI di subprocess sebelum dipakai.
Jika gagal/tidak aman -> pakai default_bg bawaan. Kode yang lolos disimpan di library/."""
import hashlib, pathlib, subprocess, sys, textwrap, math, random
from . import llm

LIB = pathlib.Path(__file__).resolve().parent.parent / "library"
BANNED = ["import os","import sys","subprocess","open(","__import__","eval(","exec(","socket","requests","urllib","pathlib","shutil"]

def default_bg(d, t, W, H, pal):
    """Gelembung & lingkaran melayang (fallback)."""
    rnd = random.Random(7)
    for i in range(14):
        x0, sp, r = rnd.random()*W, 60+rnd.random()*140, 40+rnd.random()*120
        y = (H + r - (t*sp + rnd.random()*H)) % (H + 2*r) - r
        x = x0 + math.sin(t*1.3 + i)*50
        c = pal[i % 2]
        d.ellipse([x-r, y-r, x+r, y+r], outline=c, width=6)

PROMPT = """Tulis kode Python untuk animasi latar video vertikal. Topik: "{topic}".
Definisikan HANYA satu fungsi: def draw_bg(d, t, W, H, pal)
- d = PIL.ImageDraw.Draw (RGB), t = detik (float), W,H = 1080,1920, pal = [(r,g,b),(r,g,b),(r,g,b)]
- Hanya boleh import math dan random. Jangan baca/tulis file, jangan jaringan.
- Gambar bentuk geometris yang bergerak halus & bertema topik (maks ~60 bentuk, harus cepat).
- Pakai random.Random(seed) agar deterministik. Balas HANYA kode tanpa markdown."""

TEST = """
import sys, math, random
from PIL import Image, ImageDraw
ns = {}
exec(open(sys.argv[1]).read(), ns)
for t in (0.0, 1.7, 4.2, 9.9):
    im = Image.new("RGB", (1080, 1920), (10,10,10))
    ns["draw_bg"](ImageDraw.Draw(im), t, 1080, 1920, [(255,0,0),(0,255,0),(0,0,255)])
print("OK")
"""

def run(ctx: dict) -> dict:
    LIB.mkdir(exist_ok=True)
    ctx["bg_fn"] = default_bg
    ctx["bg_code"] = None
    try:
        code = llm.ask(PROMPT.format(topic=ctx["idea"]["topic"]), 0.7)
        code = code.replace("```python", "").replace("```", "").strip()
        if any(b in code for b in BANNED) or "def draw_bg" not in code:
            raise ValueError("kode ditolak filter keamanan")
        code = "import math, random\n" + code
        f = LIB / (hashlib.md5(code.encode()).hexdigest()[:8] + ".py")
        f.write_text(code)
        r = subprocess.run([sys.executable, "-c", TEST, str(f)], capture_output=True, text=True, timeout=30)
        if "OK" not in r.stdout:
            raise RuntimeError(r.stderr[-300:])
        ns = {}; exec(code, ns)
        ctx["bg_fn"], ctx["bg_code"] = ns["draw_bg"], f.name
        ctx["log"](f"coder: animasi kustom lolos uji ({f.name})")
    except Exception as e:
        ctx["log"](f"coder fallback default_bg ({str(e)[:120]})")
    return ctx
