% =================================================================
% FILE: prolog_kb.pl
% Knowledge Base Logika Orde Pertama (FOL) untuk Analisis Isu Kontemporer
% =================================================================

% --- TEMA: [ISI NAMA TEMA TUGAS BESAR ANDA DI SINI] ---
% Contoh Tema: Optimasi Distribusi Bantuan Sosial
% Predikat Utama: punya_gudang, terdapat_bencana, rute_rusak, butuh_alternatif, prioritas

% -----------------------------------------------------------------
% 1. DEFINISI FACTS (Minimal 8 Facts / Proposisi Dasar)
%    Contoh: kota(bandung).
%            membutuhkan_bantuan(daerah_a).
% -----------------------------------------------------------------

kota(bandung).
kota(cimahi).
punya_gudang(bandung).
terdapat_bencana(cimahi).
jalan_utama_rusak(tol_padaleunyi).
membutuhkan_bantuan(daerah_a).
membutuhkan_bantuan(daerah_b).
gudang_terdekat(bandung, daerah_a).
terkena_dampak(daerah_a, tol_padaleunyi). % Fakta tambahan untuk Rule 4

% -----------------------------------------------------------------
% 2. DEFINISI RULES (Minimal 5 Rules / Implikasi FOL)
%    Variabel harus diawali dengan huruf KAPITAL (X, Y, Z)
%    Contoh: pusat_distribusi(X) :- punya_gudang(X).
% -----------------------------------------------------------------

% Rule 1: Jika kota X punya gudang, maka X adalah pusat distribusi.
pusat_distribusi(X) :- punya_gudang(X).

% Rule 2: Jika X bencana dan gudang terdekatnya Y, maka Y wajib salur.
wajib_salur(Y) :- terdapat_bencana(X), gudang_terdekat(Y, X).

% Rule 3: Jika jalan Z rusak, maka rute Z tidak optimal.
rute_tidak_optimal(Z) :- jalan_utama_rusak(Z).

% Rule 4: Butuh rute alternatif jika membutuhkan bantuan DAN terkena dampak rute rusak.
butuh_rute_alternatif(X) :-
membutuhkan_bantuan(X),
terkena_dampak(X, Z),
rute_tidak_optimal(Z).

% Rule 5: Prioritas jika pusat distribusi DAN wajib salur.
prioritas_penyaluran(X) :- pusat_distribusi(X), wajib_salur(X).

% --- TAMBAHKAN FACTS DAN RULES ANDA DI BAWAH INI ---
% ...