# ==============================================================================
# Berkas: main.py
# Deskripsi: Skrip pengujian sistem manajemen perpustakaan
# ==============================================================================
from library_item import LibraryItem, Book, Magazine
from library import Library
from member import Member


def main():
    perpus = Library("Perpustakaan ITERA")

    print("--- 1. Menambahkan Item ---")
    perpus.tambah_item(Book("B001", "Pemrograman Python", 2022, "Budi Santoso", 350))
    perpus.tambah_item(Book("B002", "Algoritma dan Struktur Data", 2020, "Siti Aminah", 420))
    perpus.tambah_item(Magazine("M001", "Tech Today", 2026, "Edisi 11", "Media Teknologi"))
    perpus.tambah_item(Magazine("M002", "Sains Populer", 2025, "Edisi 7", "Pustaka Ilmu"))
    perpus.tambah_item(Book("B001", "Duplikat ID", 2021, "Anonim", 100))  # ditolak

    perpus.tampilkan_katalog()

    print("\n--- 2. Pencarian ---")
    item = perpus.cari_by_id("B002")
    print("Cari ID 'B002'   :", item)
    print("Cari judul 'python':")
    for i in perpus.cari_by_judul("python"):
        print("  ", i)
    print("Cari ID 'X999'   :", perpus.cari_by_id("X999"))

    print("\n--- 3. Status Ketersediaan & Peminjaman ---")
    andi = Member("A01", "Andi")
    perpus.pinjam_item("B001", andi)
    perpus.pinjam_item("B001", andi)       # gagal: sedang dipinjam
    perpus.pinjam_item("M001", andi)
    print("Is B001 dipinjam?", perpus.cari_by_id("B001").is_dipinjam)
    perpus.tampilkan_katalog()             # hanya yang tersedia

    print("\n--- 4. Pengembalian & Denda (Polymorphism) ---")
    perpus.kembalikan_item("B001", andi, hari_terlambat=5)  # 5 x 1000
    perpus.kembalikan_item("M001", andi, hari_terlambat=5)  # 5 x 500
    perpus.tampilkan_katalog(hanya_tersedia=False)

    print("\n--- 5. Bukti Enforcement & Encapsulation ---")
    try:
        LibraryItem("X", "Abstrak", 2000)
    except TypeError as err:
        print("Abstract class ditolak:", err)
    try:
        item.item_id = "HACK"
    except AttributeError as err:
        print("Property read-only   :", err)
    try:
        item.tahun_terbit = 3000
    except ValueError as err:
        print("Validasi setter      :", err)


if __name__ == "__main__":
    main()
