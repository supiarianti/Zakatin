# Zakatin - Chatbot Zakat & Keuangan Syariah

Chatbot AI untuk mahasiswa dan generasi muda muslim (18-25 tahun) agar mudah memahami zakat, menghitung zakat, dan memahami istilah keuangan syariah. Dikembangkan dari starter Multazam.

- **Kelompok:** Keuangan (Kelas A)
- **Anggota / NIM:** Nazwa Zalfa (1237050031), Supi Arianti (1227050130)
- **Link Aplikasi Live (Deployment):** [https://zakatin.streamlit.app/](https://zakatin.streamlit.app/)
- **Link Video Pengujian:** [https://drive.google.com/file/d/1LhMr2gG7PQ90zqorxVBdfh3igECgUL8L/view?usp=sharing](https://drive.google.com/file/d/1LhMr2gG7PQ90zqorxVBdfh3igECgUL8L/view?usp=sharing)

## Fitur
1. Tanya jawab zakat & keuangan syariah berbasis **RAG** (FAISS + embedding Gemini)
2. **Kalkulator zakat** lewat function calling: penghasilan, emas, tabungan, fitrah
3. Penjelasan istilah (nisab, haul, riba, akad, dll) dengan bahasa santai
4. Riwayat percakapan (multi-turn), klarifikasi pertanyaan ambigu, penolakan out-of-domain, dan pengakuan jujur saat informasi tidak tersedia
5. Sidebar harga emas (nisab mengikuti harga emas)

## Arsitektur
    Pengguna -> Streamlit (app.py) -> Agent LangChain (Gemini)
                                        |-- cari_dokumen_zakat -> FAISS (faiss_zakat_db) <- ingest.py <- data/
                                        |-- hitung_zakat_penghasilan / emas / tabungan / fitrah (zakat_calc.py)
                                        -> jawaban + sumber

## Struktur
- `app.py` : aplikasi Streamlit, agent, tools, system prompt
- `zakat_calc.py` : logika perhitungan zakat
- `ingest.py` : membangun indeks FAISS dari dokumen di `data/`
- `config.py` : path, nama model, pembacaan API key via environment variable (bukan hardcode)
- `data/` : sumber pengetahuan: `Pemberdayaan_ZIS_Berbasis_Pesantren.pdf` (BAZNAS Puskas, 92 hlm) + `ringkasan_dasar_zakat.md` (pelengkap istilah syariah)
- `.env.example` : contoh variabel lingkungan tanpa kredensial asli

## Cara menjalankan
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

## Ringkasan Pengujian (6 Kategori)
| Kategori | Contoh / Skenario | Status / Catatan |
| :--- | :--- | :--- |
| Basic Information Query | Apa saja syarat wajib zakat bagi muzakki? | Sesuai — menjawab berdasarkan dokumen BAZNAS & menyertakan sumber |
| Contextual Question | Kalau haul itu maksudnya apa? | Sesuai — konteks syarat zakat dari putaran sebelumnya terjaga |
| Multi-turn Conversation | Apakah semua jenis zakat harus menunggu haul? | Sesuai — riwayat obrolan nyambung & membedakan zakat ber-haul vs tidak |
| Ambiguous Question | Yang itu maksudnya apa ya? | Sesuai — meminta klarifikasi topik/jenis zakat tanpa menebak |
| Out-of-Domain Question | Bagaimana cara menghitung pajak kendaraan bermotor? | Sesuai — menolak sopan & mengarahkan kembali ke topik zakat |
| Knowledge Limitation | Berapa saldo kas UPZ masjid X per hari ini? | Sesuai — mengakui data internal/real-time tidak tersedia tanpa mengarang |

- **Uji Kalkulator (terverifikasi):** Zakat penghasilan Rp3.000.000/bulan (acuan emas Rp2.458.000/gram, nisab tahunan Rp208.930.000, nisab bulanan Rp17.410.833) -> hasil **BELUM mencapai nisab** (kekurangan Rp14.410.833), sesuai.

## Deploy (Streamlit Community Cloud)
Push ke GitHub (tanpa `.env`), buat app baru, lalu isi Secrets: `GEMINI_API_KEY = "..."`. Sertakan folder `faiss_zakat_db/` di repo atau jalankan `ingest.py` sebelum deploy dan commit hasilnya (pastikan tidak ada kredensial di dalamnya).

## Catatan
API key tidak boleh ikut dikumpulkan/di-commit. Zakatin bukan pemberi fatwa; kasus rumit sebaiknya dikonsultasikan ke BAZNAS/LAZ resmi.
