% --- 5 Facts Berbasis Variabel / Predikat N-ary ---
kesadaran_penghuni(penghuni_rumah, rendah).
pemeriksaan_rutin(plafon_atau_atap, tidak_ada).
kucing_berkeliaran_bebas(kucing_sekitar, ya).
kepadatan_bangunan(kompleks_asdi_karya, tinggi).
kucing_liar_di_sekitar(kompleks_asdi_karya, ada).

% --- 5 Facts dengan Struktur / Fungtor ---
kondisi_rongga_plafon(plafon_utama, lebar_akses(sempit), jalur_keluar(tertutup_tanpa_jalan_keluar)).
koneksi_rongga_plafon(plafon_utama, terhubung_luar(ya), akses_masuk(area_luar)).
celah_bangunan(atap_lisplang_ventilasi, tertutup_rapat(tidak), ada_celah(ya)).
naluri_kucing(kucing_plafon, memanjat_tempat_tinggi(ya), menjelajah_ruang_sempit(ya)).
posisi_dan_akses_keluar(kucing_plafon, lokasi(rongga_plafon), jalan_keluar_ditemukan(tidak)).

% --- Relasi Pendukung Antar Objek (X dan Y) ---
berdekatan(kompleks_asdi_karya, area_sekitar_rumah).
berdekatan(area_sekitar_rumah, plafon_utama).
terhubung(area_sekitar_rumah, atap_lisplang_ventilasi).
terhubung(atap_lisplang_ventilasi, plafon_utama).
mempengaruhi(kucing_sekitar, kucing_plafon).
mempengaruhi(penghuni_rumah, kucing_plafon).

% --- 3 Rules Inferensi Relasional (Minimal 2 Variabel: X dan Y) ---
potensi_akses_hewan(X, Y) :-
    kepadatan_bangunan(X, tinggi),
    kucing_liar_di_sekitar(X, ada),
    berdekatan(X, Y).

risiko_masuk_plafon(X, Y) :-
    naluri_kucing(X, memanjat_tempat_tinggi(ya), menjelajah_ruang_sempit(ya)),
    terhubung(_, Y),
    celah_bangunan(Y, tertutup_rapat(tidak), ada_celah(ya)).

terjebak_terlambat_disadari(X, Y) :-
    posisi_dan_akses_keluar(X, lokasi(rongga_plafon), jalan_keluar_ditemukan(tidak)),
    kondisi_rongga_plafon(plafon_utama, lebar_akses(sempit), jalur_keluar(tertutup_tanpa_jalan_keluar)),
    kesadaran_penghuni(Y, rendah),
    pemeriksaan_rutin(_, tidak_ada),
    mempengaruhi(Y, X).