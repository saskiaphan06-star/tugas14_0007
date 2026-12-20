"""Konfigurasi dan konstanta yang di pakai di seluruh aplikasi."""

nama_file = "peminjaman_buku.xlsx"
tarif_per_hari = 2000  # tarif tetap Rp 2.000 per hari
batas_hari_tepat_waktu = 7  # lebih dari 7 hari = terlambat

status_terlambat = "Terlambat"
status_tepat_waktu = "tepat waktu"

header_kolom = [
    "No", "Kode Buku", "Judul Buku", "Peminjaman",
    "Lama Peminjaman", "Total Biaya", "Status"

]