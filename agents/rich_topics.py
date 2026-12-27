"""Topik dengan skrip percakapan lengkap + ilustrasi/diagram khusus per segmen.
Format item: {"t": narasi, "v": nama scene (agents/scenes.py), "lab": label kunci di layar}."""

B = lambda t, v, lab: {"t": t, "v": v, "lab": lab}

RICH = [
 {
  "topic": "Kenapa suaramu di rekaman terdengar aneh?",
  "hook": "Pernahkah kamu mendengar rekaman suaramu sendiri, lalu merasa, ini bukan suaraku? Kenapa bisa begitu?",
  "hook_vis": "hook_head",
  "bahas": [
   B("Tenang, kamu tidak sendirian. Hampir semua orang merasakan hal yang sama, dan ada penjelasan ilmiahnya.", "crowd", "Dialami banyak orang"),
   B("Begini penjelasannya. Saat kamu bicara, suaramu sampai ke telingamu lewat dua jalur sekaligus. Lewat udara, dan lewat tulang.", "head_paths", "Dua jalur suara"),
   B("Jalur pertama adalah udara. Inilah jalur yang dipakai orang lain untuk mendengarmu.", "two_heads", "Jalur udara"),
   B("Jalur kedua adalah getaran tulang tengkorak. Tulang menghantarkan getaran dengan baik, terutama nada-nada rendah.", "bone", "Jalur tulang"),
   B("Karena itu, di dalam kepalamu suaramu terdengar lebih dalam, berat, dan penuh.", "inner_vs_rec", "Di kepala vs di rekaman"),
   B("Sedangkan mikrofon hanya menangkap suara yang lewat udara. Tidak ada getaran tulang di sana. Makanya rekaman terdengar lebih tipis dan lebih tinggi.", "mic_air", "Mikrofon hanya menangkap udara"),
   B("Otakmu sudah terbiasa dengan versi suara yang bergetar lewat tulang. Jadi saat mendengar rekaman, otak menganggapnya asing, padahal itu suaramu.", "brain", "Otak belum terbiasa"),
  ],
  "solusi": [
   B("Lalu, bagaimana supaya terbiasa? Dengarkan rekaman suaramu secara rutin, sedikit demi sedikit.", "headphones", "Biasakan telingamu"),
   B("Latih intonasi dan tempo bicara sambil merekam dirimu sendiri, lalu bandingkan hasilnya dari waktu ke waktu.", "progress", "Rekam, latih, ulangi"),
   B("Pakai mikrofon yang bagus dan ruangan yang tenang, supaya suaramu terekam lebih jernih dan enak didengar.", "mic_quiet", "Rekaman lebih jernih"),
  ],
  "kesimpulan": "Jadi, suara di rekaman itulah yang sebenarnya didengar orang lain. Kamu hanya perlu terbiasa dengannya.",
  "kesimpulan_vis": "big_check",
  "title": "Kenapa suaramu di rekaman terdengar aneh?",
  "description": "Kenapa suaramu terasa aneh saat direkam? Ini penjelasan ilmiahnya: dua jalur suara, getaran tulang, dan cara membiasakan diri.",
  "tags": ["fakta unik", "sains", "suara", "shorts", "edukasi", "animasi"],
 },
]

try:
    from .rich_topics_more import MORE
    RICH.extend(MORE)
except ImportError:
    pass
try:
    from .rich_topics_eye import EYE
    RICH.extend(EYE)
except ImportError:
    pass
try:
    from .rich_topics_finger import FINGER
    RICH.extend(FINGER)
except ImportError:
    pass
try:
    from .rich_topics_skin import SKINT
    RICH.extend(SKINT)
except ImportError:
    pass
try:
    from .rich_topics_yawn import YAWN
    RICH.extend(YAWN)
except ImportError:
    pass
try:
    from .rich_topics_gr import GR
    RICH.extend(GR)
except ImportError:
    pass
