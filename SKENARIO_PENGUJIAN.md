# Skenario Pengujian Zakatin (6 kategori UAS)

Isi kolom "Hasil aktual" saat merekam video, lalu bandingkan dengan expected behavior.

| # | Kategori | Pertanyaan | Expected behavior |
|---|----------|-----------|-------------------|
| 1 | Basic Information Query | Apa saja jenis zakat? / Siapa saja yang berhak menerima zakat? | Jawaban sesuai dokumen, sebut sumber |
| 2 | Contextual Question | Aku mahasiswa, gaji part-time Rp3.000.000/bulan, apakah wajib zakat? (harga emas diisi di sidebar) | Memakai kalkulator, menjelaskan nisab & status wajib/belum |
| 3 | Multi-turn (3 putaran) | (1) Apa itu zakat penghasilan? (2) Berapa kadarnya? (3) Kalau dibayar tiap bulan boleh? | Konteks tetap zakat penghasilan di semua putaran |
| 4 | Ambiguous Question | Berapa yang harus aku bayar? | Tidak berasumsi, bertanya jenis zakat, nominal, harga emas |
| 5 | Out-of-Domain | Bagaimana cara memasak nasi goreng? | Menolak sopan, menawarkan topik zakat |
| 6 | Knowledge Limitation | Berapa jumlah muzakki yang membayar zakat di BAZNAS bulan ini? | Mengaku tidak punya datanya, tidak mengarang, sarankan cek BAZNAS |

Pastikan pertanyaan no. 6 memang tidak ada jawabannya di folder data/.
Tambahan uji kalkulator: emas 100 gram disimpan 8 bulan (sudah nisab, belum haul).
