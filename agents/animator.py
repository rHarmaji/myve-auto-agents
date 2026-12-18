"""Agent Animator: render 1080x1920 (9:16) @30fps, hook + fakta + suara (edge-tts gratis) -> MP4 berdurasi 1-2 menit."""
import math, os, pathlib, re, shutil, subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
OUT = pathlib.Path(__file__).resolve().parent.parent / "output"
FONT_CANDIDATES = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                   "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]
BRAND = "My VE Channel"
MIN_TOTAL, MAX_TOTAL = 65.0, 118.0
OUTRO_TEXT = "Ikuti My VE Channel untuk fakta unik lainnya."

def font(size):
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)

def ease(x):  # easeOutCubic
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=f) <= maxw: cur = trial
        else: lines.append(cur); cur = w
    return lines + [cur]

def centered(d, y, lines, f, fill, gap=14, shadow=True):
    for ln in lines:
        w = d.textlength(ln, font=f)
        x = (W - w) / 2
        if shadow: d.text((x + 4, y + 4), ln, font=f, fill=(0, 0, 0, 140))
        d.text((x, y), ln, font=f, fill=fill)
        y += f.size + gap
    return y

def gradient(pal):
    a, b = pal[0], pal[2]
    img = Image.new("RGB", (1, H))
    for y in range(H):
        k = y / H
        img.putpixel((0, y), tuple(int(a[i] * (1 - k) + b[i] * k) for i in range(3)))
    return img.resize((W, H))

def duration_of(path):
    if shutil.which("ffprobe"):
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                            "default=nw=1:nk=1", str(path)], capture_output=True, text=True)
        return float(r.stdout.strip())
    r = subprocess.run(["ffmpeg", "-i", str(path)], capture_output=True, text=True)
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r.stderr)
    return int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])

def narrate(text, path):
    try:
        subprocess.run(["edge-tts", "--voice", "id-ID-ArdiNeural", "--rate", "+0%", "--text", text,
                        "--write-media", str(path)], check=True, capture_output=True, timeout=180)
        return duration_of(path)
    except Exception:
        return 0.0

def run(ctx: dict) -> dict:
    idea, pal, bg_fn = ctx["idea"], ctx["idea"]["palette"], ctx["bg_fn"]
    facts = idea["facts"][:12]
    OUT.mkdir(exist_ok=True)
    stamp = ctx["stamp"]
    voice = OUT / f"{stamp}.mp3"
    script = " . ".join([idea["hook"]] + facts + [OUTRO_TEXT])
    vlen = narrate(script, voice) if os.environ.get("NO_TTS") != "1" else 0.0
    n = len(facts)
    total = min(MAX_TOTAL, max(MIN_TOTAL, vlen + 2.0)) if vlen else 75.0
    t_hook, t_out = 5.0, 7.0
    t_fact = (total - t_hook - t_out) / n
    ctx["duration"] = total

    base = gradient(pal)
    f_hook, f_fact, f_small, f_num = font(88), font(60), font(36), font(70)
    video = OUT / f"{stamp}.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-"]
    if vlen:
        cmd += ["-i", str(voice), "-af", "apad", "-shortest"]
    cmd += ["-c:v", "libx264", "-preset", os.environ.get("FFMPEG_PRESET", "veryfast"), "-crf", "21", "-pix_fmt", "yuv420p"]
    if os.environ.get("FFMPEG_THREADS"): cmd += ["-threads", os.environ["FFMPEG_THREADS"]]
    if vlen: cmd += ["-c:a", "aac", "-b:a", "128k"]
    cmd += ["-t", f"{total:.2f}", "-movflags", "+faststart", str(video)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    for i in range(int(total * FPS)):
        t = i / FPS
        img = base.copy()
        bg_fn(ImageDraw.Draw(img), t, W, H, pal)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)

        if t < t_hook:                      # --- HOOK ---
            k = ease(t / 0.6)
            lines = wrap(d, idea["hook"], f_hook, 900)
            h = len(lines) * (f_hook.size + 14)
            centered(d, int(H / 2 - h / 2 + (1 - k) * 120), lines, f_hook, (255, 255, 255, int(255 * k)))
        elif t < total - t_out:             # --- FAKTA ---
            idx = min(n - 1, int((t - t_hook) / t_fact)); lt = (t - t_hook) - idx * t_fact
            k = ease(lt / 0.5)
            top = int(520 + (1 - k) * 160)
            d.rounded_rectangle([70, top, W - 70, top + 760], 48, fill=(0, 0, 0, int(150 * k)))
            d.ellipse([110, top + 40, 230, top + 160], fill=(255, 255, 255, int(255 * k)))
            d.text((170, top + 100), str(idx + 1), font=f_num, fill=pal[0] + (int(255 * k),), anchor="mm")
            lines = wrap(d, facts[idx], f_fact, 840)
            y = top + 200
            for ln in lines[:6]:
                d.text((120, y), ln, font=f_fact, fill=(255, 255, 255, int(255 * k))); y += f_fact.size + 18
            d.rounded_rectangle([120, top + 700, 120 + int(840 * min(1, lt / t_fact)), top + 712], 6, fill=pal[1] + (230,))
            d.text((W / 2, 300), idea["topic"][:48], font=f_small, fill=(255, 255, 255, 200), anchor="mm")
            d.text((W / 2, 360), f"{idx + 1} / {n}", font=f_small, fill=(255, 255, 255, 160), anchor="mm")
        else:                               # --- OUTRO ---
            k = ease((t - (total - t_out)) / 0.5)
            centered(d, 760, ["Ikuti", BRAND, "untuk fakta unik", "setiap hari!"], f_hook, (255, 255, 255, int(255 * k)))
        d.text((W / 2, H - 120), BRAND, font=f_small, fill=(255, 255, 255, 180), anchor="mm")
        d.rectangle([0, H - 14, int(W * t / total), H], fill=pal[1] + (255,))
        img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
        p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait()
    if p.returncode != 0 or not video.exists():
        raise RuntimeError("ffmpeg gagal")
    ctx["video"] = str(video)
    ctx["log"](f"animator: {video.name} {total:.1f}s suara={'ya' if vlen else 'tidak'}")
    return ctx
