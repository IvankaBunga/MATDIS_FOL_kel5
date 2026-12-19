% =================================================================
% FILE: prolog_kb.pl
% Knowledge Base FOL - Kasus Kucing Terjebak di Plafon Rumah
% Sumber: Redaksi8, 9 April 2026 (Damkar Kabupaten Banjar); graf 25 node (Tubes).
% Aturan fakta (revisi dosen): setiap fact = predikat(Subjek, Objek).
% Tag: [BERITA] disebut berita | [ASUMSI] asumsi fishbone | [HIPOTETIS] pembanding buatan
% =================================================================

:- dynamic berkondisi/2, berstatus/2.   % diubah saat berpindah parallel world

% ---- 1. JENIS ENTITAS (dalam semesta = peliharaan, luar semesta = non-peliharaan)  [Modul 6 no.3 dan no.5] ----
adalah(kucing_1, kucing_non_peliharaan).                          % [ASUMSI] kucing di berita; berita tidak menyebut pemilik
adalah(kucing_2, kucing_peliharaan).                              % [HIPOTETIS] kucing tetangga, kucing pembanding

% ---- 2. LETAK, BAGIAN BANGUNAN, KEPADATAN  [no.4, no.7, no.8] ----
terletak_di(rumah_a, kompleks_asdi_karya).                        % [BERITA] Komplek Asdi Karya
terletak_di(rumah_b, kompleks_asdi_karya).                        % [HIPOTETIS] bangunan b
terletak_di(rumah_c, kompleks_asdi_karya).                        % [HIPOTETIS] bangunan c
berkepadatan(kompleks_asdi_karya, tinggi).                        % [ASUMSI]
berdekatan_dengan(rumah_a, rumah_b).                              % [ASUMSI]
berdekatan_dengan(rumah_b, rumah_c).                              % [ASUMSI]
bagian_dari(plafon_a, rumah_a).                                   % [BERITA]
bagian_dari(atap_a, rumah_a).                                     % [ASUMSI]
bagian_dari(lisplang_a, rumah_a).                                 % [ASUMSI]
bagian_dari(ventilasi_a, rumah_a).                                % [ASUMSI]

% ---- 3. SIFAT DAN HUBUNGAN STRUKTUR  [no.6, no.7, no.8] ----
bersifat(plafon_a, sempit).                                       % [BERITA] akses sempit
bersifat(plafon_a, tertutup).                                     % [BERITA] akses tertutup
bersifat(plafon_a, tinggi).                                       % [ASUMSI]
bersifat(plafon_a, tersembunyi).                                  % [ASUMSI]
memiliki(atap_a, celah_terbuka).                                  % [ASUMSI]
memiliki(lisplang_a, celah_terbuka).                              % [ASUMSI]
memiliki(ventilasi_a, celah_terbuka).                             % [ASUMSI]
terhubung_dengan(plafon_a, atap_a).                               % [ASUMSI]
terhubung_dengan(plafon_a, lisplang_a).                           % [ASUMSI]
terhubung_dengan(plafon_a, ventilasi_a).                          % [ASUMSI]
terhubung_dengan(atap_a, area_luar).                              % [ASUMSI]
terhubung_dengan(lisplang_a, area_luar).                          % [ASUMSI]
terhubung_dengan(ventilasi_a, area_luar).                         % [ASUMSI]

% ---- 4. PENGHUNI  [no.1, no.2] ----
menghuni(penghuni_a, rumah_a).                                    % [BERITA] pemilik rumah
menghuni(penghuni_b, rumah_b).                                    % [HIPOTETIS]
dipelihara_oleh(kucing_2, penghuni_b).                            % [HIPOTETIS]
tidak_menyadari(penghuni_a, risiko_hewan_masuk_plafon).           % [ASUMSI]
tidak_memeriksa(penghuni_a, plafon_a).                            % [ASUMSI]

% ---- 5. KUCING  [no.3, no.5, no.9, no.10] ----
berkeliaran_di(kucing_1, kompleks_asdi_karya).                    % [ASUMSI]
berkeliaran_di(kucing_2, kompleks_asdi_karya).                    % [HIPOTETIS]
dibiarkan(kucing_2, berkeliaran_bebas).                           % [HIPOTETIS]
tertarik_pada(kucing_1, tinggi).                                  % [ASUMSI] naluri memanjat
tertarik_pada(kucing_1, tersembunyi).                             % [ASUMSI] naluri menjelajah
tertarik_pada(kucing_2, tinggi).                                  % [HIPOTETIS]
tertarik_pada(kucing_2, tersembunyi).                             % [HIPOTETIS]
berada_di(kucing_1, plafon_a).                                    % [BERITA] kucing ditemukan di plafon
tidak_dapat_menemukan(kucing_1, jalan_keluar).                    % [ASUMSI] inti kasus: terjebak

% ---- 6. KEJADIAN DI BERITA (alur graf N1-N10, N17-N25) ----
mendengar(penghuni_a, suara_aneh).                                % [BERITA] N1
meminta_bantuan(penghuni_a, damkar_banjar).                       % [BERITA] N5-N6
menerima_laporan_dari(damkar_banjar, penghuni_a).                 % [BERITA] N7
tiba_di(damkar_banjar, rumah_a).                                  % [BERITA] N10
menemukan(damkar_banjar, kucing_1).                               % [BERITA] N17-N18
memastikan(damkar_banjar, lokasi_aman).                           % [BERITA] N25

% ---- 7. FAKTA SKENARIO (dynamic) - isi berikut = World 1 (berita); World 2 dan 3 mengganti dua predikat ini ----
berkondisi(kucing_1, tidak_bernyawa).                             % [BERITA] World 1; N20
berstatus(akses_utama, tersedia).                                 % [ASUMSI] berita tidak merinci akses; World 3 menggantinya
berstatus(akses_alternatif, tersedia).                            % [ASUMSI] N15

% =================================================================
% RULES (FOL ditulis dengan ASCII: forall, ^ = dan, v = atau, -> = maka)
% =================================================================

% Rule 1 (relasi simetris): berdekatan tidak bergantung arah.
% FOL: forall x,y (BerdekatanDengan(x,y) v BerdekatanDengan(y,x) -> Berdekatan(x,y))
berdekatan(X, Y) :- berdekatan_dengan(X, Y).
berdekatan(X, Y) :- berdekatan_dengan(Y, X).

% Rule 2: kucing berkeliaran = peliharaan yang dibiarkan bebas, ATAU non-peliharaan.
% FOL: forall k,a ((Peliharaan(k) ^ Dibiarkan(k) ^ BerkeliaranDi(k,a)) v (NonPeliharaan(k) ^ BerkeliaranDi(k,a)) -> KucingBerkeliaran(k,a))
kucing_berkeliaran(K, Area) :- adalah(K, kucing_peliharaan), dibiarkan(K, berkeliaran_bebas), berkeliaran_di(K, Area).
kucing_berkeliaran(K, Area) :- adalah(K, kucing_non_peliharaan), berkeliaran_di(K, Area).

% Rule 3: rumah rawan jika di area padat dan punya rumah berdekatan (hewan dapat berpindah antarrumah).
% FOL: forall r,a (TerletakDi(r,a) ^ Berkepadatan(a,tinggi) ^ exists y Berdekatan(r,y) -> RumahRawan(r))
rumah_rawan(Rm) :- terletak_di(Rm, Area), berkepadatan(Area, tinggi), berdekatan(Rm, _).

% Rule 4: ada jalur masuk jika komponen terhubung ke plafon, bercelah, dan terhubung ke area luar.
% FOL: forall p,c (TerhubungDengan(p,c) ^ Memiliki(c,celah) ^ TerhubungDengan(c,area_luar) -> JalurMasuk(p,c))
jalur_masuk(Pl, Komp) :- terhubung_dengan(Pl, Komp), memiliki(Komp, celah_terbuka), terhubung_dengan(Komp, area_luar).

% Rule 5: kucing tertarik pada tempat jika sifat tempat sama dengan yang disukai kucing.
% FOL: forall k,p,s (TertarikPada(k,s) ^ Bersifat(p,s) -> TertarikKe(k,p))
tertarik_ke(K, Pl) :- tertarik_pada(K, Sifat), bersifat(Pl, Sifat).

% Rule 6: 'sempit dan tertutup sehingga tanpa jalur keluar mudah' (kata 'sehingga' = rule, bukan fact).
% FOL: forall p (Bersifat(p,sempit) ^ Bersifat(p,tertutup) -> TanpaJalurKeluarMudah(p))
tanpa_jalur_keluar_mudah(Pl) :- bersifat(Pl, sempit), bersifat(Pl, tertutup).

% --- RANTAI INFERENSI 3 LANGKAH (Rule 7 -> Rule 8 -> Rule 9) ---
% Rule 7 (Premis 1): kucing yang berkeliaran, di rumah rawan, ada jalur masuk, dan tertarik -> dapat masuk plafon.
% FOL: forall k,p,a,r (KucingBerkeliaran(k,a) ^ TerletakDi(r,a) ^ RumahRawan(r) ^ BagianDari(p,r) ^ exists c JalurMasuk(p,c) ^ TertarikKe(k,p) -> DapatMasuk(k,p))
dapat_masuk(K, Pl) :- kucing_berkeliaran(K, Area), terletak_di(Rm, Area), rumah_rawan(Rm), bagian_dari(Pl, Rm), jalur_masuk(Pl, _), tertarik_ke(K, Pl).

% Rule 8 (Premis 2): dapat masuk, sedang berada di dalam, tanpa jalur keluar mudah, tidak menemukan jalan keluar -> terjebak.
% FOL: forall k,p (DapatMasuk(k,p) ^ BeradaDi(k,p) ^ TanpaJalurKeluarMudah(p) ^ TidakDapatMenemukan(k,jalan_keluar) -> Terjebak(k,p))
terjebak(K, Pl) :- dapat_masuk(K, Pl), berada_di(K, Pl), tanpa_jalur_keluar_mudah(Pl), tidak_dapat_menemukan(K, jalan_keluar).

% Rule 9 (Premis 3): terjebak, penghuni tidak menyadari risiko dan tidak memeriksa plafon -> terlambat disadari.
% FOL: forall k,p,r,h (Terjebak(k,p) ^ BagianDari(p,r) ^ Menghuni(h,r) ^ TidakMenyadari(h,risiko) ^ TidakMemeriksa(h,p) -> TerlambatDisadari(k,p))
terlambat_disadari(K, Pl) :- terjebak(K, Pl), bagian_dari(Pl, Rm), menghuni(Ph, Rm), tidak_menyadari(Ph, risiko_hewan_masuk_plafon), tidak_memeriksa(Ph, Pl).

% --- ALUR PENANGANAN (graf N1-N25) ---
% Rule 10: laporan ditindaklanjuti (N1 -> N10).
% FOL: forall d,h,r (Mendengar(h,suara) ^ MemintaBantuan(h,d) ^ MenerimaLaporan(d,h) ^ TibaDi(d,r) ^ Menghuni(h,r) -> LaporanDitindaklanjuti(d,h))
laporan_ditindaklanjuti(D, Ph) :- mendengar(Ph, suara_aneh), meminta_bantuan(Ph, D), menerima_laporan_dari(D, Ph), tiba_di(D, Rm), menghuni(Ph, Rm).

% Rule 11 (titik keputusan N14/N15): akses utama dipakai bila tersedia; jika tidak, akses alternatif.
% FOL: forall a (Berstatus(utama,tersedia) -> AksesDipakai(utama)) ; (Berstatus(utama,tidak_tersedia) ^ Berstatus(alt,tersedia) -> AksesDipakai(alt))
akses_dipakai(akses_utama) :- berstatus(akses_utama, tersedia).
akses_dipakai(akses_alternatif) :- berstatus(akses_utama, tidak_tersedia), berstatus(akses_alternatif, tersedia).

% Rule 12 (titik keputusan N18): penanganan bergantung pada kondisi kucing.
% FOL: forall k (Menemukan(d,k) ^ Berkondisi(k,tidak_bernyawa) -> Penanganan(k,evakuasi_bangkai)) ; (Berkondisi(k,hidup) -> Penanganan(k,evakuasi_hidup) ^ Penanganan(k,pemeriksaan_dokter_hewan))
penanganan(K, evakuasi_bangkai) :- menemukan(_, K), berkondisi(K, tidak_bernyawa).
penanganan(K, evakuasi_hidup) :- menemukan(_, K), berkondisi(K, hidup).
penanganan(K, pemeriksaan_dokter_hewan) :- menemukan(_, K), berkondisi(K, hidup).

% Rule 13 (N25): kasus selesai jika laporan ditindaklanjuti, kucing ditemukan dan ditangani, lokasi dipastikan aman.
% FOL: forall r,d,h,k (LaporanDitindaklanjuti(d,h) ^ Menghuni(h,r) ^ Menemukan(d,k) ^ exists t Penanganan(k,t) ^ Memastikan(d,aman) -> KasusSelesai(r))
kasus_selesai(Rm) :- laporan_ditindaklanjuti(D, Ph), menghuni(Ph, Rm), menemukan(D, K), penanganan(K, _), memastikan(D, lokasi_aman).