import os

import streamlit as st
from dotenv import load_dotenv
from google import genai


MODEL_NAME = "gemini-2.5-flash"
MAX_CSV_CHARACTERS = 12000


def load_api_key() -> str | None:
    """Membaca API key Gemini dari file .env atau environment variable."""
    load_dotenv()
    return os.getenv("GEMINI_API_KEY")


def read_uploaded_csv(uploaded_file) -> str:
    """Membaca file CSV sebagai teks tanpa library tambahan."""
    return uploaded_file.getvalue().decode("utf-8", errors="replace")


def build_prompt(csv_text: str, analysis_goal: str, detail_level: str) -> str:
    """Menyusun prompt analisis CSV agar hasilnya terstruktur."""
    return f"""
Anda adalah data analyst yang membantu pemula memahami data CSV.

Analisis CSV berikut:
- Tujuan analisis: {analysis_goal}
- Detail output: {detail_level}

Aturan output:
- Gunakan bahasa Indonesia.
- Jelaskan struktur kolom dan pola data penting.
- Temukan insight, anomali, data kosong, dan potensi masalah kualitas data.
- Berikan rekomendasi analisis lanjutan.
- Jangan mengarang angka yang tidak bisa disimpulkan dari data.

Data CSV:
{csv_text}
"""


def generate_result(api_key: str, prompt: str) -> str:
    """Mengirim prompt ke Gemini dan mengembalikan hasil analisis."""
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(model=MODEL_NAME, contents=prompt)
    return response.text or ""


def main() -> None:
    st.set_page_config(page_title="AI CSV Data Analyzer", page_icon="AI", layout="centered")
    st.title("AI CSV Data Analyzer")
    st.caption("Upload CSV kecil, lalu Gemini akan membantu menemukan insight data.")

    api_key = load_api_key()
    if not api_key:
        st.error("GEMINI_API_KEY belum ditemukan. Buat file .env dari .env.example.")
        st.stop()

    with st.sidebar:
        st.header("Pengaturan")
        detail_level = st.selectbox("Detail output", ["Ringkas", "Sedang", "Detail"])
        st.info("Model: gemini-2.5-flash")

    with st.form("csv_form"):
        uploaded_file = st.file_uploader("Upload file CSV", type=["csv"])
        analysis_goal = st.text_area(
            "Tujuan analisis",
            height=120,
            placeholder="Contoh: cari tren penjualan, cek data kosong, atau pahami segmentasi pelanggan.",
        )
        submitted = st.form_submit_button("Analisis CSV")

    if submitted:
        clean_goal = analysis_goal.strip()
        if uploaded_file is None:
            st.warning("Upload file CSV terlebih dahulu.")
            st.stop()
        if not clean_goal:
            st.warning("Masukkan tujuan analisis terlebih dahulu.")
            st.stop()

        csv_text = read_uploaded_csv(uploaded_file).strip()
        if not csv_text:
            st.warning("File CSV kosong atau tidak bisa dibaca.")
            st.stop()
        if len(csv_text) > MAX_CSV_CHARACTERS:
            st.warning(f"CSV terlalu panjang. Maksimal {MAX_CSV_CHARACTERS} karakter.")
            st.stop()

        prompt = build_prompt(csv_text, clean_goal, detail_level)
        with st.spinner("Gemini sedang menganalisis CSV..."):
            try:
                result = generate_result(api_key, prompt)
            except Exception as error:
                st.error(f"Terjadi error saat menghubungi Gemini: {error}")
                st.stop()

        if not result.strip():
            st.warning("Gemini tidak mengembalikan analisis. Coba lagi.")
            st.stop()

        st.subheader("Hasil Analisis CSV")
        st.markdown(result)


if __name__ == "__main__":
    main()
