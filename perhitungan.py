"""Fungsi perhitungan: biaya sewa, status keterlambatan, dan ringkasan."""

from config import (
    TARIF_PER_HARI,
    BATAS_HARI_TEPAT_WAKTU,
    STATUS_TERLAMBAT,
    STATUS_TEPAT_WAKTU,
)


def hitung_total_biaya(lama_pinjam):
    """Hitung total biaya sewa = lama pinjam x tarif per hari."""
    return lama_pinjam * TARIF_PER_HARI


def tentukan_status(lama_pinjam):
    """Tentukan status: TERLAMBAT jika lama pinjam > 7 hari."""
    if lama_pinjam > BATAS_HARI_TEPAT_WAKTU:
        return STATUS_TERLAMBAT
    return STATUS_TEPAT_WAKTU


def buat_record(kode_buku, judul_buku, peminjam, lama_pinjam):
    """Bentuk satu data peminjaman lengkap dengan biaya dan status."""
    return {
        "kode_buku": kode_buku,
        "judul_buku": judul_buku,
        "peminjam": peminjam,
        "lama_pinjam": lama_pinjam,
        "total_biaya": hitung_total_biaya(lama_pinjam),
        "status": tentukan_status(lama_pinjam),
    }


def hitung_ringkasan(daftar_peminjaman):
    """Hitung total biaya, rata-rata lama pinjam, dan jumlah terlambat."""
    jumlah_data = len(daftar_peminjaman)
    total_biaya = sum(data["total_biaya"] for data in daftar_peminjaman)
    total_hari = sum(data["lama_pinjam"] for data in daftar_peminjaman)
    rata_rata_lama = round(total_hari / jumlah_data, 2) if jumlah_data else 0
    jumlah_terlambat = sum(
        1 for data in daftar_peminjaman if data["status"] == STATUS_TERLAMBAT
    )
    return {
        "total_biaya": total_biaya,
        "rata_rata_lama": rata_rata_lama,
        "jumlah_terlambat": jumlah_terlambat,
    }