# my ve — Sistem Multi-Agent Auto-Upload (gratis)

Agent LEAD (lead.py) mengatur: Ideator -> Coder -> Animator -> Uploader.
Jadwal: GitHub Actions (11:00 & 19:00 WIB), tanpa konfirmasi.

## Secrets GitHub (Settings > Secrets and variables > Actions)
- GEMINI_API_KEY  (gratis: aistudio.google.com/apikey)
- COMPOSIO_API_KEY, COMPOSIO_USER_ID  (dashboard.composio.dev)
- COMPOSIO_CONNECTED_ACCOUNT_ID  (akun YouTube "my ve": youtube_borago-aland)

## Uji pertama
Actions > my-ve-auto-post > Run workflow > privacy = private. Cek hasilnya di YouTube Studio,
lalu biarkan jadwal berjalan sendiri (public).

## Lokal (tanpa upload)
NO_TTS=1 DRY_RUN=1 python lead.py
