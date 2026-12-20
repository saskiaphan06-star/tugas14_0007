"""Program utama: hanya menampilkan menu dan memanggil fungsi (tanpa logika CRUD)."""

from crud import (
    tambah_peminjaman,
    lihat_peminjaman,
    ubah_peminjaman,
    hapus_peminjaman,
)
from tampilan import tampilkan_menu


def jalankan_aplikasi():
    """Loop menu utama sampai pengguna memilih Keluar."""
    aksi_menu = {
        "1": tambah_peminjaman,
        "2": lihat_peminjaman,
        "3": ubah_peminjaman,
        "4": hapus_peminjaman,
    }
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu [1-5]: ").strip()
        if pilihan == "5":
            print("\nTerima kasih. Sampai jumpa!")
            break
        if pilihan in aksi_menu:
            aksi_menu[pilihan]()
        else:
            print("  [!] Pilihan tidak valid. Masukkan angka 1-5.")


if __name__ == "__main__":
    jalankan_aplikasi()