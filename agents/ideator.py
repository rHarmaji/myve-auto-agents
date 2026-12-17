"""Agent Ide: topik unik sehari-hari + hook. Fallback ke bank topik bila LLM gagal."""
import random
from . import llm

FALLBACK = [
 {"topic":"Kenapa jari keriput saat direndam?","hook":"Jarimu keriput bukan karena kena air!","facts":["Kerutan dikendalikan sistem saraf, bukan sekadar menyerap air.","Pembuluh darah di jari menyempit sehingga kulit menarik ke dalam.","Kerutan membuat genggaman lebih kuat di benda basah.","Jari yang saraf-nya rusak tidak akan keriput."]},
 {"topic":"Kenapa kita menguap menular?","hook":"Kamu pasti menguap setelah membaca ini.","facts":["Menguap menular pada manusia, simpanse, bahkan anjing.","Otak meniru gerakan orang lain tanpa kita sadari.","Anak di bawah 4 tahun biasanya belum ikut menguap.","Orang yang dekat secara emosional lebih mudah tertular."]},
 {"topic":"Kenapa bawang bikin menangis?","hook":"Bawang sebenarnya sedang menyerangmu!","facts":["Memotong bawang melepas gas pengiritasi mata.","Gas bereaksi dengan air mata jadi asam yang perih.","Bawang dingin melepas lebih sedikit gas.","Pisau tajam merusak lebih sedikit sel bawang."]},
 {"topic":"Kenapa bunyi sendok di gelas berubah?","hook":"Aduk teh panas, dengarkan nada anehnya.","facts":["Gelembung udara kecil mengubah kecepatan suara di cairan.","Saat gelembung hilang, nada makin tinggi.","Itu fenomena nyata yang diteliti fisikawan.","Coba lagi di kopi dan bandingkan."]},
 {"topic":"Kenapa tutup botol selalu putar kiri?","hook":"Ada alasan kenapa tutup botol dibuka ke kiri.","facts":["Mayoritas orang tangan kanan lebih kuat memutar ke arah luar.","Ulir standar dibuat searah jarum jam untuk mengencang.","Standar ini sudah dipakai sejak ratusan tahun lalu.","Hampir semua baut dan tutup mengikuti aturan yang sama."]},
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
        ctx["log"](f"ideator fallback ({e})")
        pool = [f for f in FALLBACK if f["topic"] not in hist] or FALLBACK
        idea = dict(random.choice(pool))
        idea["title"] = idea["topic"]
        idea["description"] = idea["hook"]
        idea["tags"] = ["fakta unik","sains","sehari-hari","shorts","edukasi","animasi"]
    idea["palette"] = random.choice(PALETTES)
    ctx["idea"] = idea
    return ctx
