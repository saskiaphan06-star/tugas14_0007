"""Fungsi tampilan terminal: menu, tabel, dan daftar singkat."""

from perhitungan import hitung_ringkasan

garis_menu = "=" * 44

def tampilkan_menu():
    """Cetak menu utama aplikasi."""
    print(garis_menu)
    print("   APLIKASI PEMINJAMAN BUKU PERPUSTAKAAN   ")
    print(garis_menu)
    print(" 1. Tambah peminjaman (Create)")
    print(" 2. Lihat semua peminjaman (Read)")
    print(" 3. Ubah peminjaman (Update)")
    print(" 4. Hapus peminjaman (Delete)")
    print(" 5. Keluar")
    print(garis_menu)


def _format_rupiah(angka):
    """Ubah angka menjadi teks Rupiah, contoh 14000 -> Rp14.000"""
    return f"Rp{angka:,}".replace(",", ".")


def tampilkan_tabel(daftar_peminjaman):
    """Cetak seluruh data dalam tabel dengan border +, -, | beserta ringkasan."""
    header = ["No", "Kode Buku", "Judul Buku", "Peminjaman", "Lama Peminjaman", "Total Biaya", "Status"]
    baris_tabel = [
        [
            str(nomor), data["kode_buku"], data["juduk_buku"], data["peminjaman"],
            str(data["lama_peminjaman"]), _format_rupiah(data["total_biaya"]), data["status"]
        ]
        for nomor, data in enumerate(daftar_peminjaman, start=1)
    ]

    # Lebar tiap kolom mengikuti teks terpanjang 
    lebar_kolom = [
        max(len(str(baris[i])) for baris in [header] + baris_tabel)
        for i in range(len(header))
    ]
    garis = "+" + "+".join("-" * (lebar + 2) for lebar in lebar_kolom) + "+"


    def format_baris(isi):
        return "| " + " | ".join(teks.ljust(lebar) for teks, lebar in zip(isi, lebar_kolom)) + " |"


    print(garis)
    print(format_baris(header))
    print(garis)
    for baris in baris_tabel:
        print(format_baris(baris))
    print(garis)

    ringkasan = hitung_ringkasan(daftar_peminjaman)
    print(f"Total Biaya Peminjaman  : {_format_rupiah(ringkasan['total_biaya'])}")
    print(f"Rata-rata Lama Peminjaman: {ringkasan['rata_rata_lama']} hari")
    print(f"Jumlah Peminjaman Terlambat: {ringkasan['jumlah_terlambat']}")



def tampilkan_daftar_singkat(daftar_peminjaman):
    """Cetak daftar NO dan Kode Buku (dipakai sebelum Update/Delete)."""
    print("\nDaftar Peminjaman")
    for nomor, data in enumerate(daftar_peminjaman, start=1):
        print(f" {nomor}. {data['Kode_Buku']} - {data['Judul_Buku']}")

        

    
