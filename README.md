# Zakatin - Chatbot Zakat & Keuangan Syariah

Chatbot AI untuk mahasiswa dan generasi muda muslim (18-25 tahun) agar mudah memahami zakat,
menghitung zakat, dan memahami istilah keuangan syariah. Dikembangkan dari starter Multazam.

## Fitur
1. Tanya jawab zakat & keuangan syariah berbasis **RAG** (FAISS + embedding Gemini)
2. **Kalkulator zakat** lewat function calling: penghasilan, emas, tabungan, fitrah
3. Penjelasan istilah (nisab, haul, riba, akad, dll) dengan bahasa santai
4. Riwayat percakapan (multi-turn), klarifikasi pertanyaan ambigu, penolakan out-of-domain,
   dan pengakuan jujur saat informasi tidak tersedia
5. Sidebar harga emas (nisab mengikuti harga emas)

## Arsitektur
```
Pengguna -> Streamlit (app.py) -> Agent LangChain (Gemini)
                                    |-- cari_dokumen_zakat -> FAISS (faiss_zakat_db) <- ingest.py <- data/
                                    |-- hitung_zakat_penghasilan / emas / tabungan / fitrah (zakat_calc.py)
                                    -> jawaban + sumber
```

## Struktur
- `app.py` : aplikasi Streamlit, agent, tools, system prompt
- `zakat_calc.py` : logika perhitungan zakat
- `ingest.py` : membangun indeks FAISS dari dokumen di `data/`
- `config.py` : path, nama model, pembacaan API key
- `data/` : sumber pengetahuan: `Pemberdayaan_ZIS_Berbasis_Pesantren.pdf` (BAZNAS Puskas, 92 hlm) + `ringkasan_dasar_zakat.md` (pelengkap istilah syariah)

## Cara menjalankan
```bash
pip install -r requirements.txt
cp .env.example .env        # isi GEMINI_API_KEY
# 1) dokumen sumber sudah ada di folder data/ (tambahkan fatwa DSN-MUI / OJK bila ada)
python ingest.py            # bangun indeks
streamlit run app.py
```

## Deploy (Streamlit Community Cloud)
Push ke GitHub (tanpa `.env`), buat app baru, lalu isi Secrets:
`GEMINI_API_KEY = "..."`. Sertakan folder `faiss_zakat_db/` di repo atau jalankan `ingest.py`
sebelum deploy dan commit hasilnya.

## Catatan
API key tidak boleh ikut dikumpulkan/di-commit. Zakatin bukan pemberi fatwa; kasus rumit
sebaiknya dikonsultasikan ke BAZNAS/LAZ resmi.
