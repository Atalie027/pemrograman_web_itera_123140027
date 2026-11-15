# ==============================================================================
# Berkas: member.py
# Deskripsi: Class Member (anggota perpustakaan)
# ==============================================================================
from library_item import LibraryItem


class Member:
    """
    Anggota perpustakaan yang dapat meminjam item.
    Daftar pinjaman disimpan private (__daftar_pinjaman) agar hanya
    dimodifikasi lewat method resmi.
    """

    MAKS_PINJAM = 3

    def __init__(self, member_id: str, nama: str):
        self.__member_id = member_id
        self._nama = nama
        self.__daftar_pinjaman = []  # private: list LibraryItem

    @property
    def member_id(self) -> str:
        return self.__member_id

    @property
    def nama(self) -> str:
        return self._nama

    @property
    def daftar_pinjaman(self) -> list:
        """Mengembalikan salinan list agar data asli tidak bisa diubah dari luar."""
        return list(self.__daftar_pinjaman)

    def bisa_meminjam(self) -> bool:
        """True jika belum mencapai batas maksimal pinjaman."""
        return len(self.__daftar_pinjaman) < self.MAKS_PINJAM

    def tambah_pinjaman(self, item: LibraryItem):
        """Mencatat item yang dipinjam anggota."""
        self.__daftar_pinjaman.append(item)

    def hapus_pinjaman(self, item: LibraryItem):
        """Menghapus item dari daftar pinjaman saat dikembalikan."""
        if item in self.__daftar_pinjaman:
            self.__daftar_pinjaman.remove(item)

    def __str__(self) -> str:
        return f"Member({self.__member_id}) {self._nama} - {len(self.__daftar_pinjaman)} pinjaman"
