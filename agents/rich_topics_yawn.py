"""Topik berilustrasi: menguap menular."""
B = lambda t, v, lab: {"t": t, "v": v, "lab": lab}

YAWN = [
 {
  "topic": "Kenapa menguap menular?",
  "hook": "Kenapa kamu ikut menguap saat melihat orang lain menguap? Bahkan sekarang, apakah kamu mulai ingin menguap?",
  "hook_vis": "yawn_hook",
  "bahas": [
   B("Tenang, ini normal. Menguap yang menular terjadi pada manusia, dan juga pada simpanse dan anjing.", "species", "Tidak hanya manusia"),
   B("Begini penjelasannya. Cukup melihat, mendengar, atau bahkan membaca tentang menguap untuk memicunya.", "yw_triggers", "Lihat, dengar, baca"),
   B("Peneliti menduga otak meniru gerakan orang lain secara otomatis, tanpa kita sadari.", "mirror", "Otak meniru otomatis"),
   B("Anak kecil biasanya belum ikut tertular menguap, karena kemampuan ini berkembang seiring bertambahnya usia.", "kid_adult", "Anak kecil belum ikut"),
   B("Orang yang dekat secara emosional cenderung lebih mudah tertular, mungkin karena kita lebih peka terhadap mereka.", "close", "Lebih mudah dari orang dekat"),
   B("Penyebab menguap itu sendiri sebenarnya belum sepenuhnya dipahami.", "qbrain", "Masih jadi misteri"),
   B("Salah satu dugaan mengaitkannya dengan pengaturan suhu otak, tetapi ini masih diteliti.", "brain_temp", "Dugaan: pendingin otak"),
  ],
  "solusi": [
   B("Lalu, bagaimana kalau ingin menahannya? Tarik napas dalam lewat hidung.", "breath", "Napas lewat hidung"),
   B("Alihkan perhatian, misalnya dengan minum air atau bergerak sebentar.", "water", "Alihkan perhatian"),
   B("Kalau kamu terlalu sering menguap, mungkin kamu kurang tidur, jadi istirahatlah lebih cukup.", "moon", "Cukup istirahat"),
  ],
  "kesimpulan": "Jadi, menguap menular adalah tanda otakmu peka terhadap orang di sekitarmu.",
  "kesimpulan_vis": "yawn_check",
  "title": "Kenapa menguap menular?",
  "description": "Kenapa kita ikut menguap saat melihat orang lain menguap? Penjelasan ilmiahnya, siapa yang lebih mudah tertular, dan cara menahannya.",
  "tags": ["fakta unik", "sains", "tubuh", "shorts", "edukasi", "animasi"],
 },
]
