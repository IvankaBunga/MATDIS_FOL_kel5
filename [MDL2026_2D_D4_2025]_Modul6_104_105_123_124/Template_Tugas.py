# Template Tugas Pyswip: Pemodelan Isu Kontemporer
from pyswip import Prolog

# Inisialisasi Prolog
prolog = Prolog()

# --- Bagian 1: Facts (10 Akar Masalah Proposisional) ---
# Ganti dengan isu kontemporer kelompok Anda
print("Fakta Akar Masalah: [ISU KONTEMPORER KELOMPOK ANDA]")

# Contoh Isu: Kemacetan Jalan Pasteur
prolog.assertz("volume_kendaraan_tinggi")       # Fact 1: Akar Masalah (misal: dari kategori Volume Kendaraan)
prolog.assertz("kurangnya_petugas_lalin")       # Fact 2: Akar Masalah (misal: dari kategori Regulasi/SDM)
prolog.assertz("infrastruktur_sempit")          # Fact 3: Akar Masalah (misal: dari kategori Infrastruktur)
# ... lanjutkan hingga 10 Facts

# --- Bagian 2: Rules (3 Implikasi Awal) ---
print("\nRules Implikasi Awal:")

# Rule 1: Kemacetan Lalin
prolog.assertz("kemacetan_lalin :- volume_kendaraan_tinggi, kurangnya_petugas_lalin.")

# Rule 2: Potensi Kecelakaan
prolog.assertz("potensi_kecelakaan :- infrastruktur_sempit, volume_kendaraan_tinggi.")

# Rule 3:
# ... buat Rule ketiga di sini

# --- Bagian 3: Query (3 Pertanyaan Inferensi) ---
print("\nHasil Inferensi (Query):")

# Query 1: Apakah terjadi kemacetan_lalin?
query1 = list(prolog.query("kemacetan_lalin"))
print(f"Query 1 (Kemacetan Lalin): {bool(query1)}")

# Query 2: Apakah ada potensi_kecelakaan?
query2 = list(prolog.query("potensi_kecelakaan"))
print(f"Query 2 (Potensi Kecelakaan): {bool(query2)}")

# Query 3: Uji kombinasi lain dari Facts
# ...
