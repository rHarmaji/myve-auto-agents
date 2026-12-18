"""Agent Animator: 1080x1920 (9:16) @30fps.
SINKRON: suara dibuat per segmen (hook, pembahasan, solusi, kesimpulan, ajakan), durasi tiap klip diukur,
lalu tampilan visual dibuat mengikuti durasi itu. Prosodi (kecepatan & nada) divariasikan per segmen."""
import asyncio, bisect, os, pathlib, shutil, subprocess, time, wave
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
OUT = pathlib.Path(__file__).resolve().parent.parent / "output"
FONT_CANDIDATES = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                   "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]
BRAND = "My VE Channel"
VOICE = os.environ.get("TTS_VOICE", "id-ID-ArdiNeural")
CTA = "Ikuti My VE Channel untuk fakta unik lainnya."
GAPS = {"hook": 0.8, "bahas": 0.35, "solusi": 0.4, "kesimpulan": 0.7, "cta": 0.6}   # jeda setelah tiap segmen
BAHAS_P = [("+0%", "+0Hz"), ("+5%", "+3Hz"), ("-3%", "-1Hz"), ("+3%", "+2Hz"), ("-2%", "+1Hz"), ("+6%", "+3Hz")]
SOLUSI_P = [("+2%", "+3Hz"), ("+0%", "+2Hz"), ("+4%", "+4Hz"), ("+1%", "+2Hz")]
LABELS = {"hook": "PERTANYAAN", "bahas": "PEMBAHASAN", "solusi": "SOLUSI", "kesimpulan": "KESIMPULAN"}
ACCENT = {"bahas": None, "solusi": (70, 200, 120), "kesimpulan": (255, 196, 40)}

def font(size):
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)

def ease(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=f) <= maxw: cur = trial
        else: lines.append(cur); cur = w
    return lines + [cur]

def fit(d, text, maxw, maxh, sizes=(60, 54, 48, 42, 38)):
    for sz in sizes:
        f = font(sz); lines = wrap(d, text, f, maxw)
        if len(lines) * (sz + 16) <= maxh: return f, lines
    return f, lines

def centered(d, y, lines, f, fill, gap=14, shadow=True):
    for ln in lines:
        w = d.textlength(ln, font=f); x = (W - w) / 2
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

def build_segments(idea):
    bahas, solusi = idea["bahas"][:8], idea["solusi"][:4]
    segs = [{"kind": "hook", "text": idea["hook"], "idx": 1, "n": 1}]
    segs += [{"kind": "bahas", "text": t, "idx": i + 1, "n": len(bahas)} for i, t in enumerate(bahas)]
    segs += [{"kind": "solusi", "text": t, "idx": i + 1, "n": len(solusi)} for i, t in enumerate(solusi)]
    segs += [{"kind": "kesimpulan", "text": idea["kesimpulan"], "idx": 1, "n": 1},
             {"kind": "cta", "text": CTA, "idx": 1, "n": 1}]
    return segs

def prosody(seg):
    k, i = seg["kind"], seg["idx"] - 1
    if k == "hook": return "+8%", "+6Hz"          # energik, bernada naik
    if k == "kesimpulan": return "-6%", "-2Hz"    # lebih pelan & mantap
    if k == "cta": return "+4%", "+4Hz"
    r, p = (BAHAS_P if k == "bahas" else SOLUSI_P)[i % (6 if k == "bahas" else 4)]
    if seg["text"].rstrip().endswith("?"): p = "+5Hz"
    return r, p

def synth(segs, d):
    """Buat klip suara per segmen, ukur durasi nyata (termasuk jeda), gabungkan jadi satu audio."""
    import edge_tts
    d.mkdir(parents=True, exist_ok=True)
    wavs = []
    for i, s in enumerate(segs):
        mp3, wav = d / f"seg{i:02d}.mp3", d / f"seg{i:02d}.wav"
        r, p = prosody(s)
        for att in range(3):
            try:
                asyncio.run(edge_tts.Communicate(s["text"], VOICE, rate=r, pitch=p).save(str(mp3))); break
            except Exception:
                if att == 2: raise
                time.sleep(2)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(mp3), "-af", f"apad=pad_dur={GAPS[s['kind']]}",
                        "-ar", "44100", "-ac", "1", str(wav)], check=True)
        with wave.open(str(wav)) as w: s["dur"] = w.getnframes() / w.getframerate()
        wavs.append(wav)
    lst = d / "list.txt"; lst.write_text("".join(f"file '{p}'\n" for p in wavs))
    out = d / "voice.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(out)], check=True)
    return out

def run(ctx: dict) -> dict:
    idea, pal, bg_fn = ctx["idea"], ctx["idea"]["palette"], ctx["bg_fn"]
    OUT.mkdir(exist_ok=True)
    stamp = ctx["stamp"]
    segs = build_segments(idea)
    voice = None
    if os.environ.get("NO_TTS") != "1":
        try: voice = synth(segs, OUT / f"{stamp}_tts")
        except Exception as e: ctx["log"](f"animator: TTS gagal, video tanpa suara ({str(e)[:80]})")
    if not voice:
        for s in segs: s["dur"] = 5.5
    starts, acc = [], 0.0
    for s in segs: starts.append(acc); acc += s["dur"]
    total = acc + 0.3
    ctx["duration"] = total
    ctx["segments"] = [(s["kind"], round(st, 2), round(s["dur"], 2)) for s, st in zip(segs, starts)]

    base = gradient(pal)
    f_chip, f_small, f_num, f_big, f_hook = font(34), font(36), font(70), font(70), font(80)
    video = OUT / f"{stamp}.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if voice: cmd += ["-i", str(voice)]
    cmd += ["-c:v", "libx264", "-preset", os.environ.get("FFMPEG_PRESET", "veryfast"), "-crf", "21", "-pix_fmt", "yuv420p"]
    if os.environ.get("FFMPEG_THREADS"): cmd += ["-threads", os.environ["FFMPEG_THREADS"]]
    if voice: cmd += ["-c:a", "aac", "-ar", "44100", "-ac", "2", "-b:a", "128k"]
    cmd += ["-t", f"{total:.2f}", "-movflags", "+faststart", str(video)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    for i in range(int(total * FPS)):
        t = i / FPS
        si = min(len(segs) - 1, bisect.bisect_right(starts, t) - 1)
        s, lt = segs[si], t - starts[si]
        k = ease(lt / 0.4)
        img = base.copy()
        bg_fn(ImageDraw.Draw(img), t, W, H, pal)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        kind = s["kind"]
        acc_col = ACCENT.get(kind) or pal[0]
        if kind == "hook":
            pulse = 380 + int(30 * __import__("math").sin(t * 3))
            d.ellipse([W / 2 - pulse, H / 2 - pulse, W / 2 + pulse, H / 2 + pulse], outline=(255, 255, 255, 70), width=8)
            f, lines = fit(d, s["text"], 880, 700, sizes=(80, 72, 64, 56))
            h = len(lines) * (f.size + 16)
            centered(d, int(H / 2 - h / 2 + (1 - k) * 100), lines, f, (255, 255, 255, int(255 * k)), gap=16)
        elif kind == "cta":
            centered(d, 740, ["Ikuti", BRAND, "untuk fakta unik", "setiap hari!"], f_hook, (255, 255, 255, int(255 * k)))
        else:
            top = int(520 + (1 - k) * 140)
            d.rounded_rectangle([70, top, W - 70, top + 800], 48, fill=(0, 0, 0, int(160 * k)))
            d.ellipse([110, top + 40, 230, top + 160], fill=(255, 255, 255, int(255 * k)))
            badge = {"bahas": str(s["idx"]), "solusi": "\u2713", "kesimpulan": "\u2605"}[kind]
            d.text((170, top + 100), badge, font=f_num, fill=acc_col + (int(255 * k),), anchor="mm")
            f, lines = fit(d, s["text"], 840, 500)
            y = top + 200
            for ln in lines:
                d.text((120, y), ln, font=f, fill=(255, 255, 255, int(255 * k))); y += f.size + 16
            d.rounded_rectangle([120, top + 752, 120 + int(840 * min(1, lt / max(0.1, s["dur"]))), top + 764], 6, fill=acc_col + (230,))
        if kind != "cta":
            label = LABELS[kind] + (f" {s['idx']}/{s['n']}" if s["n"] > 1 else "")
            d.rounded_rectangle([W / 2 - 260, 400, W / 2 + 260, 470], 35, fill=acc_col + (230,))
            d.text((W / 2, 435), label, font=f_chip, fill=(20, 20, 20, 255), anchor="mm")
            d.text((W / 2, 300), idea["topic"][:48], font=f_small, fill=(255, 255, 255, 210), anchor="mm")
        d.text((W / 2, H - 120), BRAND, font=f_small, fill=(255, 255, 255, 180), anchor="mm")
        d.rectangle([0, H - 14, int(W * t / total), H], fill=pal[1] + (255,))
        img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
        p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait()
    if p.returncode != 0 or not video.exists():
        raise RuntimeError("ffmpeg gagal")
    ctx["video"] = str(video)
    shutil.rmtree(OUT / f"{stamp}_tts", ignore_errors=True)
    ctx["log"](f"animator: {video.name} {total:.1f}s suara={'ya' if voice else 'tidak'} segmen={len(segs)}")
    return ctx
