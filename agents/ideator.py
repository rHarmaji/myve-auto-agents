"""Agent Ide: topik unik sehari-hari + hook. Tanpa GEMINI_API_KEY memakai bank topik bawaan."""
import random
from . import llm

T = lambda topic, hook, facts: {"topic": topic, "hook": hook, "facts": facts}
FALLBACK = [
 T("Kenapa jari keriput saat direndam?", "Jarimu keriput bukan karena kena air!",
  ["Kerutan dikendalikan sistem saraf, bukan sekadar menyerap air.", "Pembuluh darah di jari menyempit sehingga kulit tertarik ke dalam.", "Kerutan membantu genggaman lebih kuat pada benda basah.", "Jari dengan saraf rusak tidak akan keriput."]),
 T("Kenapa kita menguap menular?", "Kamu pasti menguap setelah menonton ini.",
  ["Menguap menular pada manusia, simpanse, bahkan anjing.", "Otak meniru gerakan orang lain tanpa kita sadari.", "Anak kecil biasanya belum ikut tertular menguap.", "Orang yang dekat secara emosional lebih mudah tertular."]),
 T("Kenapa bawang bikin menangis?", "Bawang sebenarnya sedang menyerangmu!",
  ["Memotong bawang melepas gas pengiritasi mata.", "Gas bereaksi dengan air mata dan terasa perih.", "Bawang yang dingin melepas lebih sedikit gas.", "Pisau tajam merusak lebih sedikit sel bawang."]),
 T("Kenapa nada sendok di gelas berubah?", "Aduk cokelat panas, dengarkan nadanya naik.",
  ["Gelembung udara kecil mengubah kecepatan suara di cairan.", "Saat gelembung hilang, nadanya makin tinggi.", "Fenomena ini disebut efek cokelat panas.", "Coba sendiri di cokelat atau kopi instan."]),
 T("Kenapa suaramu di rekaman terdengar aneh?", "Suara aslimu bukan yang kamu dengar sendiri.",
  ["Saat bicara, suaramu sampai ke telinga lewat udara dan tulang tengkorak.", "Getaran tulang menambah nada rendah yang kamu dengar.", "Rekaman hanya menangkap suara lewat udara.", "Jadi orang lain mendengar suaramu seperti rekaman itu."]),
 T("Kenapa bersin saat lihat matahari?", "Ada orang yang bersin kena sinar matahari!",
  ["Ini disebut refleks bersin akibat cahaya.", "Diperkirakan dialami sekitar satu dari empat orang.", "Cahaya terang memicu saraf yang berdekatan dengan saraf hidung.", "Sifat ini bisa diturunkan dalam keluarga."]),
 T("Kenapa perut keroncongan?", "Perut bunyi itu bukan hanya karena lapar.",
  ["Bunyi berasal dari gerakan otot usus yang mendorong gas dan cairan.", "Saat perut kosong, bunyinya lebih keras karena tidak ada makanan yang meredam.", "Usus menyapu sisa makanan secara berkala saat kosong.", "Perut kenyang pun tetap bisa berbunyi."]),
 T("Kenapa kita merinding?", "Merinding itu peninggalan nenek moyang kita.",
  ["Otot kecil di kulit menarik rambut berdiri.", "Pada hewan berbulu, ini membuat bulu mengembang agar hangat.", "Manusia merinding karena dingin atau emosi kuat.", "Bulu kita sedikit, jadi gunanya hampir hilang."]),
 T("Kenapa pusing saat berdiri mendadak?", "Berdiri cepat bisa bikin pandanganmu gelap.",
  ["Gravitasi menarik darah ke kaki saat kamu berdiri.", "Tekanan darah ke otak turun sesaat.", "Tubuh segera menyesuaikan dengan menyempitkan pembuluh darah.", "Berdiri perlahan membantu tubuh menyesuaikan diri."]),
 T("Kenapa mata berair saat menguap?", "Menguap bisa memeras air matamu.",
  ["Saat menguap, otot wajah menegang kuat.", "Tekanan itu menekan kantong air mata di sekitar mata.", "Air mata pun keluar sedikit.", "Mata terpejam saat menguap juga membantu."]),
 T("Kenapa jari bisa berbunyi krek?", "Bunyi krek jari itu bukan tulang bergesekan.",
  ["Bunyi muncul dari gelembung gas di cairan sendi.", "Gelembung terbentuk saat sendi ditarik dan tekanan turun.", "Sendi biasanya perlu waktu sebelum bisa berbunyi lagi.", "Penelitian belum menemukan kaitannya dengan radang sendi."]),
 T("Kenapa lupa tujuan setelah lewat pintu?", "Pindah ruangan bisa menghapus ingatanmu.",
  ["Fenomena ini disebut efek ambang pintu.", "Otak memandang pintu sebagai batas peristiwa baru.", "Informasi dari ruangan sebelumnya jadi lebih sulit diingat.", "Kembali ke ruangan lama sering memancing ingatan itu."]),
 T("Kenapa kopi bikin melek?", "Kopi tidak memberimu energi, ini rahasianya.",
  ["Kafein menghalangi reseptor adenosin di otak.", "Adenosin adalah zat yang membuat tubuh merasa ngantuk.", "Rasa kantuknya tidak hilang, hanya tertahan.", "Efek kafein bertahan beberapa jam di tubuh."]),
 T("Kenapa tanah beraroma setelah hujan?", "Aroma hujan itu punya nama khusus.",
  ["Aroma itu disebut petrichor.", "Salah satu penyebabnya senyawa geosmin dari bakteri tanah.", "Manusia sangat peka mencium geosmin.", "Tetes hujan melepas aroma itu ke udara."]),
 T("Kenapa kita berkedip?", "Kamu berkedip ribuan kali tiap hari.",
  ["Berkedip menyebarkan air mata agar mata tidak kering.", "Rata-rata orang berkedip belasan kali per menit.", "Saat menatap layar, frekuensi berkedip menurun.", "Mata kering dan lelah bisa jadi akibatnya."]),
]
PALETTES = [((255,94,98),(255,195,113),(35,21,87)),((0,201,255),(146,254,157),(10,25,60)),
            ((255,175,189),(255,195,160),(60,20,70)),((120,255,214),(168,255,120),(10,40,40)),
            ((255,226,89),(255,167,81),(60,20,20))]

def run(ctx: dict) -> dict:
    hist = ctx["history"]
    tmpl = ("Kamu kreator YouTube Shorts Indonesia. Beri SATU topik hal unik sehari-hari yang bikin orang "
            "bilang 'oh iya ya', faktual, BELUM ada di daftar ini: %s.\n"
            "Balas HANYA JSON: {\"topic\":str,\"hook\":str (maks 60 karakter, bikin penasaran),"
            "\"facts\":[4 kalimat fakta pendek maks 90 karakter],\"title\":str (maks 70 karakter),"
            "\"description\":str,\"tags\":[6 str]}. Bahasa Indonesia, tanpa emoji.") % hist[-40:]
    try:
        idea = llm.ask_json(tmpl)
        assert len(idea["facts"]) >= 3 and idea["hook"]
    except Exception as e:
        ctx["log"](f"ideator: pakai bank topik ({str(e)[:60]})")
        pool = [f for f in FALLBACK if f["topic"] not in hist]
        if not pool:                       # semua sudah dipakai -> ulang dari awal
            pool = FALLBACK
        idea = dict(random.choice(pool))
        idea["title"] = idea["topic"]
        idea["description"] = idea["hook"] + "\nFakta unik sehari-hari dalam hitungan detik."
        idea["tags"] = ["fakta unik","sains","sehari-hari","shorts","edukasi","animasi"]
    idea["palette"] = random.choice(PALETTES)
    ctx["idea"] = idea
    return ctx
