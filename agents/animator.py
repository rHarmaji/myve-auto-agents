"""Agent Animator v3 (1080x1920, 30fps).
- SATU narator: suara native Indonesia (Ardi) dengan parameter KONSTAN di semua segmen (tanpa geser nada) -> timbre sama.
- Sinkron: tiap segmen disintesis sendiri, durasinya diukur, visual mengikuti durasi itu.
- Visual: ilustrasi/diagram animasi per segmen (agents/scenes.py) + subtitle + label kunci.
- Audio: dirapikan (EQ, kompresor, loudnorm) + musik latar tipis yang dibuat otomatis."""
import asyncio, bisect, os, pathlib, re, shutil, subprocess, time, wave
from PIL import Image, ImageDraw
from . import scenes, scenes_extra, scenes_eye, scenes_finger, scenes_skin, scenes_yawn, scenes_gut, scenes_rain  # noqa: F401  (mendaftarkan scene tambahan)

W, H, FPS = 1080, 1920, 30
OUT = pathlib.Path(__file__).resolve().parent.parent / "output"
BRAND = "My VE Channel"
VOICE = os.environ.get("TTS_VOICE", "id-ID-ArdiNeural")
RATE = os.environ.get("TTS_RATE", "+4%")          # konstan untuk SEMUA segmen -> satu narator
CTA = "Kalau kamu suka fakta unik seperti ini, ikuti My VE Channel."
GAPS = {"hook": 0.9, "bahas": 0.45, "solusi": 0.5, "kesimpulan": 0.8, "cta": 0.6}
LABELS = {"hook": "PERTANYAAN", "bahas": "PEMBAHASAN", "solusi": "SOLUSI", "kesimpulan": "KESIMPULAN"}
ACCENT = {"hook": (255, 214, 90), "bahas": None, "solusi": (70, 200, 120), "kesimpulan": (255, 196, 40)}
PRON = {"arrector pili": "arektor pili", "borborygmi": "borborigmi", "petrichor": "petrikor",
        "1964": "seribu sembilan ratus enam puluh empat"}   # ejaan khusus TTS saja

def _item(x, default_v="pulse"):
    return dict(x) if isinstance(x, dict) else {"t": x, "v": default_v, "lab": ""}

def build_segments(idea):
    segs = [{"kind": "hook", "text": idea["hook"], "vis": idea.get("hook_vis", "hook_head"), "lab": "", "idx": 1, "n": 1}]
    for kind in ("bahas", "solusi"):
        items = [_item(x) for x in idea[kind][:10]]
        for i, it in enumerate(items):
            segs.append({"kind": kind, "text": it["t"], "vis": it.get("v", "pulse"), "lab": it.get("lab", ""),
                         "idx": i + 1, "n": len(items), "params": it.get("p", {"glyph": str(i + 1)})})
    segs.append({"kind": "kesimpulan", "text": idea["kesimpulan"], "vis": idea.get("kesimpulan_vis", "big_check"), "lab": "Kesimpulan", "idx": 1, "n": 1})
    segs.append({"kind": "cta", "text": CTA, "vis": None, "lab": "", "idx": 1, "n": 1})
    return segs

def tts_text(s):
    for a, b in PRON.items(): s = s.replace(a, b)
    return s

TRIM = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.04,areverse,"
        "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.04,areverse")
MASTER = ("highpass=f=75,acompressor=threshold=0.1:ratio=3:attack=8:release=120:makeup=2.5,"
          "equalizer=f=220:width_type=q:width=1:g=1.5,equalizer=f=3200:width_type=q:width=1:g=2,"
          "loudnorm=I=-16:TP=-1.5:LRA=9")

def synth(segs, d):
    """Satu panggilan TTS per segmen (alur kalimat utuh), parameter suara identik -> satu narator."""
    import edge_tts
    d.mkdir(parents=True, exist_ok=True)
    wavs = []
    for i, s in enumerate(segs):
        mp3, wav = d / f"s{i:02d}.mp3", d / f"s{i:02d}.wav"
        for att in range(3):
            try:
                asyncio.run(edge_tts.Communicate(tts_text(s["text"]), VOICE, rate=RATE).save(str(mp3))); break
            except Exception:
                if att == 2: raise
                time.sleep(2)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(mp3), "-af", f"{TRIM},apad=pad_dur={GAPS[s['kind']]}",
                        "-ar", "44100", "-ac", "1", str(wav)], check=True)
        with wave.open(str(wav)) as w: s["dur"] = w.getnframes() / w.getframerate()
        wavs.append(wav)
    lst = d / "list.txt"; lst.write_text("".join(f"file '{p}'\n" for p in wavs))
    raw = d / "voice_raw.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(raw)], check=True)
    return raw

def master_audio(raw, total, d):
    """EQ + kompresor + loudnorm pada suara, lalu campur musik latar tipis (pad akor yang dibuat otomatis)."""
    voice = d / "voice_master.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af", MASTER, "-ar", "44100", "-ac", "1", str(voice)], check=True)
    out = d / "final_audio.wav"
    T = f"{total:.2f}"
    fc = ("[1][2][3][4]amix=inputs=4:normalize=0,tremolo=f=0.18:d=0.5,lowpass=f=1100,volume=0.045,"
          f"afade=t=in:d=2,afade=t=out:st={max(0, total - 3):.2f}:d=3,aformat=channel_layouts=stereo[m];"
          "[0]aformat=channel_layouts=stereo[v];[v][m]amix=inputs=2:duration=first:normalize=0[o]")
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(voice)]
    for f in (110, 164.81, 220, 277.18): cmd += ["-f", "lavfi", "-t", T, "-i", f"sine=f={f}:r=44100"]
    cmd += ["-filter_complex", fc, "-map", "[o]", "-t", T, "-ar", "44100", str(out)]
    subprocess.run(cmd, check=True)
    return out

def gradient(pal):
    a, b = pal[0], pal[2]
    img = Image.new("RGB", (1, H))
    for y in range(H):
        k = y / H
        img.putpixel((0, y), tuple(int(a[i] * (1 - k) * 0.55 + b[i] * k) for i in range(3)))
    return img.resize((W, H))

def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=f) <= maxw: cur = trial
        else: lines.append(cur); cur = w
    return lines + [cur]

class Renderer:
    def __init__(self, idea, segs, bg_fn):
        self.idea, self.segs, self.bg_fn, self.pal = idea, segs, bg_fn, idea["palette"]
        self.base = gradient(self.pal)
        self.starts, acc = [], 0.0
        for s in segs: self.starts.append(acc); acc += s["dur"]
        self.total = acc + 0.3

    def frame(self, t):
        pal, segs = self.pal, self.segs
        si = min(len(segs) - 1, bisect.bisect_right(self.starts, t) - 1); s = segs[si]; lt = t - self.starts[si]
        k = scenes.ease(lt / 0.35)
        bg = self.base.copy(); self.bg_fn(ImageDraw.Draw(bg), t, W, H, pal)
        img = Image.blend(self.base, bg, 0.45).convert("RGBA")      # latar dibuat samar agar ilustrasi menonjol
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        kind = s["kind"]; acc = ACCENT.get(kind) or pal[0]
        if kind == "cta":
            for j, ln in enumerate(["Ikuti", BRAND, "untuk fakta unik", "setiap hari!"]):
                f = scenes.font(92 if j != 1 else 100); w = d.textlength(ln, font=f)
                d.text(((W - w) / 2, 700 + j * 120), ln, font=f, fill=(255, 255, 255, int(255 * k)) if j != 1 else acc + (int(255 * k),))
        else:
            d.text((W / 2, 112), self.idea["topic"][:46], font=scenes.font(38), fill=(255, 255, 255, 215), anchor="mm")
            label = LABELS[kind] + (f"  {s['idx']}/{s['n']}" if s["n"] > 1 else "")
            d.rounded_rectangle([W / 2 - 250, 160, W / 2 + 250, 232], 36, fill=acc + (240,))
            d.text((W / 2, 197), label, font=scenes.font(34), fill=(24, 24, 32, 255), anchor="mm")
            d.rounded_rectangle([50, 262, W - 50, 262 + scenes.PH + 20], 44, fill=(10, 12, 34, 205), outline=(255, 255, 255, 40), width=2)
            sc = scenes.render_scene(s["vis"] or "pulse", lt, s["dur"], s.get("params"))
            if k < 1: sc.putalpha(sc.getchannel("A").point(lambda v: int(v * k)))
            ov.alpha_composite(sc, (60, 272))
            if s.get("lab"):
                d.rounded_rectangle([W / 2 - 420, 1182, W / 2 + 420, 1252], 35, fill=(255, 255, 255, int(235 * k)))
                d.text((W / 2, 1217), s["lab"], font=scenes.font(36), fill=(24, 24, 40, int(255 * k)), anchor="mm")
            d.rounded_rectangle([50, 1282, W - 50, 1790], 40, fill=(0, 0, 0, 185))
            for sz in (52, 48, 44, 40, 36):
                f = scenes.font(sz); lines = wrap(d, s["text"], f, 930)
                if len(lines) * (sz + 16) <= 470: break
            y0 = 1286 + (500 - len(lines) * (sz + 16)) / 2
            for j, ln in enumerate(lines):
                d.text((W / 2, y0 + j * (sz + 16) + sz / 2), ln, font=f, fill=(255, 255, 255, int(255 * k)), anchor="mm")
        d.text((W / 2, 1850), BRAND, font=scenes.font(34), fill=(255, 255, 255, 170), anchor="mm")
        d.rectangle([0, H - 14, int(W * min(1, t / self.total)), H], fill=pal[1] + (255,))
        return Image.alpha_composite(img, ov).convert("RGB")

def run(ctx: dict) -> dict:
    idea, bg_fn = ctx["idea"], ctx["bg_fn"]
    OUT.mkdir(exist_ok=True)
    stamp = ctx["stamp"]; segs = build_segments(idea)
    raw, tmp = None, OUT / f"{stamp}_tts"
    if os.environ.get("NO_TTS") != "1":
        try: raw = synth(segs, tmp)
        except Exception as e: ctx["log"](f"animator: TTS gagal, video tanpa suara ({str(e)[:80]})")
    if not raw:
        for s in segs: s["dur"] = 6.0
    R = Renderer(idea, segs, bg_fn); total = R.total
    audio = master_audio(raw, total, tmp) if raw else None
    ctx["duration"] = total
    ctx["segments"] = [(s["kind"], round(st, 2), round(s["dur"], 2)) for s, st in zip(segs, R.starts)]
    video = OUT / f"{stamp}.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if audio: cmd += ["-i", str(audio)]
    cmd += ["-c:v", "libx264", "-preset", os.environ.get("FFMPEG_PRESET", "veryfast"), "-crf", "21", "-pix_fmt", "yuv420p"]
    if os.environ.get("FFMPEG_THREADS"): cmd += ["-threads", os.environ["FFMPEG_THREADS"]]
    if audio: cmd += ["-c:a", "aac", "-ar", "44100", "-ac", "2", "-b:a", "128k"]
    cmd += ["-t", f"{total:.2f}", "-movflags", "+faststart", str(video)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(total * FPS)):
        p.stdin.write(R.frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    if p.returncode != 0 or not video.exists(): raise RuntimeError("ffmpeg gagal")
    ctx["video"] = str(video)
    shutil.rmtree(tmp, ignore_errors=True)
    ctx["log"](f"animator: {video.name} {total:.1f}s suara={'ya' if audio else 'tidak'} segmen={len(segs)}")
    return ctx
