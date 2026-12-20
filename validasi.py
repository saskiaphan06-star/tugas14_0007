"""Fungsi validasi input dari pengguna."""


def baca_lama_pinjam(pesan, boleh_kosong=False):
    """Minta input lama pinjam sampai berupa bilangan bulat >= 1.

    Jika boleh_kosong=True, ENTER tanpa isi mengembalikan None.
    """
    while True:
        teks = input(pesan).strip()
        if boleh_kosong and teks == "":
            return None
        try:
            lama_pinjam = int(teks)
        except ValueError:
            print("  [!] Error: Lama Pinjam harus berupa angka bulat. Coba lagi.")
            continue
        if lama_pinjam < 1:
            print("  [!] Error: Lama Pinjam minimal 1 hari. Coba lagi.")
            continue
        return lama_pinjam


def baca_teks_wajib(pesan):
    """Minta input teks yang tidak boleh kosong."""
    while True:
        teks = input(pesan).strip()
        if teks:
            return teks
        print("  [!] Error: Input tidak boleh kosong. Coba lagi.")


def baca_konfirmasi(pesan):
    """Minta konfirmasi y/n; kembalikan True jika 'y'."""
    while True:
        jawaban = input(pesan).strip().lower()
        if jawaban in ("y", "n"):
            return jawaban == "y"
        print("  [!] Ketik 'y' untuk ya atau 'n' untuk tidak.")


def baca_nomor(pesan, jumlah_data):
    """Minta nomor data yang valid (1..jumlah_data); None jika tidak valid."""
    teks = input(pesan).strip()
    try:
        nomor = int(teks)
    except ValueError:
        print("  [!] Error: Nomor harus berupa angka.")
        return None
    if not 1 <= nomor <= jumlah_data:
        print(f"  [!] Nomor {nomor} tidak ditemukan (pilih 1-{jumlah_data}).")
        return None
    return nomor