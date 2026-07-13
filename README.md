# Project 26 - AI CSV Data Analyzer

AI CSV Data Analyzer adalah aplikasi Streamlit untuk menganalisis file CSV kecil dan menghasilkan insight data dengan Google Gemini API melalui package `google-genai`.

## Fitur

- Upload file CSV
- Input tujuan analisis
- Pilihan detail output
- Validasi file dan panjang data
- Error handling saat API gagal
- Output insight, anomali, dan rekomendasi analisis

## Teknologi

- Python 3.13+
- Streamlit
- Google Gemini API (`google-genai`)
- python-dotenv
- VS Code
- Virtual Environment

## Cara Menjalankan

1. Buat virtual environment.

```bash
python -m venv venv
```

2. Aktifkan virtual environment.

```bash
venv\Scripts\activate
```

3. Install dependency.

```bash
pip install -r requirements.txt
```

4. Buat file `.env` berdasarkan `.env.example`, lalu isi API key Gemini.

```env
GEMINI_API_KEY=YOUR_API_KEY
```

5. Jalankan aplikasi.

```bash
streamlit run app.py
```

## Catatan

Jangan upload file `.env` ke repository. File tersebut sudah masuk ke `.gitignore`.
