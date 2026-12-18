"""Agent Ide: topik unik sehari-hari + hook, 10 fakta per video (target 1-2 menit).
Tanpa GEMINI_API_KEY memakai bank topik bawaan."""
import random
from . import llm

T = lambda topic, hook, facts: {"topic": topic, "hook": hook, "facts": facts}
FALLBACK = [
 T("Kenapa kita merinding?", "Merinding itu peninggalan nenek moyang kita.", [
  "Merinding terjadi saat otot kecil di dasar rambut berkontraksi.",
  "Otot itu bernama arrector pili, dan ia menarik rambut berdiri.",
  "Pada hewan berbulu, bulu yang berdiri menahan lapisan udara yang menghangatkan.",
  "Bulu yang mengembang juga membuat hewan tampak lebih besar saat terancam.",
  "Manusia punya rambut halus, jadi fungsi penghangatnya hampir hilang.",
  "Merinding dikendalikan sistem saraf simpatis, yang bekerja tanpa kita sadari.",
  "Selain dingin, emosi kuat seperti takut atau terharu bisa memicunya.",
  "Musik yang menyentuh perasaan juga bisa membuat sebagian orang merinding.",
  "Dalam bahasa Inggris, kondisi ini disebut goosebumps, artinya kulit angsa.",
  "Jadi merinding adalah sisa warisan evolusi yang masih kita bawa sampai sekarang."]),
 T("Kenapa jari keriput saat direndam?", "Jarimu keriput bukan karena kena air!", [
  "Di air hangat, jari bisa keriput dalam hitungan menit.",
  "Dulu orang mengira kulit mengembang karena menyerap air.",
  "Penelitian menunjukkan penyebab sebenarnya adalah sistem saraf.",
  "Saraf simpatis menyempitkan pembuluh darah di ujung jari.",
  "Penyempitan itu membuat jaringan di bawah kulit menyusut.",
  "Kulit pun tertarik ke dalam dan membentuk lipatan.",
  "Jari dengan saraf yang rusak tidak mengalami keriput seperti ini.",
  "Pola keriputnya mirip alur cabang sungai yang mengalirkan air.",
  "Sebuah penelitian menemukan jari keriput membantu memegang benda basah.",
  "Sebagian peneliti masih memperdebatkan manfaat genggaman itu."]),
 T("Kenapa suaramu di rekaman terdengar aneh?", "Suara aslimu bukan yang kamu dengar sendiri.", [
  "Saat bicara, suaramu sampai ke telinga lewat dua jalur.",
  "Jalur pertama lewat udara, seperti cara orang lain mendengarmu.",
  "Jalur kedua lewat getaran tulang tengkorak.",
  "Getaran tulang menambah nada rendah pada suaramu.",
  "Karena itu suaramu terdengar lebih dalam di dalam kepalamu.",
  "Mikrofon hanya menangkap suara yang lewat udara.",
  "Hasil rekaman terdengar lebih tipis dan lebih tinggi.",
  "Orang lain mendengar suaramu mirip seperti rekaman itu.",
  "Banyak orang merasa tidak nyaman mendengar rekaman suaranya sendiri.",
  "Itu karena otakmu terbiasa dengan versi suara yang berbeda."]),
 T("Kenapa perut keroncongan?", "Perut bunyi itu bukan hanya karena lapar.", [
  "Keroncongan punya nama ilmiah, yaitu borborygmi.",
  "Bunyinya berasal dari gerakan otot di dinding usus.",
  "Gerakan itu mendorong makanan, cairan, dan gas.",
  "Gas yang bergerak di ruang sempit menimbulkan bunyi.",
  "Saat perut kosong, tidak ada makanan yang meredam bunyi itu.",
  "Karena itu bunyinya terdengar lebih keras ketika kamu lapar.",
  "Usus menyapu sisa makanan secara berkala saat kosong.",
  "Gerakan penyapu ini diatur oleh sistem saraf di dinding usus.",
  "Perut yang baru makan pun tetap bisa berbunyi.",
  "Bunyi ini umumnya normal dan bukan tanda penyakit."]),
 T("Kenapa kita berkedip?", "Kamu berkedip belasan ribu kali sehari.", [
  "Rata-rata orang berkedip belasan kali dalam satu menit.",
  "Satu kali kedipan berlangsung sekitar sepersepuluh detik.",
  "Dalam sehari, jumlahnya bisa mencapai belasan ribu kedipan.",
  "Kedipan menyebarkan air mata ke seluruh permukaan mata.",
  "Lapisan air mata menjaga mata tetap lembap dan jernih.",
  "Kedipan juga membantu membersihkan debu kecil dari mata.",
  "Saat menatap layar, frekuensi berkedip bisa turun jauh.",
  "Itulah sebabnya mata terasa kering dan lelah setelah lama menatap layar.",
  "Sebagian besar kedipan terjadi otomatis tanpa kita sadari.",
  "Meski begitu, kamu tetap bisa berkedip dengan sengaja kapan saja."]),
 T("Kenapa kopi bikin melek?", "Kopi tidak memberimu energi, ini rahasianya.", [
  "Kafein bekerja dengan menghalangi reseptor adenosin di otak.",
  "Adenosin menumpuk selama kita terjaga.",
  "Penumpukan itu membuat tubuh merasa mengantuk.",
  "Kafein menempati reseptor itu sehingga sinyal kantuk tidak sampai.",
  "Jadi kopi tidak memberi energi baru sama sekali.",
  "Ia hanya menahan sinyal kantuk untuk sementara.",
  "Setelah kafein hilang, kantuk yang tertahan bisa terasa menyerang.",
  "Efeknya biasanya mulai terasa sekitar setengah jam setelah diminum.",
  "Kafein bertahan di tubuh selama beberapa jam.",
  "Karena itu kopi di sore hari bisa mengganggu tidur malam."]),
 T("Kenapa tanah beraroma setelah hujan?", "Aroma hujan itu punya nama khusus.", [
  "Aroma tanah setelah hujan punya nama, yaitu petrichor.",
  "Nama itu diciptakan dua peneliti Australia pada tahun 1964.",
  "Salah satu penyebabnya adalah senyawa bernama geosmin.",
  "Geosmin dihasilkan oleh bakteri tertentu di dalam tanah.",
  "Saat tanah kering, senyawa itu menumpuk di dalamnya.",
  "Tetes hujan membentuk gelembung udara kecil di permukaan tanah.",
  "Gelembung itu pecah dan melepaskan butiran aerosol berisi aroma.",
  "Angin membawa aroma itu sampai ke hidung kita.",
  "Manusia sangat peka mencium geosmin, bahkan dalam kadar yang sangat kecil.",
  "Karena itu aroma hujan terasa begitu khas."]),
 T("Kenapa menguap menular?", "Kamu pasti menguap setelah menonton ini.", [
  "Menguap menular tidak hanya terjadi pada manusia.",
  "Simpanse dan anjing juga bisa tertular menguap.",
  "Cukup melihat atau mendengar orang menguap untuk memicunya.",
  "Bahkan membaca atau memikirkan menguap bisa memancingnya.",
  "Peneliti menduga otak meniru gerakan orang lain secara otomatis.",
  "Anak kecil biasanya belum ikut tertular menguap.",
  "Orang yang dekat secara emosional cenderung lebih mudah tertular.",
  "Penularan itu sering terjadi hanya dalam hitungan detik.",
  "Penyebab menguap sendiri belum sepenuhnya dipahami.",
  "Salah satu dugaan mengaitkannya dengan pengaturan suhu otak."]),
]
PALETTES = [((255,94,98),(255,195,113),(35,21,87)),((0,201,255),(146,254,157),(10,25,60)),
            ((255,175,189),(255,195,160),(60,20,70)),((120,255,214),(168,255,120),(10,40,40)),
            ((255,226,89),(255,167,81),(60,20,20))]

def run(ctx: dict) -> dict:
    hist = ctx["history"]
    tmpl = ("Kamu kreator YouTube Shorts Indonesia. Beri SATU topik hal unik sehari-hari yang bikin orang "
            "bilang 'oh iya ya', faktual, BELUM ada di daftar ini: %s.\n"
            "Balas HANYA JSON: {\"topic\":str,\"hook\":str (maks 60 karakter, bikin penasaran),"
            "\"facts\":[10 kalimat fakta berurutan, maks 100 karakter, bahasa lisan jelas],\"title\":str (maks 70 karakter),"
            "\"description\":str,\"tags\":[6 str]}. Bahasa Indonesia, tanpa emoji.") % hist[-40:]
    try:
        idea = llm.ask_json(tmpl)
        assert len(idea["facts"]) >= 8 and idea["hook"]
    except Exception as e:
        ctx["log"](f"ideator: pakai bank topik ({str(e)[:60]})")
        pool = [f for f in FALLBACK if f["topic"] not in hist] or FALLBACK
        idea = dict(random.choice(pool))
        idea["title"] = idea["topic"]
        idea["description"] = idea["hook"] + "\nFakta unik sehari-hari yang jarang disadari."
        idea["tags"] = ["fakta unik","sains","sehari-hari","shorts","edukasi","animasi"]
    idea["palette"] = random.choice(PALETTES)
    ctx["idea"] = idea
    return ctx
