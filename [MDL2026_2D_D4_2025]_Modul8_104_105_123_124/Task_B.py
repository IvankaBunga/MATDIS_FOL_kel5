# Task Kelompok B: KB Kucing Terjebak di Plafon (fact = Subjek-Predikat-Objek)
# Membangun KB dengan pyswip (assertz), lalu menguji inferensi di 3 parallel world.
from pyswip import Prolog

prolog = Prolog()

# --- FACTS ---
facts = [
    # 1. JENIS ENTITAS (dalam semesta = peliharaan, luar semesta = non-peliharaan)
    "adalah(kucing_1, kucing_non_peliharaan)",
    "adalah(kucing_2, kucing_peliharaan)",
    # 2. LETAK, BAGIAN BANGUNAN, KEPADATAN
    "terletak_di(rumah_a, kompleks_asdi_karya)",
    "terletak_di(rumah_b, kompleks_asdi_karya)",
    "terletak_di(rumah_c, kompleks_asdi_karya)",
    "berkepadatan(kompleks_asdi_karya, tinggi)",
    "berdekatan_dengan(rumah_a, rumah_b)",
    "berdekatan_dengan(rumah_b, rumah_c)",
    "bagian_dari(plafon_a, rumah_a)",
    "bagian_dari(atap_a, rumah_a)",
    "bagian_dari(lisplang_a, rumah_a)",
    "bagian_dari(ventilasi_a, rumah_a)",
    # 3. SIFAT DAN HUBUNGAN STRUKTUR
    "bersifat(plafon_a, sempit)",
    "bersifat(plafon_a, tertutup)",
    "bersifat(plafon_a, tinggi)",
    "bersifat(plafon_a, tersembunyi)",
    "memiliki(atap_a, celah_terbuka)",
    "memiliki(lisplang_a, celah_terbuka)",
    "memiliki(ventilasi_a, celah_terbuka)",
    "terhubung_dengan(plafon_a, atap_a)",
    "terhubung_dengan(plafon_a, lisplang_a)",
    "terhubung_dengan(plafon_a, ventilasi_a)",
    "terhubung_dengan(atap_a, area_luar)",
    "terhubung_dengan(lisplang_a, area_luar)",
    "terhubung_dengan(ventilasi_a, area_luar)",
    # 4. PENGHUNI
    "menghuni(penghuni_a, rumah_a)",
    "menghuni(penghuni_b, rumah_b)",
    "dipelihara_oleh(kucing_2, penghuni_b)",
    "tidak_menyadari(penghuni_a, risiko_hewan_masuk_plafon)",
    "tidak_memeriksa(penghuni_a, plafon_a)",
    # 5. KUCING
    "berkeliaran_di(kucing_1, kompleks_asdi_karya)",
    "berkeliaran_di(kucing_2, kompleks_asdi_karya)",
    "dibiarkan(kucing_2, berkeliaran_bebas)",
    "tertarik_pada(kucing_1, tinggi)",
    "tertarik_pada(kucing_1, tersembunyi)",
    "tertarik_pada(kucing_2, tinggi)",
    "tertarik_pada(kucing_2, tersembunyi)",
    "berada_di(kucing_1, plafon_a)",
    "tidak_dapat_menemukan(kucing_1, jalan_keluar)",
    # 6. KEJADIAN DI BERITA (alur graf N1-N10, N17-N25)
    "mendengar(penghuni_a, suara_aneh)",
    "meminta_bantuan(penghuni_a, damkar_banjar)",
    "menerima_laporan_dari(damkar_banjar, penghuni_a)",
    "tiba_di(damkar_banjar, rumah_a)",
    "menemukan(damkar_banjar, kucing_1)",
    "memastikan(damkar_banjar, lokasi_aman)",
    # 7. FAKTA SKENARIO (dynamic) - isi berikut = World 1 (berita); World 2 dan 3 mengganti dua predikat ini
    "berkondisi(kucing_1, tidak_bernyawa)",
    "berstatus(akses_utama, tersedia)",
    "berstatus(akses_alternatif, tersedia)",
]
for f in facts:
    prolog.assertz(f)

# --- RULES ---
rules = [
    # Rule 1 (relasi simetris): berdekatan tidak bergantung arah.
    "berdekatan(X, Y) :- berdekatan_dengan(X, Y)",
    "berdekatan(X, Y) :- berdekatan_dengan(Y, X)",
    # Rule 2: kucing berkeliaran = peliharaan yang dibiarkan bebas, ATAU non-peliharaan.
    "kucing_berkeliaran(K, Area) :- adalah(K, kucing_peliharaan), dibiarkan(K, berkeliaran_bebas), berkeliaran_di(K, Area)",
    "kucing_berkeliaran(K, Area) :- adalah(K, kucing_non_peliharaan), berkeliaran_di(K, Area)",
    # Rule 3: rumah rawan jika di area padat dan punya rumah berdekatan (hewan dapat berpindah antarrumah).
    "rumah_rawan(Rm) :- terletak_di(Rm, Area), berkepadatan(Area, tinggi), berdekatan(Rm, _)",
    # Rule 4: ada jalur masuk jika komponen terhubung ke plafon, bercelah, dan terhubung ke area luar.
    "jalur_masuk(Pl, Komp) :- terhubung_dengan(Pl, Komp), memiliki(Komp, celah_terbuka), terhubung_dengan(Komp, area_luar)",
    # Rule 5: kucing tertarik pada tempat jika sifat tempat sama dengan yang disukai kucing.
    "tertarik_ke(K, Pl) :- tertarik_pada(K, Sifat), bersifat(Pl, Sifat)",
    # Rule 6: 'sempit dan tertutup sehingga tanpa jalur keluar mudah' (kata 'sehingga' = rule, bukan fact).
    "tanpa_jalur_keluar_mudah(Pl) :- bersifat(Pl, sempit), bersifat(Pl, tertutup)",
    # RANTAI INFERENSI 3 LANGKAH (Rule 7 -> Rule 8 -> Rule 9)  |  Rule 7 (Premis 1): kucing yang berkeliaran, di rumah rawan, ada jalur masuk, dan tertarik -> dapat masuk plafon.
    "dapat_masuk(K, Pl) :- kucing_berkeliaran(K, Area), terletak_di(Rm, Area), rumah_rawan(Rm), bagian_dari(Pl, Rm), jalur_masuk(Pl, _), tertarik_ke(K, Pl)",
    # Rule 8 (Premis 2): dapat masuk, sedang berada di dalam, tanpa jalur keluar mudah, tidak menemukan jalan keluar -> terjebak.
    "terjebak(K, Pl) :- dapat_masuk(K, Pl), berada_di(K, Pl), tanpa_jalur_keluar_mudah(Pl), tidak_dapat_menemukan(K, jalan_keluar)",
    # Rule 9 (Premis 3): terjebak, penghuni tidak menyadari risiko dan tidak memeriksa plafon -> terlambat disadari.
    "terlambat_disadari(K, Pl) :- terjebak(K, Pl), bagian_dari(Pl, Rm), menghuni(Ph, Rm), tidak_menyadari(Ph, risiko_hewan_masuk_plafon), tidak_memeriksa(Ph, Pl)",
    # ALUR PENANGANAN (graf N1-N25)  |  Rule 10: laporan ditindaklanjuti (N1 -> N10).
    "laporan_ditindaklanjuti(D, Ph) :- mendengar(Ph, suara_aneh), meminta_bantuan(Ph, D), menerima_laporan_dari(D, Ph), tiba_di(D, Rm), menghuni(Ph, Rm)",
    # Rule 11 (titik keputusan N14/N15): akses utama dipakai bila tersedia; jika tidak, akses alternatif.
    "akses_dipakai(akses_utama) :- berstatus(akses_utama, tersedia)",
    "akses_dipakai(akses_alternatif) :- berstatus(akses_utama, tidak_tersedia), berstatus(akses_alternatif, tersedia)",
    # Rule 12 (titik keputusan N18): penanganan bergantung pada kondisi kucing.
    "penanganan(K, evakuasi_bangkai) :- menemukan(_, K), berkondisi(K, tidak_bernyawa)",
    "penanganan(K, evakuasi_hidup) :- menemukan(_, K), berkondisi(K, hidup)",
    "penanganan(K, pemeriksaan_dokter_hewan) :- menemukan(_, K), berkondisi(K, hidup)",
    # Rule 13 (N25): kasus selesai jika laporan ditindaklanjuti, kucing ditemukan dan ditangani, lokasi dipastikan aman.
    "kasus_selesai(Rm) :- laporan_ditindaklanjuti(D, Ph), menghuni(Ph, Rm), menemukan(D, K), penanganan(K, _), memastikan(D, lokasi_aman)",
]
for r in rules:
    prolog.assertz(r)

# --- PARALLEL WORLD (graf: 3 jalur pada graf yang sama) ---
worlds = {
    "World 1 (Real World, berita)": [("berkondisi", "kucing_1", "tidak_bernyawa"), ("berstatus", "akses_utama", "tersedia")],
    "World 2 (Early Rescue)":       [("berkondisi", "kucing_1", "hidup"),          ("berstatus", "akses_utama", "tersedia")],
    "World 3 (Alternative Access)": [("berkondisi", "kucing_1", "hidup"),          ("berstatus", "akses_utama", "tidak_tersedia")],
}

def set_world(fakta):
    prolog.retractall("berkondisi(kucing_1, _)")
    prolog.retractall("berstatus(akses_utama, _)")
    for p, s, o in fakta:
        prolog.assertz(f"{p}({s}, {o})")

def hasil(q, var=None):
    r = list(prolog.query(q))
    if var is None:
        return bool(r)
    out = []
    for d in r:
        if d[var] not in out:
            out.append(d[var])
    return out

# --- INFERENSI (sama di semua world, kecuali yang bergantung skenario) ---
for nama, fakta in worlds.items():
    set_world(fakta)
    print("=" * 60); print(nama); print("=" * 60)
    print("Inf 1 jalur_masuk(plafon_a, K)          :", hasil("jalur_masuk(plafon_a, K)", "K"))
    print("Inf 2 dapat_masuk(K, plafon_a)          :", hasil("dapat_masuk(K, plafon_a)", "K"))
    print("Inf 3 terlambat_disadari(kucing_1, ...) :", hasil("terlambat_disadari(kucing_1, plafon_a)"))
    print("Inf 4 penanganan(kucing_1, T)           :", hasil("penanganan(kucing_1, T)", "T"))
    print("Inf 5 terjebak(kucing_2, plafon_a)      :", hasil("terjebak(kucing_2, plafon_a)"))
    print("Tambahan akses_dipakai(A)               :", hasil("akses_dipakai(A)", "A"))
    print("Tambahan kasus_selesai(R)               :", hasil("kasus_selesai(R)", "R"))
    print()