"""Agent Ide: struktur video = PERTANYAAN (hook) -> PEMBAHASAN -> SOLUSI -> KESIMPULAN.
Tanpa GEMINI_API_KEY memakai bank topik bawaan."""
import random
from . import llm

T = lambda topic, hook, bahas, solusi, kesimpulan: {"topic": topic, "hook": hook, "bahas": bahas, "solusi": solusi, "kesimpulan": kesimpulan}
FALLBACK = [
 T("Kenapa kita merinding?",
  "Pernahkah kamu merinding tanpa alasan jelas? Kenapa tubuhmu melakukan itu?",
  ["Begini penjelasannya. Merinding terjadi saat otot kecil di dasar rambut berkontraksi.",
   "Otot itu bernama arrector pili, dan ia menarik rambut hingga berdiri.",
   "Pada hewan berbulu, bulu yang berdiri menahan udara hangat di dekat kulit.",
   "Bulu yang mengembang juga membuat hewan tampak lebih besar saat terancam.",
   "Manusia hanya punya rambut halus, jadi fungsi penghangatnya hampir hilang.",
   "Merinding dikendalikan sistem saraf simpatis, dan bisa dipicu dingin, takut, atau musik yang menyentuh."],
  ["Lalu, apa yang bisa kamu lakukan? Kalau merinding karena dingin, pakai pakaian hangat.",
   "Kalau karena emosi, nikmati saja. Itu tanda tubuhmu merespons dengan normal.",
   "Merinding yang sering muncul disertai demam atau gejala lain sebaiknya diperiksakan ke dokter."],
  "Jadi, merinding adalah refleks warisan evolusi yang umumnya tidak berbahaya dan menandakan tubuhmu bekerja dengan baik."),
 T("Kenapa jari keriput saat direndam?",
  "Kenapa jarimu keriput setelah lama berendam? Ternyata bukan karena air!",
  ["Begini penjelasannya. Dulu orang mengira kulit mengembang karena menyerap air.",
   "Penelitian menunjukkan penyebab sebenarnya adalah sistem saraf.",
   "Saraf simpatis menyempitkan pembuluh darah di ujung jari.",
   "Penyempitan itu membuat jaringan di bawah kulit menyusut, lalu kulit tertarik membentuk lipatan.",
   "Jari dengan saraf yang rusak tidak mengalami keriput seperti ini.",
   "Sebuah penelitian menemukan keriput membantu memegang benda basah, meski sebagian peneliti masih memperdebatkannya."],
  ["Lalu, apakah perlu diatasi? Tidak, keriputnya hilang sendiri setelah kulit mengering.",
   "Keringkan tangan dengan handuk bersih setelah berendam.",
   "Kalau jarimu tidak pernah keriput, atau keriputnya tidak hilang, sebaiknya tanyakan ke dokter."],
  "Jadi, jari keriput adalah reaksi saraf yang tidak berbahaya dan mungkin membantu genggamanmu di tempat basah."),
 T("Kenapa suaramu di rekaman terdengar aneh?",
  "Kenapa suaramu terdengar aneh saat direkam? Apakah itu benar suaramu?",
  ["Begini penjelasannya. Saat bicara, suaramu sampai ke telinga lewat dua jalur.",
   "Jalur pertama lewat udara, seperti cara orang lain mendengarmu.",
   "Jalur kedua lewat getaran tulang tengkorak, yang menambah nada rendah.",
   "Karena itu suaramu terdengar lebih dalam di dalam kepalamu.",
   "Mikrofon hanya menangkap suara lewat udara, jadi rekaman terdengar lebih tipis dan tinggi.",
   "Orang lain mendengar suaramu mirip seperti rekaman itu."],
  ["Lalu, bagaimana supaya terbiasa? Dengarkan rekaman suaramu secara rutin.",
   "Latih intonasi dan kecepatan bicara sambil merekam dirimu sendiri.",
   "Gunakan mikrofon yang bagus agar hasil rekamannya lebih jernih."],
  "Jadi, suara di rekaman itulah yang didengar orang lain, dan kamu hanya perlu terbiasa."),
 T("Kenapa perut keroncongan?",
  "Kenapa perutmu berbunyi di saat yang paling memalukan? Apakah itu tanda lapar?",
  ["Begini penjelasannya. Keroncongan punya nama ilmiah, yaitu borborygmi.",
   "Bunyinya berasal dari gerakan otot dinding usus yang mendorong makanan, cairan, dan gas.",
   "Gas yang bergerak di ruang sempit menimbulkan bunyi.",
   "Saat perut kosong, tidak ada makanan yang meredam, jadi bunyinya terdengar lebih keras.",
   "Usus juga menyapu sisa makanan secara berkala ketika kosong.",
   "Perut yang baru makan pun tetap bisa berbunyi."],
  ["Lalu, bagaimana mencegahnya? Makan teratur dan jangan menunda makan terlalu lama.",
   "Makan dengan perlahan agar tidak banyak udara yang tertelan.",
   "Kalau bunyi disertai nyeri hebat atau gangguan lain, periksakan ke dokter."],
  "Jadi, perut keroncongan umumnya normal dan bukan tanda penyakit."),
 T("Kenapa kita berkedip?",
  "Tahukah kamu berapa kali kamu berkedip setiap hari? Kenapa mata harus berkedip?",
  ["Begini penjelasannya. Rata-rata orang berkedip belasan kali per menit, atau belasan ribu kali sehari.",
   "Kedipan menyebarkan air mata ke seluruh permukaan mata.",
   "Lapisan air mata menjaga mata tetap lembap dan jernih.",
   "Kedipan juga membantu membersihkan debu kecil dari mata.",
   "Saat menatap layar, frekuensi berkedip bisa turun jauh.",
   "Itulah sebabnya mata terasa kering dan lelah setelah lama menatap layar."],
  ["Lalu, apa solusinya? Terapkan aturan dua puluh. Setiap dua puluh menit, lihat benda sejauh enam meter selama dua puluh detik.",
   "Sengaja berkedip lebih sering saat bekerja di depan layar.",
   "Atur jarak dan kecerahan layar agar mata tidak terlalu tegang."],
  "Jadi, berkedip menjaga matamu tetap sehat, dan kamu bisa membantunya dengan istirahat dari layar."),
 T("Kenapa kopi bikin melek?",
  "Kenapa kopi bikin kita melek? Apakah kopi benar-benar memberi energi?",
  ["Begini penjelasannya. Kafein bekerja dengan menghalangi reseptor adenosin di otak.",
   "Adenosin menumpuk selama kita terjaga dan membuat tubuh merasa mengantuk.",
   "Kafein menempati reseptor itu sehingga sinyal kantuk tidak sampai.",
   "Jadi kopi tidak memberi energi baru, hanya menahan rasa kantuk sementara.",
   "Efeknya biasanya mulai terasa sekitar setengah jam setelah diminum.",
   "Kafein bertahan di tubuh selama beberapa jam."],
  ["Lalu, bagaimana minum kopi dengan bijak? Hindari kopi sekitar enam jam sebelum waktu tidur.",
   "Tidur yang cukup tetap cara terbaik mengusir kantuk.",
   "Batasi asupan kafein harian, dan minum air putih yang cukup."],
  "Jadi, kopi hanya menunda kantuk, bukan menggantikan tidur."),
 T("Kenapa tanah beraroma setelah hujan?",
  "Kenapa tanah beraroma khas setelah hujan? Dan apa nama aroma itu?",
  ["Begini penjelasannya. Aroma itu bernama petrichor, istilah dari dua peneliti Australia pada tahun 1964.",
   "Salah satu penyebabnya adalah senyawa geosmin, yang dihasilkan bakteri tertentu di dalam tanah.",
   "Saat tanah kering, senyawa itu menumpuk di dalamnya.",
   "Tetes hujan membentuk gelembung udara kecil di tanah.",
   "Gelembung itu pecah dan melepaskan butiran aerosol berisi aroma.",
   "Manusia sangat peka mencium geosmin, bahkan dalam kadar yang sangat kecil."],
  ["Lalu, bagaimana menikmatinya? Buka jendela atau keluar sebentar saat gerimis pertama turun.",
   "Aroma ini paling kuat setelah hujan turun di tanah yang lama kering.",
   "Kalau kamu mudah bersin, pakai masker saat berada di dekat tanah berdebu."],
  "Jadi, aroma hujan adalah kerja sama bakteri, tanah, dan tetes air yang bisa kamu nikmati gratis."),
 T("Kenapa menguap menular?",
  "Kenapa kamu ikut menguap saat melihat orang lain menguap? Kenapa itu menular?",
  ["Begini penjelasannya. Menguap menular tidak hanya terjadi pada manusia, simpanse dan anjing juga bisa.",
   "Cukup melihat, mendengar, atau bahkan membaca tentang menguap untuk memicunya.",
   "Peneliti menduga otak meniru gerakan orang lain secara otomatis.",
   "Anak kecil biasanya belum ikut tertular menguap.",
   "Orang yang dekat secara emosional cenderung lebih mudah tertular.",
   "Penyebab menguap sendiri belum sepenuhnya dipahami."],
  ["Lalu, bagaimana kalau ingin menahannya? Tarik napas dalam lewat hidung.",
   "Alihkan perhatian, misalnya dengan minum air atau bergerak sebentar.",
   "Kalau terlalu sering menguap, mungkin kamu kurang tidur, jadi istirahatlah lebih cukup."],
  "Jadi, menguap menular adalah tanda otakmu peka terhadap orang di sekitarmu."),
]
# Tambahan isi agar durasi 1-2 menit (2 poin pembahasan + 1 solusi per topik)
EXTRA = {
 "Kenapa kita merinding?": {"bahas": ["Sebagian orang merinding saat mendengar bagian lagu yang tak terduga atau sangat indah.",
   "Merinding terjadi di hampir seluruh kulit yang berambut, seperti lengan dan tengkuk."],
   "solusi": ["Kalau merinding membuatmu cemas, tarik napas dalam dan tenangkan dirimu."]},
 "Kenapa jari keriput saat direndam?": {"bahas": ["Pada air hangat, keriput biasanya muncul lebih cepat daripada di air dingin.",
   "Proses ini terjadi otomatis, tanpa bisa kita kendalikan."],
   "solusi": ["Oleskan pelembap setelah berendam agar kulitmu tidak kering."]},
 "Kenapa suaramu di rekaman terdengar aneh?": {"bahas": ["Fenomena ini sangat umum dan dialami hampir semua orang saat pertama kali mendengar rekamannya.",
   "Getaran lewat tulang itu dalam istilah ilmiah disebut konduksi tulang."],
   "solusi": ["Rekam di ruangan yang tenang supaya suaramu terdengar lebih bersih."]},
 "Kenapa perut keroncongan?": {"bahas": ["Hormon rasa lapar ikut memicu usus untuk bergerak lebih aktif.",
   "Gerakan usus ini terjadi sepanjang hari, bahkan saat kamu tidur."],
   "solusi": ["Kalau ingin meredam bunyinya saat rapat, minum seteguk air putih atau makan camilan ringan."]},
 "Kenapa kita berkedip?": {"bahas": ["Saat membaca atau sangat fokus, kita berkedip jauh lebih jarang.",
   "Bayi baru lahir berkedip jauh lebih jarang daripada orang dewasa."],
   "solusi": ["Kalau matamu sangat kering, tanyakan ke dokter soal tetes air mata buatan."]},
 "Kenapa kopi bikin melek?": {"bahas": ["Sebagian orang lebih peka terhadap kafein, sehingga jantungnya bisa berdebar setelah minum kopi.",
   "Selain kopi, teh, cokelat, dan minuman bersoda juga mengandung kafein."],
   "solusi": ["Kalau jantungmu berdebar setelah minum kopi, kurangi takarannya."]},
 "Kenapa tanah beraroma setelah hujan?": {"bahas": ["Aroma ini paling terasa saat hujan pertama turun setelah musim kemarau yang panjang.",
   "Tumbuhan ikut berperan, karena minyak yang mereka keluarkan terserap tanah saat kering."],
   "solusi": ["Kalau kamu tinggal di kota, aroma ini paling mudah tercium di taman atau tanah terbuka."]},
 "Kenapa menguap menular?": {"bahas": ["Satu kali menguap biasanya berlangsung sekitar enam detik.",
   "Kita juga lebih sering menguap saat mengantuk atau bosan."],
   "solusi": ["Kalau menguap di tengah rapat, tutup mulutmu dengan tangan agar tetap sopan."]},
}

PALETTES = [((255,94,98),(255,195,113),(35,21,87)),((0,201,255),(146,254,157),(10,25,60)),
            ((255,175,189),(255,195,160),(60,20,70)),((120,255,214),(168,255,120),(10,40,40)),
            ((255,226,89),(255,167,81),(60,20,20))]

def run(ctx: dict) -> dict:
    hist = ctx["history"]
    try:                                      # topik berilustrasi kaya diprioritaskan
        from .rich_topics import RICH
        pool_r = [r for r in RICH if r["topic"] not in hist]
        if pool_r:
            idea = dict(random.choice(pool_r)); idea["palette"] = random.choice(PALETTES); ctx["idea"] = idea
            ctx["log"]("ideator: topik berilustrasi kaya"); return ctx
    except ImportError:
        pass
    tmpl = ("Kamu kreator YouTube Shorts edukasi Indonesia. Beri SATU topik hal unik sehari-hari yang faktual, "
            "BELUM ada di daftar ini: %s.\n"
            "Balas HANYA JSON dengan kunci: topic, hook (PERTANYAAN pembuka yang menarik, maks 90 karakter), "
            "bahas (6 kalimat penjelasan berurutan; kalimat pertama diawali 'Begini penjelasannya.'), "
            "solusi (3 kalimat saran praktis; kalimat pertama diawali 'Lalu, ...?' sebagai transisi), "
            "kesimpulan (1 kalimat diawali 'Jadi,'), title (maks 70 karakter), description, tags (6 string). "
            "Setiap kalimat maks 110 karakter, bahasa lisan jelas, tanpa emoji, tanpa klaim medis berlebihan.") % hist[-40:]
    try:
        idea = llm.ask_json(tmpl)
        assert len(idea["bahas"]) >= 4 and len(idea["solusi"]) >= 2 and idea["hook"] and idea["kesimpulan"]
    except Exception as e:
        ctx["log"](f"ideator: pakai bank topik ({str(e)[:60]})")
        pool = [f for f in FALLBACK if f["topic"] not in hist] or FALLBACK
        idea = dict(random.choice(pool))
        ex = EXTRA.get(idea["topic"])
        if ex:
            idea["bahas"] = idea["bahas"] + ex["bahas"]
            idea["solusi"] = idea["solusi"] + ex["solusi"]
        idea["title"] = idea["topic"]
        idea["description"] = idea["hook"] + "\nPertanyaan, pembahasan, solusi, dan kesimpulan dalam satu video singkat."
        idea["tags"] = ["fakta unik","sains","sehari-hari","shorts","edukasi","animasi"]
    idea["palette"] = random.choice(PALETTES)
    ctx["idea"] = idea
    return ctx
