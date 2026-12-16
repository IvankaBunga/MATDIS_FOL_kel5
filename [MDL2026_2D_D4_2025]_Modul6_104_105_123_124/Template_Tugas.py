from pyswip import Prolog

# Inisialisasi Prolog
prolog = Prolog()

# --- Bagian 1: Facts (10 Akar Masalah Proposisional) ---
print("Fakta Akar Masalah: Permasalahan Kucing Terjebak di Plafon Rumah")

prolog.assertz("penghuni_tidak_menyadari_hewan_masuk_plafon")          # Fact 1
prolog.assertz("tidak_ada_pemeriksaan_rutin_plafon_atau_atap")        # Fact 2
prolog.assertz("kucing_sekitar_dibiarkan_berkeliaran_bebas")          # Fact 3
prolog.assertz("kepadatan_bangunan_tinggi_dan_rumah_berdekatan")       # Fact 4
prolog.assertz("ada_kucing_liar_berkeliaran_di_sekitar")              # Fact 5
prolog.assertz("rongga_plafon_sempit_tertutup_tanpa_jalur_keluar")    # Fact 6
prolog.assertz("rongga_plafon_terhubung_area_luar")                   # Fact 7
prolog.assertz("celah_atap_lisplang_ventilasi_tidak_tertutup_rapat")  # Fact 8
prolog.assertz("kucing_punya_naluri_memanjat_tempat_tinggi")          # Fact 9
prolog.assertz("kucing_di_plafon_tidak_menemukan_jalan_keluar")       # Fact 10

# --- Bagian 2: Rules (3 Implikasi Awal) ---
print("\nRules Implikasi Awal:")

prolog.assertz(
    "potensi_kucing_mendekati_rumah :- "
    "kepadatan_bangunan_tinggi_dan_rumah_berdekatan, "
    "ada_kucing_liar_berkeliaran_di_sekitar, "
    "kucing_sekitar_dibiarkan_berkeliaran_bebas"
)

prolog.assertz(
    "risiko_kucing_masuk_plafon :- "
    "potensi_kucing_mendekati_rumah, "
    "kucing_punya_naluri_memanjat_tempat_tinggi, "
    "celah_atap_lisplang_ventilasi_tidak_tertutup_rapat, "
    "rongga_plafon_terhubung_area_luar"
)

prolog.assertz(
    "kucing_terjebak_dan_terlambat_disadari :- "
    "risiko_kucing_masuk_plafon, "
    "rongga_plafon_sempit_tertutup_tanpa_jalur_keluar, "
    "kucing_di_plafon_tidak_menemukan_jalan_keluar, "
    "penghuni_tidak_menyadari_hewan_masuk_plafon, "
    "tidak_ada_pemeriksaan_rutin_plafon_atau_atap"
)

# --- Bagian 3: Query (3 Pertanyaan Inferensi) ---
print("\nHasil Query Inferensi:")

q1 = bool(list(prolog.query("potensi_kucing_mendekati_rumah")))
q2 = bool(list(prolog.query("risiko_kucing_masuk_plafon")))
q3 = bool(list(prolog.query("kucing_terjebak_dan_terlambat_disadari")))

print(f"1. potensi_kucing_mendekati_rumah          -> {q1}")
print(f"2. risiko_kucing_masuk_plafon              -> {q2}")
print(f"3. kucing_terjebak_dan_terlambat_disadari  -> {q3}")