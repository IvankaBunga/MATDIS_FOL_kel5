% --- Fakta Dasar (Variabel / Predikat N-ary) ---
berkeliaran_di(kucing_1, kompleks_asdi_karya).
kucing_liar_di_sekitar(kompleks_asdi_karya, ada).
berdekatan(kompleks_asdi_karya, plafon_a).
terhubung(kompleks_asdi_karya, plafon_a).
mempengaruhi(plafon_a, penghuni_a).
pemeriksaan_rutin(plafon_a, tidak_ada).

% --- Fakta Struktur Kuantitatif (Graf Berbobot) ---
lebar_akses(plafon_a, cm(15)).
jarak(kompleks_asdi_karya, plafon_a, meter(3)).
ukuran_celah(kucing_1, cm(10)).
kapasitas_beban(plafon_a, kg(40)).
frekuensi_gangguan(kucing_1, per_minggu(4)).

% --- Rules Inferensi (Variabel Terikat & Konsisten) ---
akses_kucing(Area, Objek) :-
    kucing_liar_di_sekitar(Area, ada),
    berdekatan(Area, Objek).

rute_gangguan(Area, Objek) :-
    akses_kucing(Area, Objek),
    terhubung(Area, Objek).

risiko_dampak(Area, Objek, Penghuni) :-
    rute_gangguan(Area, Objek),
    mempengaruhi(Objek, Penghuni),
    pemeriksaan_rutin(Objek, tidak_ada).

% --- Predikat Temporal / Spasial (Task C) ---
tanggal_kejadian(plafon_a, tanggal(9, 4, 2026)).
kejadian_waktu(plafon_a, waktu(pagi, tidak_diketahui), koordinat(lat(-3.34), lon(114.62))).
lokasi_administratif(kompleks_asdi_karya, kabupaten_banjar, kalimantan_selatan).