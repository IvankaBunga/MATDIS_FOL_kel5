% =========================================================
% prolog_kb.pl - Knowledge Base Analisis Isu Kontemporer (Pertemuan 10)
% =========================================================

% --- CORE PREDICATES ---
% Rule format:
% rekomendasi_solusi(Isu, Score_Kritis, Kategori_Isu, Rekomendasi_Tindakan).

% Tingkat Kritis (Severity Levels):
% minor_issue (Score < 4)
% moderate_issue (Score 4-7)
% critical_issue (Score > 7)

% Kategori Fishbone (Environment Conditions):
% infrastruktur, regulasi, volume_data, perilaku_manusia

% ======================
% SEVERITY CLASSIFICATION (Adaptasi severity/2)
% ======================

% Klasifikasi tingkat kekritisan isu berdasarkan Skor Kekritisan (1-10)
tingkat_kritis(Score, minor_issue) :- Score < 4.
tingkat_kritis(Score, moderate_issue) :- Score >= 4, Score =< 7.
tingkat_kritis(Score, critical_issue) :- Score > 7.

% ======================
% AKAR MASALAH (FACTS)
% ======================

% Facts: Memodelkan data isu (Nama_Isu, Kategori, List_Penyebab_Spesifik)
% Nama_Isu di sini bisa jadi nama jalan atau area yang terdampak
isu_teridentifikasi(pasteur, 9, infrastruktur, [kapasitas_jalan_rendah, exit_toll_tunggal, kurang_rambu]).
isu_teridentifikasi(pasirkaliki, 7, regulasi, [parkir_liar_dibiarkan, absen_petugas_sore, regulasi_tidak_tegas]).
isu_teridentifikasi(sukajadi, 5, perilaku_manusia, [buang_sampah_sembarangan, trotoar_dipakai_PKL]).

% Facts: Data Kuantitatif (untuk Komparasi Lanjutan)
% data_proyek(Isu, Kapasitas, Biaya_Pemeliharaan)
data_proyek(pasteur, kapasitas(2500), biaya(150)).
data_proyek(pasirkaliki, kapasitas(1800), biaya(120)).


% ======================
% REKOMENDASI RULES (Adaptasi recommendation/5)
% ======================

% ----------------------
% REKOMENDASI KRITIS (Severity > 7)
% ----------------------

% KRITIS - INFRASTRUKTUR
rekomendasi_solusi(Isu, critical_issue, infrastruktur,
    'KRITIS (Infra): Usulkan redesign geometrik dan perluasan jalan. Prioritas anggaran tinggi.') :-
    % Memastikan isu ini ada
    isu_teridentifikasi(Isu, _, infrastruktur, _).

% KRITIS - REGULASI
rekomendasi_solusi(Isu, critical_issue, regulasi,
    'KRITIS (Regulasi): Implementasi kebijakan one-way/ganjil-genap darurat. Tingkatkan denda 200%.') :-
    isu_teridentifikasi(Isu, _, regulasi, _).

% ----------------------
% REKOMENDASI MODERATE (Severity 4-7)
% ----------------------

% MODERATE - INFRASTRUKTUR
rekomendasi_solusi(Isu, moderate_issue, infrastruktur,
    'MODERATE (Infra): Optimasi lampu lalin. Pengecatan ulang marka jalan.') :-
    isu_teridentifikasi(Isu, _, infrastruktur, _).

% MODERATE - PERILAKU MANUSIA
rekomendasi_solusi(Isu, moderate_issue, perilaku_manusia,
    'MODERATE (Perilaku): Kampanye publik masif. Pasang CCTV di titik rawan.') :-
    isu_teridentifikasi(Isu, _, perilaku_manusia, _).

% ----------------------
% UTILITY DAN FALLBACK RULES
% ----------------------

% Rule Utility: Mencari Penyebab Kunci (Menggunakan member/2)
penyebab_kunci(Isu, Penyebab) :-
    isu_teridentifikasi(Isu, _, _, ListPenyebab),
    member(Penyebab, ListPenyebab).

% Rule Diagnosa (Adaptasi diagnose/5)
% Menggabungkan tingkat kekritisan dan kategori isu
diagnosa_proyek(Isu, Score, Kategori, Rekomendasi) :-
    tingkat_kritis(Score, Tingkat),
    rekomendasi_solusi(Isu, Tingkat, Kategori, Rekomendasi).