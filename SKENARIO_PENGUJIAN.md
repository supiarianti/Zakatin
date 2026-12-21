# Skenario Pengujian Zakatin (6 kategori UAS)

- **Kelompok:** Keuangan (Kelas A)
- **Anggota / NIM:** Nazwa Zalfa (1237050031), Supi Arianti (1227050130)

Rekap hasil pengujian aplikasi pada 6 kategori skenario UAS serta verifikasi kalkulator zakat. Seluruh skenario di bawah telah diselaraskan dengan demonstrasi video, poster A3, dan `README.md`.

| # | Kategori | Pertanyaan / Skenario | Expected behavior | Hasil aktual / status |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Basic Information Query | Apa saja syarat wajib zakat bagi muzakki? | Jawaban sesuai dokumen BAZNAS & menyebut sumber | Sesuai — menjawab berdasarkan dokumen BAZNAS & menyertakan sumber |
| 2 | Contextual Question | Kalau haul itu maksudnya apa? | Menjawab konteks syarat zakat dari putaran sebelumnya | Sesuai — konteks syarat zakat dari putaran sebelumnya terjaga |
| 3 | Multi-turn Conversation (3 putaran) | (1) Apa saja syarat wajib zakat bagi muzakki? (2) Kalau haul itu maksudnya apa? (3) Apakah semua jenis zakat harus menunggu haul? | Konteks tetap terjaga & membedakan zakat ber-haul vs tidak | Sesuai — riwayat obrolan nyambung & membedakan zakat ber-haul vs tidak |
| 4 | Ambiguous Question | Yang itu maksudnya apa ya? | Tidak berasumsi, meminta klarifikasi jenis zakat/topik | Sesuai — meminta klarifikasi topik/jenis zakat tanpa menebak |
| 5 | Out-of-Domain Question | Bagaimana cara menghitung pajak kendaraan bermotor? | Menolak sopan & mengalihkan ke topik zakat | Sesuai — menolak sopan & mengarahkan kembali ke topik zakat |
| 6 | Knowledge Limitation | Berapa saldo kas UPZ masjid X per hari ini? | Mengakui data tidak tersedia, tidak mengarang, sarankan cek pengurus | Sesuai — mengakui data internal/real-time tidak tersedia tanpa mengarang |

## Catatan Verifikasi
- Pertanyaan no. 6 dipastikan tidak ada jawabannya di folder `data/`.
- Kalkulator zakat sudah diuji dan terverifikasi: pengujian zakat penghasilan Rp3.000.000/bulan dengan harga emas di sidebar Rp2.458.000/gram menghasilkan nisab tahunan Rp208.930.000, nisab bulanan Rp17.410.833, status **BELUM mencapai nisab**, serta kekurangan Rp14.410.833 (sesuai perhitungan matematis).
- Konsistensi pembulatan angka dan keselarasan acuan harga emas tetap dicatat sebagai bahan evaluasi pengembangan selanjutnya.
