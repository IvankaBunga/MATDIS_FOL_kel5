% --- Fakta Dasar (Variabel / Predikat N-ary) ---
kucing_liar_di_sekitar(kompleks_asdi_karya, ada).
berdekatan(kompleks_asdi_karya, plafon_utama).
terhubung(kompleks_asdi_karya, plafon_utama).
mempengaruhi(plafon_utama, penghuni_rumah).
pemeriksaan_rutin(plafon_utama, tidak_ada).

% --- Fakta Struktur Kuantitatif (Graf Berbobot) ---
lebar_akses(plafon_utama, cm(15)).
jarak(kompleks_asdi_karya, plafon_utama, meter(3)).
ukuran_celah(kucing_plafon, cm(10)).
kapasitas_beban(plafon_utama, kg(40)).
frekuensi_gangguan(kucing_plafon, per_minggu(4)).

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
kejadian_waktu(plafon_utama, waktu(malam, 22_00), koordinat(lat(-6.91), lon(107.61))).