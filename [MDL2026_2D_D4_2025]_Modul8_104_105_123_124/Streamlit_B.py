# Untuk menjalankan aplikasi ini:
# 1. Pastikan SWI-Prolog dan Streamlit terinstal.
# 2. Pastikan file 'prolog_kb.pl' berada di folder yang sama.
# 3. Jalankan di terminal: streamlit run app_inferensi_streamlit.py

import streamlit as st
from pyswip import Prolog

KB_FILE = 'prolog_kb_task_b.pl'

# --- 1. SETUP DAN INISIALISASI PROLOG ---
if 'prolog' not in st.session_state:
    try:
        prolog = Prolog()
        prolog.consult(KB_FILE)
        st.session_state.prolog = prolog
        st.session_state.kb_loaded = True
    except Exception as e:
        st.error(f"Gagal memuat SWI-Prolog atau file '{KB_FILE}'. Pastikan SWI-Prolog terinstal dan file KB ada.")
        st.error(f"Error detail: {e}")
        st.stop()

prolog = st.session_state.prolog

# --- 2. PARALLEL WORLD (3 jalur pada graf yang sama) ---
# Hanya dua predikat dinamis yang berubah: berkondisi/2 dan berstatus/2.
WORLDS = {
    "World 1: Real World (berita) - kucing tidak bernyawa, akses utama": [
        ("berkondisi", "kucing_1", "tidak_bernyawa"), ("berstatus", "akses_utama", "tersedia")],
    "World 2: Early Rescue (asumsi) - kucing masih hidup, akses utama": [
        ("berkondisi", "kucing_1", "hidup"), ("berstatus", "akses_utama", "tersedia")],
    "World 3: Alternative Access (asumsi) - kucing hidup, akses alternatif": [
        ("berkondisi", "kucing_1", "hidup"), ("berstatus", "akses_utama", "tidak_tersedia")],
}


def terapkan_world(nama):
    prolog.retractall("berkondisi(kucing_1, _)")
    prolog.retractall("berstatus(akses_utama, _)")
    for p, s, o in WORLDS[nama]:
        prolog.assertz(f"{p}({s}, {o})")


# --- 3. DEFINISI 5 INFERENSI ---
inferensi_list = [
    {
        "nama": "Inferensi 1: Jalur Masuk ke Plafon",
        "query": "jalur_masuk(plafon_a, Komponen)",
        "deskripsi": "Uji Rule 4. Komponen bangunan mana yang menjadi jalur masuk? (Modus Ponens dengan konjungsi 3 fakta)"
    },
    {
        "nama": "Inferensi 2: Kucing yang Dapat Masuk (Kemungkinan)",
        "query": "dapat_masuk(K, plafon_a)",
        "deskripsi": "Uji Rule 7. Kucing mana yang berpotensi masuk plafon? (Kucing non-peliharaan dan peliharaan; rantai beberapa rule)"
    },
    {
        "nama": "Inferensi 3: Terlambat Disadari (Rantai 3 Langkah)",
        "query": "terlambat_disadari(kucing_1, plafon_a)",
        "deskripsi": "Uji Rule 7 -> 8 -> 9. Apakah kucing_1 terjebak dan terlambat disadari? (Rantai 3 langkah)"
    },
    {
        "nama": "Inferensi 4: Penanganan (bergantung World)",
        "query": "penanganan(kucing_1, Tindakan)",
        "deskripsi": "Uji Rule 12. Tindakan apa yang dilakukan? Ganti World di atas untuk melihat hasil berbeda."
    },
    {
        "nama": "Inferensi 5: Uji Fakta Negatif",
        "query": "terjebak(kucing_2, plafon_a)",
        "deskripsi": "Uji yang diharapkan False: kucing_2 dapat masuk, tetapi tidak ada fakta bahwa ia berada di plafon."
    }
]


def run_query(query):
    """Menjalankan query Prolog dan memformat hasilnya."""
    try:
        results = list(prolog.query(query))

        if not results:
            return "Kesimpulan: TIDAK TERBUKTI dari KB (False)"

        if isinstance(results[0], dict) and results[0]:
            parts = []
            for var in results[0].keys():
                nilai = []
                for item in results:
                    v = str(item[var])
                    if v not in nilai:
                        nilai.append(v)
                parts.append(f"{var} = {', '.join(nilai)}")
            return "Kesimpulan: TERBUKTI. Hasil: " + "; ".join(parts)

        return "Kesimpulan: TERBUKTI. Proposisi terbukti benar (True)."
    except Exception as e:
        return f"ERROR: Terjadi kesalahan Prolog: {e}"


# --- 4. TAMPILAN APLIKASI STREAMLIT ---
st.set_page_config(layout="wide")
st.title("🐈 Logic Programming GUI: Kucing Terjebak di Plafon")
st.markdown(f"Status KB: **File `{KB_FILE}`** berhasil dimuat.")
st.markdown("---")

col_kb, col_query = st.columns([1, 2])

with col_kb:
    st.header("Knowledge Base (KB)")
    st.markdown("KB dimuat dari file eksternal `prolog_kb_task_b.pl`")
    st.subheader("Struktur Prolog (.pl)")
    try:
        with open(KB_FILE, 'r', encoding='utf-8') as f:
            kb_content = f.read()
        st.code(kb_content, language="prolog")
    except FileNotFoundError:
        st.warning(f"File {KB_FILE} tidak ditemukan. Mohon pastikan file KB ada di direktori yang sama.")

with col_query:
    st.header("Uji Inferensi Rantai Penalaran (FOL)")
    dunia = st.selectbox("Pilih Parallel World (skenario pada graf):", list(WORLDS.keys()))
    terapkan_world(dunia)
    st.caption("Fakta skenario aktif: " + ", ".join(f"{p}({s}, {o})" for p, s, o in WORLDS[dunia]))
    st.info("Pilih salah satu dari 5 Inferensi yang telah dirancang:")

    for i, item in enumerate(inferensi_list):
        with st.expander(f"{item['nama']} (Uji Query)", expanded=False):
            st.markdown(f"**Tujuan:** {item['deskripsi']}")
            st.code(item['query'], language="prolog")

            if st.button(f"UJI INFERENSI {i+1}", key=f"btn_{i}"):
                result = run_query(item['query'])
                st.success("Hasil Inferensi Ditemukan:")
                st.markdown(f"**Query:** `{item['query']}`")
                st.markdown(f"**Hasil:** {result}")

    st.markdown("---")
    st.subheader("Uji Query Kustom")
    custom_query = st.text_input("Masukkan Query Prolog Anda (cth: akses_dipakai(A) )")
    if st.button("JALANKAN QUERY KUSTOM"):
        if custom_query:
            result = run_query(custom_query)
            st.markdown(f"**Hasil Query Kustom:** {result}")