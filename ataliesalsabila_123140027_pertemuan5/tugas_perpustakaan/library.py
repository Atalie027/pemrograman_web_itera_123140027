# ==============================================================================
# Berkas: library.py
# Deskripsi: Class Library untuk mengelola koleksi item perpustakaan
# ==============================================================================
from library_item import LibraryItem
from member import Member


class Library:
    """
    Mengelola koleksi LibraryItem. Koleksi disimpan di atribut private
    __koleksi sehingga hanya bisa diubah lewat method class ini.
    Polymorphism: Library memanggil get_detail()/hitung_denda() tanpa peduli
    apakah item berupa Book atau Magazine.
    """

    def __init__(self, nama: str):
        self.nama = nama
        self.__koleksi = []  # private

    def tambah_item(self, item: LibraryItem) -> bool:
        """Menambah item. Ditolak jika ID sudah ada."""
        if self.cari_by_id(item.item_id) is not None:
            print(f"  [GAGAL] ID '{item.item_id}' sudah terdaftar.")
            return False
        self.__koleksi.append(item)
        print(f"  [OK] Ditambahkan: {item}")
        return True

    def tampilkan_katalog(self, hanya_tersedia: bool = True):
        """Menampilkan katalog (default hanya item yang tersedia)."""
        judul = "TERSEDIA" if hanya_tersedia else "SEMUA ITEM"
        print(f"\n=== KATALOG {self.nama.upper()} ({judul}) ===")
        ada = False
        for item in self.__koleksi:
            if hanya_tersedia and item.is_dipinjam:
                continue
            print(item.get_detail())  # polymorphism
            ada = True
        if not ada:
            print("(kosong)")

    def cari_by_id(self, item_id: str):
        """Mencari item berdasarkan ID. Mengembalikan item atau None."""
        for item in self.__koleksi:
            if item.item_id == item_id:
                return item
        return None

    def cari_by_judul(self, kata_kunci: str) -> list:
        """Mencari item berdasarkan judul (case-insensitive, sebagian kata)."""
        kunci = kata_kunci.lower()
        return [i for i in self.__koleksi if kunci in i.judul.lower()]

    def pinjam_item(self, item_id: str, member: Member) -> bool:
        """Memproses peminjaman item oleh anggota."""
        item = self.cari_by_id(item_id)
        if item is None:
            print(f"  [GAGAL] Item '{item_id}' tidak ditemukan.")
            return False
        if not member.bisa_meminjam():
            print(f"  [GAGAL] {member.nama} sudah mencapai batas {Member.MAKS_PINJAM} pinjaman.")
            return False
        if not item.pinjam():
            print(f"  [GAGAL] '{item.judul}' sedang dipinjam.")
            return False
        member.tambah_pinjaman(item)
        print(f"  [OK] {member.nama} meminjam '{item.judul}'.")
        return True

    def kembalikan_item(self, item_id: str, member: Member, hari_terlambat: int = 0) -> bool:
        """Memproses pengembalian item beserta perhitungan denda."""
        item = self.cari_by_id(item_id)
        if item is None or not item.kembalikan():
            print(f"  [GAGAL] Pengembalian '{item_id}' tidak valid.")
            return False
        member.hapus_pinjaman(item)
        denda = item.hitung_denda(hari_terlambat)  # polymorphism
        print(f"  [OK] '{item.judul}' dikembalikan. Denda: Rp {denda:,.0f}")
        return True

    @property
    def jumlah_item(self) -> int:
        return len(self.__koleksi)
