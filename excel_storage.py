"""Fungsi membaca dan menulis file Excel (peminjaman_buku.xlsx)."""

import os

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

from config import NAMA_FILE, HEADER_KOLOM
from perhitungan import buat_record, hitung_ringkasan

FORMAT_RUPIAH = '"Rp"#,##0'
BORDER_TIPIS = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin"),
)


def file_sudah_ada():
    """Cek apakah file Excel sudah dibuat."""
    return os.path.exists(NAMA_FILE)


def baca_semua_data():
    """Baca seluruh data peminjaman dari Excel; list kosong jika file belum ada."""
    if not file_sudah_ada():
        return []
    try:
        workbook = load_workbook(NAMA_FILE)
    except Exception as error:
        print(f"  [!] File Excel tidak dapat dibaca ({error}).")
        return []
    sheet = workbook.active
    daftar_peminjaman = []
    # Baris data berakhir ketika kolom No tidak lagi berisi angka (baris kosong)
    for baris in sheet.iter_rows(min_row=2, values_only=True):
        nomor = baris[0]
        if not isinstance(nomor, int):
            break
        kode_buku, judul_buku, peminjam, lama_pinjam = baris[1:5]
        daftar_peminjaman.append(
            buat_record(kode_buku, judul_buku, peminjam, int(lama_pinjam))
        )
    return daftar_peminjaman


def _styling_header(sheet):
    """Beri gaya pada baris header: bold, teks biru, latar kuning, rata tengah."""
    font_header = Font(bold=True, color="0000FF")
    latar_kuning = PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")
    rata_tengah = Alignment(horizontal="center", vertical="center")
    for kolom, nama_header in enumerate(HEADER_KOLOM, start=1):
        sel = sheet.cell(row=1, column=kolom, value=nama_header)
        sel.font = font_header
        sel.fill = latar_kuning
        sel.alignment = rata_tengah
        sel.border = BORDER_TIPIS
    sheet.row_dimensions[1].height = 25


def _tulis_baris_data(sheet, daftar_peminjaman):
    """Tulis semua baris data (No otomatis berurutan 1, 2, 3, ...)."""
    for nomor, data in enumerate(daftar_peminjaman, start=1):
        baris = nomor + 1
        nilai_baris = [
            nomor, data["kode_buku"], data["judul_buku"], data["peminjam"],
            data["lama_pinjam"], data["total_biaya"], data["status"],
        ]
        for kolom, nilai in enumerate(nilai_baris, start=1):
            sel = sheet.cell(row=baris, column=kolom, value=nilai)
            sel.border = BORDER_TIPIS
        sheet.cell(row=baris, column=6).number_format = FORMAT_RUPIAH


def _tulis_ringkasan(sheet, daftar_peminjaman):
    """Tulis 3 baris ringkasan setelah 1 baris kosong di bawah data."""
    ringkasan = hitung_ringkasan(daftar_peminjaman)
    baris_awal = len(daftar_peminjaman) + 3  # header + data + 1 baris kosong
    isi_ringkasan = [
        ("Total Biaya Peminjaman", ringkasan["total_biaya"], FORMAT_RUPIAH),
        ("Rata-rata Lama Pinjam", ringkasan["rata_rata_lama"], "0.00"),
        ("Jumlah Peminjaman Terlambat", ringkasan["jumlah_terlambat"], "0"),
    ]
    for urutan, (label, nilai, format_angka) in enumerate(isi_ringkasan):
        baris = baris_awal + urutan
        # Label digabung di kolom A-E agar muat, nilai di kolom F (Total Biaya)
        sheet.merge_cells(start_row=baris, start_column=1, end_row=baris, end_column=5)
        sheet.cell(row=baris, column=1, value=label).font = Font(bold=True)
        sel_nilai = sheet.cell(row=baris, column=6, value=nilai)
        sel_nilai.number_format = format_angka
        sel_nilai.font = Font(bold=True)
        for kolom in range(1, 7):
            sheet.cell(row=baris, column=kolom).border = BORDER_TIPIS


def _atur_lebar_kolom(sheet):
    """Atur lebar kolom: No = 5, Judul Buku >= 25, lainnya menyesuaikan."""
    lebar_kolom = {"A": 5, "B": 14, "C": 30, "D": 22, "E": 13, "F": 16, "G": 15}
    for huruf_kolom, lebar in lebar_kolom.items():
        sheet.column_dimensions[huruf_kolom].width = lebar


def simpan_semua_data(daftar_peminjaman):
    """Tulis ulang seluruh file Excel (header, data, ringkasan) dari daftar data.

    Menulis ulang dari awal menjamin No tetap berurutan dan ringkasan
    selalu berada tepat di bawah data terakhir. Return True jika berhasil.
    """
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Peminjaman Buku"

    _styling_header(sheet)
    _tulis_baris_data(sheet, daftar_peminjaman)
    _tulis_ringkasan(sheet, daftar_peminjaman)
    _atur_lebar_kolom(sheet)
    sheet.freeze_panes = "A2"  # header tidak ikut ter-scroll

    try:
        workbook.save(NAMA_FILE)
    except PermissionError:
        print(f"  [!] Gagal menyimpan: tutup dulu file '{NAMA_FILE}' jika sedang dibuka di Excel.")
        return False
    return True
"""Fungsi membaca dan menulis file Excel (peminjaman_buku.xlsx)."""

import os

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

from config import NAMA_FILE, HEADER_KOLOM
from perhitungan import buat_record, hitung_ringkasan

FORMAT_RUPIAH = '"Rp"#,##0'
BORDER_TIPIS = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin"),
)


def file_sudah_ada():
    """Cek apakah file Excel sudah dibuat."""
    return os.path.exists(NAMA_FILE)


def baca_semua_data():
    """Baca seluruh data peminjaman dari Excel; list kosong jika file belum ada."""
    if not file_sudah_ada():
        return []
    try:
        workbook = load_workbook(NAMA_FILE)
    except Exception as error:
        print(f"  [!] File Excel tidak dapat dibaca ({error}).")
        return []
    sheet = workbook.active
    daftar_peminjaman = []
    # Baris data berakhir ketika kolom No tidak lagi berisi angka (baris kosong)
    for baris in sheet.iter_rows(min_row=2, values_only=True):
        nomor = baris[0]
        if not isinstance(nomor, int):
            break
        kode_buku, judul_buku, peminjam, lama_pinjam = baris[1:5]
        daftar_peminjaman.append(
            buat_record(kode_buku, judul_buku, peminjam, int(lama_pinjam))
        )
    return daftar_peminjaman


def _styling_header(sheet):
    """Beri gaya pada baris header: bold, teks biru, latar kuning, rata tengah."""
    font_header = Font(bold=True, color="0000FF")
    latar_kuning = PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")
    rata_tengah = Alignment(horizontal="center", vertical="center")
    for kolom, nama_header in enumerate(HEADER_KOLOM, start=1):
        sel = sheet.cell(row=1, column=kolom, value=nama_header)
        sel.font = font_header
        sel.fill = latar_kuning
        sel.alignment = rata_tengah
        sel.border = BORDER_TIPIS
    sheet.row_dimensions[1].height = 25


def _tulis_baris_data(sheet, daftar_peminjaman):
    """Tulis semua baris data (No otomatis berurutan 1, 2, 3, ...)."""
    for nomor, data in enumerate(daftar_peminjaman, start=1):
        baris = nomor + 1
        nilai_baris = [
            nomor, data["kode_buku"], data["judul_buku"], data["peminjam"],
            data["lama_pinjam"], data["total_biaya"], data["status"],
        ]
        for kolom, nilai in enumerate(nilai_baris, start=1):
            sel = sheet.cell(row=baris, column=kolom, value=nilai)
            sel.border = BORDER_TIPIS
        sheet.cell(row=baris, column=6).number_format = FORMAT_RUPIAH


def _tulis_ringkasan(sheet, daftar_peminjaman):
    """Tulis 3 baris ringkasan setelah 1 baris kosong di bawah data."""
    ringkasan = hitung_ringkasan(daftar_peminjaman)
    baris_awal = len(daftar_peminjaman) + 3  # header + data + 1 baris kosong
    isi_ringkasan = [
        ("Total Biaya Peminjaman", ringkasan["total_biaya"], FORMAT_RUPIAH),
        ("Rata-rata Lama Pinjam", ringkasan["rata_rata_lama"], "0.00"),
        ("Jumlah Peminjaman Terlambat", ringkasan["jumlah_terlambat"], "0"),
    ]
    for urutan, (label, nilai, format_angka) in enumerate(isi_ringkasan):
        baris = baris_awal + urutan
        # Label digabung di kolom A-E agar muat, nilai di kolom F (Total Biaya)
        sheet.merge_cells(start_row=baris, start_column=1, end_row=baris, end_column=5)
        sheet.cell(row=baris, column=1, value=label).font = Font(bold=True)
        sel_nilai = sheet.cell(row=baris, column=6, value=nilai)
        sel_nilai.number_format = format_angka
        sel_nilai.font = Font(bold=True)
        for kolom in range(1, 7):
            sheet.cell(row=baris, column=kolom).border = BORDER_TIPIS


def _atur_lebar_kolom(sheet):
    """Atur lebar kolom: No = 5, Judul Buku >= 25, lainnya menyesuaikan."""
    lebar_kolom = {"A": 5, "B": 14, "C": 30, "D": 22, "E": 13, "F": 16, "G": 15}
    for huruf_kolom, lebar in lebar_kolom.items():
        sheet.column_dimensions[huruf_kolom].width = lebar


def simpan_semua_data(daftar_peminjaman):
    """Tulis ulang seluruh file Excel (header, data, ringkasan) dari daftar data.

    Menulis ulang dari awal menjamin No tetap berurutan dan ringkasan
    selalu berada tepat di bawah data terakhir. Return True jika berhasil.
    """
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Peminjaman Buku"

    _styling_header(sheet)
    _tulis_baris_data(sheet, daftar_peminjaman)
    _tulis_ringkasan(sheet, daftar_peminjaman)
    _atur_lebar_kolom(sheet)
    sheet.freeze_panes = "A2"  # header tidak ikut ter-scroll

    try:
        workbook.save(NAMA_FILE)
    except PermissionError:
        print(f"  [!] Gagal menyimpan: tutup dulu file '{NAMA_FILE}' jika sedang dibuka di Excel.")
        return False
    return True