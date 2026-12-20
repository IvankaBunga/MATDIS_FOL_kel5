from pyswip import Prolog

# Inisialisasi Prolog
prolog = Prolog()

# --- Bagian 1: Facts (10 Fakta Dasar, format predikat(Subjek, Objek)) ---
print("Fakta Akar Masalah: Permasalahan Kucing Terjebak di Plafon Rumah")

prolog.assertz("berkeliaran_di(kucing_1, kompleks_asdi_karya)")      # Fact 1
prolog.assertz("berkepadatan(kompleks_asdi_karya, tinggi)")          # Fact 2
prolog.assertz("terletak_di(rumah_a, kompleks_asdi_karya)")          # Fact 3
prolog.assertz("bagian_dari(plafon_a, rumah_a)")                     # Fact 4
prolog.assertz("bersifat(plafon_a, sempit)")                         # Fact 5
prolog.assertz("terhubung_dengan(plafon_a, atap_a)")                 # Fact 6
prolog.assertz("memiliki(atap_a, celah_terbuka)")                    # Fact 7
prolog.assertz("berada_di(kucing_1, plafon_a)")                      # Fact 8
prolog.assertz("tidak_dapat_menemukan(kucing_1, jalan_keluar)")      # Fact 9
prolog.assertz("tidak_memeriksa(penghuni_a, plafon_a)")              # Fact 10

# --- Bagian 2: Rules (3 Implikasi Awal) ---
print("\nRules Implikasi Awal:")

# Rule 1: kucing berkeliaran di area padat -> berpotensi mendekati rumah di area itu
prolog.assertz("potensi_kucing_mendekati_rumah(K, Area) :- "
               "berkeliaran_di(K, Area), berkepadatan(Area, tinggi)")

# Rule 2: potensi mendekati rumah + plafon terhubung ke bagian bercelah -> berisiko masuk plafon
prolog.assertz("risiko_kucing_masuk_plafon(K, Pl) :- "
               "potensi_kucing_mendekati_rumah(K, Area), terletak_di(Rm, Area), "
               "bagian_dari(Pl, Rm), terhubung_dengan(Pl, Komp), memiliki(Komp, celah_terbuka)")

# Rule 3: berisiko masuk + di plafon sempit + tak menemukan jalan keluar + tak diperiksa
prolog.assertz("kucing_terjebak_dan_terlambat_disadari(K, Pl) :- "
               "risiko_kucing_masuk_plafon(K, Pl), berada_di(K, Pl), bersifat(Pl, sempit), "
               "tidak_dapat_menemukan(K, jalan_keluar), tidak_memeriksa(_, Pl)")

# --- Bagian 3: Inferensi (3 Query) ---
print("\nHasil Query Inferensi:")
q1 = "potensi_kucing_mendekati_rumah(kucing_1, kompleks_asdi_karya)"
q2 = "risiko_kucing_masuk_plafon(kucing_1, plafon_a)"
q3 = "kucing_terjebak_dan_terlambat_disadari(kucing_1, plafon_a)"
for i, q in enumerate([q1, q2, q3], 1):
    print(f"{i}. {q:<65} -> {bool(list(prolog.query(q)))}")

# Query variabel + uji negatif
print("\nUji tambahan:")
print("Siapa terjebak & terlambat disadari :", [(d['K'], d['Pl']) for d in prolog.query("kucing_terjebak_dan_terlambat_disadari(K, Pl)")])
print("Kucing_2 terjebak?                   :", bool(list(prolog.query("kucing_terjebak_dan_terlambat_disadari(kucing_2, plafon_a)"))))