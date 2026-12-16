# Untuk menjalankan aplikasi ini:
# 1. Pastikan SWI-Prolog dan Streamlit terinstal.
# 2. Pastikan file 'prolog_kb.pl' berada di folder yang sama.
# 3. Jalankan di terminal: streamlit run app_inferensi_streamlit.py

import streamlit as st
from pyswip import Prolog

# Nama file Knowledge Base Prolog
KB_FILE = 'prolog_kb.pl'

# --- 1. SETUP DAN INISIALISASI PROLOG ---
if 'prolog' not in st.session_state:
    try:
        # Inisialisasi Prolog dan memuat KB
        prolog = Prolog()
        prolog.consult(KB_FILE) 
        
        st.session_state.prolog = prolog
        st.session_state.kb_loaded = True
        
    except Exception as e:
        st.error(f"Gagal memuat SWI-Prolog atau file '{KB_FILE}'. Pastikan SWI-Prolog terinstal dan file KB ada.")
        st.error(f"Error detail: {e}")
        st.stop()

prolog = st.session_state.prolog

# --- 2. DEFINISI INFERENSI/QUERY ---

# List 5 Inferensi yang akan diuji oleh mahasiswa
# MAHASISWA HARUS MENGGANTI QUERY DAN DESKRIPSI INI SESUAI DENGAN prolog_kb.pl MEREKA
inferensi_list = [
    {
        "nama": "Inferensi 1: Pusat Distribusi",
        "query": "pusat_distribusi(X)",
        "deskripsi": "Uji Rule 1. Siapa saja yang merupakan pusat distribusi? (Uji Modus Ponens Sederhana)"
    },
    {
        "nama": "Inferensi 2: Wajib Salur",
        "query": "wajib_salur(Y)",
        "deskripsi": "Uji Rule 2. Gudang/kota mana yang wajib menyalurkan bantuan? (Uji Rantai 2 Langkah)"
    },
    {
        "nama": "Inferensi 3: Rute Alternatif",
        "query": "butuh_rute_alternatif(X)",
        "deskripsi": "Uji Rule 4. Daerah mana yang membutuhkan rute alternatif? (Uji Konjungsi kompleks)"
    },
    {
        "nama": "Inferensi 4: Prioritas Kebijakan",
        "query": "prioritas_penyaluran(X)",
        "deskripsi": "Uji Rule 5. Siapa yang menjadi prioritas penyaluran? (Uji Kombinasi Rule)"
    },
    {
        "nama": "Inferensi 5: Uji Fakta Negatif",
        "query": "terdapat_bencana(bandung)",
        "deskripsi": "Uji fakta yang diharapkan False: Apakah Bandung mengalami bencana?"
    }
]

def run_query(query):
    """Menjalankan query Prolog dan memformat hasilnya."""
    try:
        results = list(prolog.query(query))
        
        if not results:
            return "Kesimpulan: TIDAK VALID / TIDAK DITEMUKAN (False)"
        
        # Memformat hasil untuk variabel terikat
        if results and isinstance(results[0], dict):
            formatted_results = ", ".join([f"{k} = {v}" for item in results for k, v in item.items()])
            return f"Kesimpulan: VALID. Hasil: {formatted_results}"
        
        # Jika hasilnya hanya True
        return "Kesimpulan: VALID. Proposisi terbukti benar (True)."

    except Exception as e:
        return f"ERROR: Terjadi kesalahan sintaks Prolog: {e}"

# --- 3. TAMPILAN APLIKASI STREAMLIT ---

st.set_page_config(layout="wide")
st.title("🤖 Logic Programming GUI: KB Analisis Isu Kontemporer")
st.markdown(f"Status KB: **File `{KB_FILE}`** berhasil dimuat.")
st.markdown("---")

col_kb, col_query = st.columns([1, 2])

with col_kb:
    st.header("Knowledge Base (KB)")
    st.markdown("KB dimuat dari file eksternal `prolog_kb.pl`")
    
    st.subheader("Struktur Prolog (.pl)")
    # Membaca isi file prolog_kb.pl untuk ditampilkan
    try:
        with open(KB_FILE, 'r') as f:
            kb_content = f.read()
        st.code(kb_content, language="prolog")
    except FileNotFoundError:
        st.warning(f"File {KB_FILE} tidak ditemukan. Mohon pastikan file KB ada di direktori yang sama.")


with col_query:
    st.header("Uji Inferensi Rantai Penalaran (FOL)")
    st.info("Pilih salah satu dari 5 Inferensi yang telah Anda rancang:")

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
    custom_query = st.text_input("Masukkan Query Prolog Anda (cth: pusat_distribusi(bandung) )")
    if st.button("JALANKAN QUERY KUSTOM"):
        if custom_query:
            result = run_query(custom_query)
            st.markdown(f"**Hasil Query Kustom:** {result}")
