"""Topik berilustrasi tambahan: kopi."""
B = lambda t, v, lab, p=None: ({"t": t, "v": v, "lab": lab, "p": p} if p else {"t": t, "v": v, "lab": lab})

MORE = [
 {
  "topic": "Kenapa kopi bikin melek?",
  "hook": "Kenapa secangkir kopi bisa membuat kita melek? Apakah kopi benar-benar memberi kita energi?",
  "hook_vis": "cup_steam",
  "bahas": [
   B("Banyak orang mengira kopi memberi energi. Padahal ceritanya tidak sesederhana itu.", "cup_steam", "Benarkah kopi memberi energi?", {"bolt": True}),
   B("Begini penjelasannya. Sepanjang hari kita terjaga, otak menghasilkan zat bernama adenosin, dan zat ini menumpuk sedikit demi sedikit.", "adenosine_buildup", "Adenosin menumpuk"),
   B("Adenosin menempel pada reseptor di sel saraf, seperti kunci masuk ke lubangnya. Saat menempel, sel saraf melambat dan kita merasa mengantuk.", "receptor_lock", "Adenosin menempel di reseptor"),
   B("Nah, kafein bentuknya mirip adenosin. Ia menempati reseptor itu lebih dulu, tapi tidak membuat sel saraf melambat.", "caffeine_block", "Kafein menutup reseptor"),
   B("Jadi kopi tidak menambah energi. Ia hanya menahan sinyal kantuk, sementara adenosin tetap menumpuk di belakangnya.", "dam", "Kantuk hanya tertahan"),
   B("Efeknya biasanya mulai terasa sekitar setengah jam setelah diminum, dan bertahan beberapa jam di dalam tubuh.", "timeline", "Cara kerja waktu"),
   B("Setelah kafein habis, adenosin yang tertahan bisa terasa menyerang sekaligus, dan itu sebabnya kita kadang mengantuk berat.", "crash", "Efek kantuk datang sekaligus"),
  ],
  "solusi": [
   B("Lalu, bagaimana minum kopi dengan bijak? Hindari kopi sekitar enam jam sebelum waktu tidur.", "clock_moon", "Jangan terlalu malam"),
   B("Tidur yang cukup tetap cara terbaik untuk mengusir kantuk, karena saat tidur kadar adenosin di otak turun kembali.", "sleep", "Tidur yang cukup"),
   B("Batasi kopi harianmu, dan minum air putih yang cukup agar tubuh tetap nyaman.", "cups_limit", "Secukupnya saja"),
  ],
  "kesimpulan": "Jadi, kopi hanya menunda rasa kantuk, bukan menggantikan tidur. Minumlah dengan bijak.",
  "kesimpulan_vis": "cup_check",
  "title": "Kenapa kopi bikin melek?",
  "description": "Kopi tidak memberi energi, ia hanya menahan sinyal kantuk. Penjelasan ilmiah tentang kafein dan adenosin, plus cara minum kopi dengan bijak.",
  "tags": ["fakta unik", "sains", "kopi", "shorts", "edukasi", "animasi"],
 },
]
