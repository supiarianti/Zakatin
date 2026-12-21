# Zakatin - Chatbot Zakat & Keuangan Syariah

Chatbot AI untuk mahasiswa dan generasi muda muslim (18-25 tahun) agar mudah memahami zakat, menghitung zakat, dan memahami istilah keuangan syariah. Dikembangkan dari starter Multazam.

- **Link Aplikasi Live (Deployment):** `[Masukkan URL Streamlit Cloud / deployment]`
- **Link Video Pengujian:** `[Opsional: Masukkan link Google Drive / YouTube]`

## Fitur
1. Tanya jawab zakat & keuangan syariah berbasis **RAG** (FAISS + embedding Gemini)
2. **Kalkulator zakat** lewat function calling: penghasilan, emas, tabungan, fitrah
3. Penjelasan istilah (nisab, haul, riba, akad, dll) dengan bahasa santai
4. Riwayat percakapan (multi-turn), klarifikasi pertanyaan ambigu, penolakan out-of-domain, dan pengakuan jujur saat informasi tidak tersedia
5. Sidebar harga emas (nisab mengikuti harga emas)

## Arsitektur
```text
Pengguna -> Streamlit (app.py) -> Agent LangChain (Gemini)
                                    |-- cari_dokumen_zakat -> FAISS (faiss_zakat_db) <- ingest.py <- data/
                                    |-- hitung_zakat_penghasilan / emas / tabungan / fitrah (zakat_calc.py)
                                    -> jawaban + sumber
```

## Struktur
- `app.py` : aplikasi Streamlit, agent, tools, system prompt
- `zakat_calc.py` : logika perhitungan zakat
- `ingest.py` : membangun indeks FAISS dari dokumen di `data/`
- `config.py` : path, nama model, pembacaan API key via environment variable (bukan hardcode)
- `data/` : sumber pengetahuan: `Pemberdayaan_ZIS_Berbasis_Pesantren.pdf` (BAZNAS Puskas, 92 hlm) + `ringkasan_dasar_zakat.md` (pelengkap istilah syariah)
- `.env.example` : contoh variabel lingkungan tanpa kredensial asli

## Cara menjalankan
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env        # isi GEMINI_API_KEY
# 1) dokumen sumber sudah ada di folder data/ (tambahkan fatwa DSN-MUI / OJK bila ada)
python ingest.py            # bangun indeks
streamlit run app.py
```

## Ringkasan Pengujian (6 Kategori)
| Kategori | Contoh / Skenario | Status / Catatan |
| :--- | :--- | :--- |
| Basic Information Query | `[Isi pertanyaan dasar]` | `[Sesuai / Perlu perbaikan]` |
| Contextual Question | `[Isi pertanyaan berkonteks]` | `[Sesuai / Perlu perbaikan]` |
| Multi-turn Conversation | `[Isi percakapan lanjutan]` | `[Sesuai / Perlu perbaikan]` |
| Ambiguous Question | `[Isi pertanyaan ambigu]` | `[Sesuai / Perlu perbaikan]` |
| Out-of-Domain Question | `[Isi pertanyaan luar domain]` | `[Sesuai / Perlu perbaikan]` |
| Knowledge Limitation | `[Isi pertanyaan di luar data]` | `[Sesuai / Perlu perbaikan]` |

## Deploy (Streamlit Community Cloud)
Push ke GitHub (tanpa `.env`), buat app baru, lalu isi Secrets: `GEMINI_API_KEY = "..."`. Sertakan folder `faiss_zakat_db/` di repo atau jalankan `ingest.py` sebelum deploy dan commit hasilnya (pastikan tidak ada kredensial di dalamnya).

## Catatan
API key tidak boleh ikut dikumpulkan/di-commit. Zakatin bukan pemberi fatwa; kasus rumit sebaiknya dikonsultasikan ke BAZNAS/LAZ resmi.
```[cite: 4, 6, 7, 8, 9]
