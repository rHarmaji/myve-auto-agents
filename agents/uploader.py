"""Agent Uploader: unggah otomatis tanpa konfirmasi. Backend: composio (akun 'my ve') atau YouTube API langsung."""
import os

def _meta(ctx):
    i = ctx["idea"]
    title = (i["title"][:88] + " #Shorts")[:100]
    desc = f"{i['description']}\n\n{i['hook']}\n\n#Shorts #FaktaUnik #" + " #".join(t.replace(" ", "") for t in i["tags"][:5])
    return title, desc, i["tags"] + ["Shorts"]

def _composio(ctx, title, desc, tags, privacy):
    from composio import Composio
    c = Composio(api_key=os.environ["COMPOSIO_API_KEY"])
    args = {"title": title, "description": desc, "tags": tags, "categoryId": "24",
            "privacyStatus": privacy, "videoFilePath": ctx["video"]}
    kw = dict(user_id=os.environ["COMPOSIO_USER_ID"], arguments=args)
    if os.environ.get("COMPOSIO_CONNECTED_ACCOUNT_ID"):
        kw["connected_account_id"] = os.environ["COMPOSIO_CONNECTED_ACCOUNT_ID"]
    try:
        res = c.tools.execute("YOUTUBE_UPLOAD_VIDEO", dangerously_skip_version_check=True, **kw)
    except TypeError:
        res = c.tools.execute("YOUTUBE_UPLOAD_VIDEO", **kw)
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
    res = (_composio if backend == "composio" else _youtube)(ctx, title, desc, tags, privacy)
    ctx["upload_result"] = str(res)[:300]
    ctx["log"](f"uploader[{backend}] sukses: {title} ({privacy})")
    return ctx
