"""
Logika perhitungan zakat (fungsi Python murni, mudah diuji).
Aturan dasar: nisab 85 gram emas, haul 1 tahun, kadar 2,5%.
Harga emas SELALU diberikan sebagai input karena berubah setiap hari.
"""

NISAB_EMAS_GRAM = 85
KADAR_ZAKAT = 0.025
HAUL_BULAN = 12
ZAKAT_FITRAH_KG_BERAS = 2.5


def rupiah(angka: float) -> str:
    return "Rp" + f"{round(angka):,}".replace(",", ".")


def _cek_positif(**nilai) -> str | None:
    for nama, v in nilai.items():
        if v is None or v < 0:
            return f"Input '{nama}' tidak valid (harus berupa angka >= 0)."
    return None


def hitung_zakat_penghasilan(penghasilan_bulanan: float, harga_emas_per_gram: float,
                             penghasilan_tambahan_bulanan: float = 0) -> str:
    err = _cek_positif(penghasilan_bulanan=penghasilan_bulanan,
                       harga_emas_per_gram=harga_emas_per_gram,
                       penghasilan_tambahan_bulanan=penghasilan_tambahan_bulanan)
    if err:
        return err
    if harga_emas_per_gram == 0:
        return "Harga emas per gram belum diisi, perhitungan nisab belum bisa dilakukan."
    total = penghasilan_bulanan + penghasilan_tambahan_bulanan
    nisab_tahunan = NISAB_EMAS_GRAM * harga_emas_per_gram
    nisab_bulanan = nisab_tahunan / 12
    baris = [
        "HASIL PERHITUNGAN ZAKAT PENGHASILAN",
        f"- Total penghasilan per bulan: {rupiah(total)}",
        f"- Harga emas: {rupiah(harga_emas_per_gram)}/gram",
        f"- Nisab per tahun (85 gram emas): {rupiah(nisab_tahunan)}",
        f"- Nisab per bulan (nisab tahunan / 12): {rupiah(nisab_bulanan)}",
    ]
    if total >= nisab_bulanan:
        zakat = total * KADAR_ZAKAT
        baris += [f"- Status: SUDAH mencapai nisab, wajib zakat.",
                  f"- Zakat per bulan (2,5%): {rupiah(zakat)}",
                  f"- Setara per tahun: {rupiah(zakat * 12)}"]
    else:
        baris += ["- Status: BELUM mencapai nisab, belum wajib zakat penghasilan.",
                  f"- Kekurangan terhadap nisab bulanan: {rupiah(nisab_bulanan - total)}"]
    return "\n".join(baris)


def hitung_zakat_emas(berat_emas_gram: float, harga_emas_per_gram: float,
                      lama_disimpan_bulan: int = 12) -> str:
    err = _cek_positif(berat_emas_gram=berat_emas_gram,
                       harga_emas_per_gram=harga_emas_per_gram,
                       lama_disimpan_bulan=lama_disimpan_bulan)
    if err:
        return err
    if harga_emas_per_gram == 0:
        return "Harga emas per gram belum diisi."
    nilai = berat_emas_gram * harga_emas_per_gram
    baris = [
        "HASIL PERHITUNGAN ZAKAT EMAS",
        f"- Emas yang dimiliki: {berat_emas_gram} gram (nilai {rupiah(nilai)})",
        f"- Nisab: {NISAB_EMAS_GRAM} gram emas",
        f"- Lama kepemilikan: {lama_disimpan_bulan} bulan (haul = {HAUL_BULAN} bulan)",
    ]
    if berat_emas_gram < NISAB_EMAS_GRAM:
        baris.append(f"- Status: BELUM wajib zakat (kurang {NISAB_EMAS_GRAM - berat_emas_gram:g} gram dari nisab).")
    elif lama_disimpan_bulan < HAUL_BULAN:
        baris.append(f"- Status: sudah mencapai nisab, tetapi BELUM haul (kurang {HAUL_BULAN - lama_disimpan_bulan} bulan).")
    else:
        baris += ["- Status: SUDAH mencapai nisab dan haul, wajib zakat.",
                  f"- Zakat (2,5%): {rupiah(nilai * KADAR_ZAKAT)} atau {berat_emas_gram * KADAR_ZAKAT:g} gram emas"]
    return "\n".join(baris)


def hitung_zakat_tabungan(saldo_tabungan: float, harga_emas_per_gram: float,
                          lama_disimpan_bulan: int = 12) -> str:
    err = _cek_positif(saldo_tabungan=saldo_tabungan,
                       harga_emas_per_gram=harga_emas_per_gram,
                       lama_disimpan_bulan=lama_disimpan_bulan)
    if err:
        return err
    if harga_emas_per_gram == 0:
        return "Harga emas per gram belum diisi."
    nisab = NISAB_EMAS_GRAM * harga_emas_per_gram
    baris = [
        "HASIL PERHITUNGAN ZAKAT TABUNGAN",
        f"- Saldo tabungan: {rupiah(saldo_tabungan)}",
        f"- Nisab (85 gram emas): {rupiah(nisab)}",
        f"- Lama mengendap: {lama_disimpan_bulan} bulan (haul = {HAUL_BULAN} bulan)",
    ]
    if saldo_tabungan < nisab:
        baris.append(f"- Status: BELUM wajib zakat (kurang {rupiah(nisab - saldo_tabungan)} dari nisab).")
    elif lama_disimpan_bulan < HAUL_BULAN:
        baris.append(f"- Status: sudah mencapai nisab, tetapi BELUM haul (kurang {HAUL_BULAN - lama_disimpan_bulan} bulan).")
    else:
        baris += ["- Status: SUDAH mencapai nisab dan haul, wajib zakat.",
                  f"- Zakat (2,5%): {rupiah(saldo_tabungan * KADAR_ZAKAT)}"]
    return "\n".join(baris)


def hitung_zakat_fitrah(jumlah_jiwa: int, harga_beras_per_kg: float) -> str:
    err = _cek_positif(jumlah_jiwa=jumlah_jiwa, harga_beras_per_kg=harga_beras_per_kg)
    if err:
        return err
    if jumlah_jiwa < 1 or harga_beras_per_kg == 0:
        return "Jumlah jiwa dan harga beras per kg harus diisi."
    per_jiwa = ZAKAT_FITRAH_KG_BERAS * harga_beras_per_kg
    return "\n".join([
        "HASIL PERHITUNGAN ZAKAT FITRAH (dalam bentuk uang)",
        f"- Ukuran per jiwa: {ZAKAT_FITRAH_KG_BERAS} kg beras x {rupiah(harga_beras_per_kg)}/kg = {rupiah(per_jiwa)}",
        f"- Jumlah jiwa: {jumlah_jiwa}",
        f"- Total: {rupiah(per_jiwa * jumlah_jiwa)}",
        "- Catatan: besaran resmi per daerah biasanya ditetapkan BAZNAS/Kemenag setempat.",
    ])
