"""Topik berilustrasi: perut keroncongan dan petrichor."""
B = lambda t, v, lab: {"t": t, "v": v, "lab": lab}

GR = [
 {
  "topic": "Kenapa perut keroncongan?",
  "hook": "Kenapa perutmu berbunyi di saat yang paling memalukan, misalnya saat rapat yang sunyi? Apakah itu pasti tanda lapar?",
  "hook_vis": "tummy_hook",
  "bahas": [
   B("Bunyi itu punya nama ilmiah, yaitu borborygmi. Dan ternyata ia terjadi sepanjang hari, bukan hanya saat lapar.", "tummy_wave", "Borborigmi"),
   B("Begini penjelasannya. Dinding usus punya otot yang terus berkontraksi untuk mendorong isi perut maju.", "gut_squeeze", "Otot usus mendorong isi"),
   B("Isi yang didorong itu bisa berupa makanan, cairan, dan gas. Saat gas dan cairan bergerak di ruang sempit, muncullah bunyi.", "gas_liquid", "Gas + cairan = bunyi"),
   B("Saat perut kosong, tidak ada makanan yang meredam bunyi, jadi gemuruhnya terdengar lebih keras.", "empty_vs_full", "Kosong lebih keras"),
   B("Ketika kosong, usus juga menyapu sisa makanan secara berkala, seperti petugas kebersihan yang berkeliling.", "sweeper", "Petugas kebersihan usus"),
   B("Rasa lapar sendiri dipicu hormon dan sinyal otak, jadi bunyi perut belum tentu berarti kamu lapar.", "hunger", "Hormon dan sinyal otak"),
   B("Karena itu, perut yang baru saja makan pun tetap bisa berbunyi.", "full_noisy", "Sudah makan, tetap bunyi"),
  ],
  "solusi": [
   B("Lalu, bagaimana mencegahnya? Makan secara teratur dan jangan menunda makan terlalu lama.", "meal_clock", "Makan teratur"),
   B("Makan dengan perlahan agar tidak banyak udara yang tertelan.", "slow_eat", "Makan pelan-pelan"),
   B("Kalau bunyi disertai nyeri hebat atau gangguan lain, periksakan ke dokter.", "doctor", "Disertai gejala? Periksa"),
  ],
  "kesimpulan": "Jadi, perut keroncongan umumnya normal dan bukan tanda penyakit.",
  "kesimpulan_vis": "gut_check",
  "title": "Kenapa perut keroncongan?",
  "description": "Kenapa perut berbunyi, dan apakah itu selalu tanda lapar? Penjelasan ilmiahnya tentang usus, gas, dan cara mencegahnya.",
  "tags": ["fakta unik", "sains", "tubuh", "shorts", "edukasi", "animasi"],
 },
 {
  "topic": "Kenapa tanah beraroma setelah hujan?",
  "hook": "Kenapa tanah beraroma khas setelah hujan turun? Dan apa nama aroma yang bikin kita betah menghirupnya itu?",
  "hook_vis": "rain_hook",
  "bahas": [
   B("Aroma itu punya nama, yaitu petrichor. Namanya berasal dari bahasa Yunani: petra yang berarti batu, dan ichor, cairan yang mengalir di nadi para dewa.", "word", "Petrichor"),
   B("Salah satu penyebab utamanya adalah senyawa bernama geosmin, yang dihasilkan bakteri tertentu di dalam tanah.", "soil_bact", "Bakteri tanah dan geosmin"),
   B("Saat tanah lama kering, senyawa itu menumpuk di dalam tanah, menunggu hujan datang.", "dry_soil", "Menumpuk saat kering"),
   B("Ketika tetes hujan jatuh di tanah berpori, ia memerangkap gelembung udara kecil di dalamnya.", "drop_bubble", "Tetes hujan menjebak udara"),
   B("Gelembung itu naik dan pecah, lalu melepaskan butiran aerosol mikroskopis berisi aroma ke udara.", "aerosol", "Gelembung pecah"),
   B("Angin kemudian membawa aroma itu sampai ke hidung kita.", "wind_nose", "Dibawa angin"),
   B("Manusia sangat peka terhadap geosmin, bahkan dalam kadar yang sangat kecil, jadi kita bisa menciumnya dari jauh.", "sensitivity", "Hidung sangat peka"),
  ],
  "solusi": [
   B("Lalu, bagaimana menikmatinya? Buka jendela atau keluar sebentar saat gerimis pertama turun.", "window", "Gerimis pertama"),
   B("Aroma ini paling kuat setelah hujan turun di tanah yang lama kering.", "first_rain", "Setelah kemarau"),
   B("Kalau kamu mudah bersin, pakai masker saat berada di dekat tanah berdebu.", "mask", "Mudah bersin? Pakai masker"),
  ],
  "kesimpulan": "Jadi, aroma hujan adalah kerja sama bakteri, tanah, dan tetes air yang bisa kamu nikmati gratis.",
  "kesimpulan_vis": "rain_check",
  "title": "Kenapa tanah beraroma setelah hujan?",
  "description": "Aroma tanah setelah hujan punya nama: petrichor. Penjelasan ilmiahnya tentang bakteri tanah, geosmin, dan gelembung udara.",
  "tags": ["fakta unik", "sains", "hujan", "shorts", "edukasi", "animasi"],
 },
]
