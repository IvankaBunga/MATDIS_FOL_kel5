from pyswip import Prolog

# --- Inisialisasi dan Memuat Knowledge Base ---
prolog = Prolog()
KB_FILE = "prolog_kb.pl"

try:
    prolog.consult(KB_FILE)
    print(f"KB Prolog '{KB_FILE}' berhasil dimuat.")
except Exception as e:
    print(f"ERROR: Gagal memuat KB. Pastikan file '{KB_FILE}' ada di folder ini dan sintaks Prolog-nya benar.")
    exit()

# --- Task 06: Inferensi Multi-Solusi (Menguji Rules Lanjutan) ---
print("\n--- Task 06: Inferensi Lanjutan ---")

# Data Simulasi Input (Bisa dari input user/data sensor di aplikasi nyata)
SIMULASI_SCORE = 9
SIMULASI_KATEGORI = 'infrastruktur'

# 1. Query: Diagnosa Penuh (Menguji Rule Diagnosa)
# Mencari rekomendasi berdasarkan simulasi data
print("\n[Query 1] Diagnosa Isu Pasteur (Score 9, Infrastruktur):")
# Kita harus menggunakan variabel X, Y, Z untuk menangkap semua kemungkinan hasil
query_1 = prolog.query(f"diagnosa_proyek(pasteur, {SIMULASI_SCORE}, {SIMULASI_KATEGORI}, Rekomendasi)")

print("Rekomendasi yang ditemukan:")
for i, solusi in enumerate(query_1):
    print(f"- [Solusi {i+1}]: {solusi['Rekomendasi']}")
    
# 2. Query: Pencarian Penyebab Kunci (Menguji List Membership / member/2)
# Mencari isu/area yang memiliki penyebab spesifik 'kurang_rambu'
PENYEBAB_KUNCI = 'kurang_rambu'
print(f"\n[Query 2] Area mana yang memiliki penyebab kunci '{PENYEBAB_KUNCI}'?")
query_2 = prolog.query(f"penyebab_kunci(Area, {PENYEBAB_KUNCI})")

solusi_area = [d["Area"] for d in query_2]
print(f"Area terdampak: {solusi_area}")

# 3. Query: Komparasi dan Struktur (Menguji data kuantitatif)
# Mencari area yang biaya pemeliharaannya lebih dari 100
AMBANG_BIAYA = 100
print(f"\n[Query 3] Area yang Biaya Pemeliharaannya > {AMBANG_BIAYA} Jt/km:")
# Menggunakan Rule ad-hoc di Python, atau menambahkan Rule ke Prolog jika sering digunakan.
# Di sini kita akan menggunakan query langsung:
query_3 = prolog.query(f"data_proyek(Area, _, biaya(Biaya)), Biaya > {AMBANG_BIAYA}")

solusi_biaya = [f"{d['Area']} (Biaya: {d['Biaya']} Jt)" for d in query_3]
print(f"Hasil: {solusi_biaya}")

# --- Penutup ---
print("\nImplementasi Pyswip Selesai. Lanjutkan dengan Analisis Kritis HOTS (Tugas C).")