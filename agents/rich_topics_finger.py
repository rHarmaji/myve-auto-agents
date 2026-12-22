"""Topik berilustrasi: jari keriput."""
B = lambda t, v, lab: {"t": t, "v": v, "lab": lab}

FINGER = [
 {
  "topic": "Kenapa jari keriput saat direndam?",
  "hook": "Pernahkah kamu berendam lama, lalu jari tangan dan kakimu jadi keriput? Apakah itu karena kulitmu kembung kena air?",
  "hook_vis": "finger_hook",
  "bahas": [
   B("Banyak orang mengira jari keriput karena kulit menyerap air lalu mengembang. Penjelasan itu dipercaya selama puluhan tahun.", "swell_myth", "Anggapan lama"),
   B("Begini penjelasannya. Ternyata keriput itu dikendalikan oleh sistem saraf, bukan sekadar kulit yang kembung.", "nerve_brain", "Diatur sistem saraf"),
   B("Saat jari terendam, saraf simpatis menyempitkan pembuluh darah kecil di ujung jari.", "vessel_squeeze", "Pembuluh darah menyempit"),
   B("Jaringan di bawah kulit pun menyusut sedikit, dan kulit yang menempel di atasnya tertarik ke dalam, lalu membentuk lipatan.", "skin_fold", "Kulit tertarik, berlipat"),
   B("Buktinya, jari dengan saraf yang rusak tidak mengalami keriput seperti ini.", "nerve_cut", "Saraf rusak: tidak keriput"),
   B("Pola keriputnya pun unik, mirip alur cabang sungai yang mengalirkan air.", "river", "Mirip alur sungai"),
   B("Sebuah penelitian menemukan keriput membantu kita memegang benda basah, seperti ban bertapak yang membuang air. Tetapi sebagian peneliti masih memperdebatkannya.", "grip", "Seperti ban bertapak"),
  ],
  "solusi": [
   B("Lalu, apakah perlu dikhawatirkan? Tidak, keriput ini normal dan akan hilang sendiri setelah kulit mengering.", "calm", "Normal dan sementara"),
   B("Keringkan tangan dengan handuk bersih setelah berendam, dan beri pelembap kalau kulit terasa kering.", "towel", "Keringkan dan lembapkan"),
   B("Kalau jarimu keriput terlalu mudah, tidak kunjung hilang, atau malah tidak pernah keriput, sebaiknya tanyakan ke dokter.", "doctor", "Ada yang janggal? Periksa"),
  ],
  "kesimpulan": "Jadi, jari keriput bukan karena kulit kembung, melainkan reaksi sistem saraf yang tidak berbahaya.",
  "kesimpulan_vis": "hand_check",
  "title": "Kenapa jari keriput saat direndam?",
  "description": "Jari keriput saat berendam ternyata bukan karena kulit kembung. Ini penjelasan ilmiahnya: saraf, pembuluh darah, dan lipatan kulit.",
  "tags": ["fakta unik", "sains", "tubuh", "shorts", "edukasi", "animasi"],
 },
]
