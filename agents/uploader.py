"""Agent Uploader (Composio -> channel 'My VE Channel').
Catatan hasil uji: YOUTUBE_UPLOAD_VIDEO menghasilkan video 'Deleted video' (gagal diproses YouTube),
sedangkan YOUTUBE_MULTIPART_UPLOAD_VIDEO berhasil terproses. Karena itu memakai multipart.
Sambungan yang benar: COMPOSIO_CONNECTED_ACCOUNT_ID = youtube_masai-coital (alias 'my ve channel')."""
import os, subprocess, time

def _meta(ctx):
    i = ctx["idea"]
    title = (i["title"][:88] + " #Shorts")[:100]
    desc = f"{i['description']}\n\n{i['hook']}\n\n#Shorts #FaktaUnik #" + " #".join(t.replace(" ", "") for t in i["tags"][:5])
    return title, desc, i["tags"] + ["Shorts"]

def _standardize(path):
    """Encode ulang ke profil yang disarankan YouTube (H.264 High, AAC 44.1k stereo)."""
    out = path.replace(".mp4", "_yt.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path, "-c:v", "libx264", "-preset", "veryfast",
                    "-profile:v", "high", "-level", "4.0", "-pix_fmt", "yuv420p", "-r", "30", "-g", "60", "-crf", "21",
                    "-c:a", "aac", "-ar", "44100", "-ac", "2", "-b:a", "128k", "-movflags", "+faststart", out], check=True)
    return out

def _composio(ctx, title, desc, tags, privacy):
    from composio import Composio
    c = Composio(api_key=os.environ["COMPOSIO_API_KEY"])
    path = _standardize(ctx["video"])
    f = c.files.upload(file=path, tool_slug="YOUTUBE_MULTIPART_UPLOAD_VIDEO", toolkit_slug="youtube")
    d = f if isinstance(f, dict) else (f.model_dump() if hasattr(f, "model_dump") else vars(f))
    args = {"title": title, "description": desc, "tags": tags, "categoryId": "24", "privacyStatus": privacy,
            "videoFile": {"name": d["name"], "mimetype": d["mimetype"], "s3key": d["s3key"]}}
    kw = dict(user_id=os.environ["COMPOSIO_USER_ID"], arguments=args)
    if os.environ.get("COMPOSIO_CONNECTED_ACCOUNT_ID"):
        kw["connected_account_id"] = os.environ["COMPOSIO_CONNECTED_ACCOUNT_ID"]
    try:
        res = c.tools.execute("YOUTUBE_MULTIPART_UPLOAD_VIDEO", dangerously_skip_version_check=True, **kw)
    except TypeError:
        res = c.tools.execute("YOUTUBE_MULTIPART_UPLOAD_VIDEO", **kw)
    if not res.get("successful", True):
        raise RuntimeError(f"composio upload gagal: {res.get('error')}")
    return res

def _youtube(ctx, title, desc, tags, privacy):
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload
    cr = Credentials(None, refresh_token=os.environ["YT_REFRESH_TOKEN"], token_uri="https://oauth2.googleapis.com/token",
                     client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"],
                     scopes=["https://www.googleapis.com/auth/youtube.upload"])
    yt = build("youtube", "v3", credentials=cr)
    body = {"snippet": {"title": title, "description": desc, "tags": tags, "categoryId": "24"},
            "status": {"privacyStatus": privacy, "selfDeclaredMadeForKids": False}}
    return yt.videos().insert(part="snippet,status", body=body,
                              media_body=MediaFileUpload(ctx["video"], mimetype="video/mp4", resumable=True)).execute()

def run(ctx: dict) -> dict:
    title, desc, tags = _meta(ctx)
    privacy = os.environ.get("PRIVACY", "public")
    backend = os.environ.get("UPLOAD_BACKEND", "composio")
    if os.environ.get("DRY_RUN") == "1":
        ctx["log"](f"uploader DRY_RUN: {title}"); return ctx
    deadline = time.time() + float(os.environ.get("MAX_WAIT_HOURS", "5")) * 3600
    other_errors = 0
    while True:
        try:
            res = (_composio if backend == "composio" else _youtube)(ctx, title, desc, tags, privacy)
            ctx["upload_result"] = str(res)[:300]
            ctx["log"](f"uploader[{backend}] terkirim: {title} ({privacy}) - cek status 'processed' di YouTube Studio")
            return ctx
        except Exception as e:
            msg = str(e)
            quota = any(k in msg for k in ("429", "403", "uota", "rate limit", "Rate"))
            if quota and time.time() < deadline:
                ctx["log"]("uploader: kuota harian habis, coba lagi 20 menit lagi")
                time.sleep(1200); continue
            other_errors += 1
            if quota or other_errors >= 3: raise
            ctx["log"](f"uploader error {other_errors}/3: {msg[:150]}"); time.sleep(30)
