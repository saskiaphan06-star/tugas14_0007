"""Logika CRUD: Create, Read, Update, Delete data peminjaman buku."""

from excel_storage import baca_semua_data, simpan_semua_data
from perhitungan import buat_record
from tampilan import tampilkan_tabel, tampilkan_daftar_singkat
from validasi import (
    baca_konfirmasi,
    baca_lama_pinjam,
    baca_nomor,
    baca_teks_wajib,
)

PESAN_DATA_KOSONG = "Belum ada data peminjaman. Silakan tambah data lewat menu 1."


def tambah_peminjaman():
    """Create: tambah beberapa data peminjaman sekaligus sampai ketik 'selesai'."""
    daftar_peminjaman = baca_semua_data()
    jumlah_awal = len(daftar_peminjaman)
    print("\n--- TAMBAH PEMINJAMAN (ketik 'selesai' pada Kode Buku untuk berhenti) ---")

    while True:
        kode_buku = input("\nKode Buku   : ").strip()
        if kode_buku.lower() == "selesai":
            break
        if not kode_buku:
            print("  [!] Kode Buku tidak boleh kosong.")
            continue
        judul_buku = baca_teks_wajib("Judul Buku  : ")
        peminjam = baca_teks_wajib("Peminjam    : ")
        lama_pinjam = baca_lama_pinjam("Lama Pinjam (hari): ")

        data_baru = buat_record(kode_buku, judul_buku, peminjam, lama_pinjam)
        daftar_peminjaman.append(data_baru)
        print(
            f"  -> Tercatat. Total Biaya: Rp{data_baru['total_biaya']:,}"
            f" | Status: {data_baru['status']}"
        )

    jumlah_ditambah = len(daftar_peminjaman) - jumlah_awal
    if jumlah_ditambah == 0:
        print("Tidak ada data yang ditambahkan.")
    elif simpan_semua_data(daftar_peminjaman):
        print(f"\n{jumlah_ditambah} data berhasil disimpan ke file Excel.")


def lihat_peminjaman():
    """Read: tampilkan seluruh data beserta ringkasan."""
    daftar_peminjaman = baca_semua_data()
    print("\n--- DATA PEMINJAMAN BUKU ---")
    if not daftar_peminjaman:
        print(PESAN_DATA_KOSONG)
        return
    tampilkan_tabel(daftar_peminjaman)


def ubah_peminjaman():
    """Update: ubah field data berdasarkan No; ENTER = tidak diubah."""
    daftar_peminjaman = baca_semua_data()
    print("\n--- UBAH DATA PEMINJAMAN ---")
    if not daftar_peminjaman:
        print(PESAN_DATA_KOSONG)
        return

    tampilkan_daftar_singkat(daftar_peminjaman)
    nomor = baca_nomor("\nPilih No data yang diubah: ", len(daftar_peminjaman))
    if nomor is None:
        return

    data_lama = daftar_peminjaman[nomor - 1]
    print("(Tekan ENTER tanpa mengetik untuk tidak mengubah field)")
    kode_buku = input(f"Kode Buku [{data_lama['kode_buku']}]: ").strip() or data_lama["kode_buku"]
    judul_buku = input(f"Judul Buku [{data_lama['judul_buku']}]: ").strip() or data_lama["judul_buku"]
    peminjam = input(f"Peminjam [{data_lama['peminjam']}]: ").strip() or data_lama["peminjam"]
    lama_pinjam_baru = baca_lama_pinjam(
        f"Lama Pinjam [{data_lama['lama_pinjam']}]: ", boleh_kosong=True
    )
    lama_pinjam = data_lama["lama_pinjam"] if lama_pinjam_baru is None else lama_pinjam_baru

    # Total Biaya dan Status dihitung ulang di buat_record
    data_baru = buat_record(kode_buku, judul_buku, peminjam, lama_pinjam)
    print(
        f"\nHasil perubahan: {data_baru['kode_buku']} | {data_baru['judul_buku']} | "
        f"{data_baru['peminjam']} | {data_baru['lama_pinjam']} hari | "
        f"Rp{data_baru['total_biaya']:,} | {data_baru['status']}"
    )
    if not baca_konfirmasi("Simpan perubahan? (y/n): "):
        print("Perubahan dibatalkan.")
        return

    daftar_peminjaman[nomor - 1] = data_baru
    if simpan_semua_data(daftar_peminjaman):
        print("Data berhasil diubah dan ringkasan diperbarui.")


def hapus_peminjaman():
    """Delete: hapus data berdasarkan No lalu No di Excel otomatis berurutan."""
    daftar_peminjaman = baca_semua_data()
    print("\n--- HAPUS DATA PEMINJAMAN ---")
    if not daftar_peminjaman:
        print(PESAN_DATA_KOSONG)
        return

    tampilkan_daftar_singkat(daftar_peminjaman)
    nomor = baca_nomor("\nPilih No data yang dihapus: ", len(daftar_peminjaman))
    if nomor is None:
        return

    data_dihapus = daftar_peminjaman[nomor - 1]
    if not baca_konfirmasi(
        f"Yakin hapus {data_dihapus['kode_buku']} - {data_dihapus['judul_buku']}? (y/n): "
    ):
        print("Penghapusan dibatalkan.")
        return

    # Data di bawahnya otomatis bergeser; simpan_semua_data me-renumber No
    # dan menulis ulang ringkasan tepat di bawah data terakhir.
    del daftar_peminjaman[nomor - 1]
    if simpan_semua_data(daftar_peminjaman):
        print("Data berhasil dihapus, nomor diurutkan ulang.")