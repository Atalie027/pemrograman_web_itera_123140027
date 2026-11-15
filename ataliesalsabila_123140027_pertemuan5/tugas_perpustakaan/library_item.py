# ==============================================================================
# Berkas: library_item.py
# Deskripsi: Abstract class LibraryItem beserta subclass Book dan Magazine
# ==============================================================================
from abc import ABC, abstractmethod


class LibraryItem(ABC):
    """
    Abstract Base Class untuk semua item perpustakaan.

    Class ini tidak dapat diinstansiasi langsung. Setiap subclass WAJIB
    mengimplementasikan get_detail() dan hitung_denda().

    Encapsulation:
        - _judul        : protected (boleh diakses subclass)
        - __item_id     : private (tidak boleh diubah dari luar)
        - __is_dipinjam : private (hanya diubah lewat pinjam()/kembalikan())
    """

    def __init__(self, item_id: str, judul: str, tahun_terbit: int):
        self.__item_id = item_id          # private: ID bersifat permanen
        self._judul = judul               # protected
        self.__tahun_terbit = None        # private, diatur via setter (validasi)
        self.tahun_terbit = tahun_terbit  # memanggil setter property
        self.__is_dipinjam = False        # private: status peminjaman

    # ---------------------------- PROPERTY ----------------------------
    @property
    def item_id(self) -> str:
        """Read-only: ID item tidak dapat diubah setelah dibuat."""
        return self.__item_id

    @property
    def judul(self) -> str:
        """Getter judul item."""
        return self._judul

    @property
    def tahun_terbit(self) -> int:
        """Getter tahun terbit."""
        return self.__tahun_terbit

    @tahun_terbit.setter
    def tahun_terbit(self, nilai: int):
        """Setter dengan validasi: tahun harus bilangan bulat 1000-2100."""
        if not isinstance(nilai, int) or not (1000 <= nilai <= 2100):
            raise ValueError("Tahun terbit tidak valid (harus 1000-2100)!")
        self.__tahun_terbit = nilai

    @property
    def is_dipinjam(self) -> bool:
        """Read-only: True jika item sedang dipinjam."""
        return self.__is_dipinjam

    # ------------------------- CONCRETE METHODS -------------------------
    def pinjam(self) -> bool:
        """Meminjam item. Mengembalikan False jika sedang dipinjam."""
        if self.__is_dipinjam:
            return False
        self.__is_dipinjam = True
        return True

    def kembalikan(self) -> bool:
        """Mengembalikan item. Mengembalikan False jika memang tidak dipinjam."""
        if not self.__is_dipinjam:
            return False
        self.__is_dipinjam = False
        return True

    def __str__(self) -> str:
        status = "Dipinjam" if self.__is_dipinjam else "Tersedia"
        return f"[{self.__item_id}] {self._judul} ({self.__tahun_terbit}) - {status}"

    # ------------------------- ABSTRACT METHODS -------------------------
    @abstractmethod
    def get_detail(self) -> str:
        """Mengembalikan detail lengkap item (berbeda untuk tiap jenis)."""
        pass

    @abstractmethod
    def hitung_denda(self, hari_terlambat: int) -> float:
        """Menghitung denda keterlambatan (tarif berbeda untuk tiap jenis)."""
        pass


class Book(LibraryItem):
    """Buku: memiliki penulis & jumlah halaman. Denda Rp 1.000/hari."""

    DENDA_PER_HARI = 1000

    def __init__(self, item_id: str, judul: str, tahun_terbit: int,
                 penulis: str, jumlah_halaman: int):
        super().__init__(item_id, judul, tahun_terbit)
        self._penulis = penulis                # protected
        self._jumlah_halaman = jumlah_halaman  # protected

    def get_detail(self) -> str:
        """Override: detail khusus buku."""
        return (f"BUKU      | {self}\n"
                f"           Penulis: {self._penulis} | Halaman: {self._jumlah_halaman}")

    def hitung_denda(self, hari_terlambat: int) -> float:
        """Override: denda buku Rp 1.000 per hari."""
        return max(0, hari_terlambat) * self.DENDA_PER_HARI


class Magazine(LibraryItem):
    """Majalah: memiliki edisi & penerbit. Denda Rp 500/hari."""

    DENDA_PER_HARI = 500

    def __init__(self, item_id: str, judul: str, tahun_terbit: int,
                 edisi: str, penerbit: str):
        super().__init__(item_id, judul, tahun_terbit)
        self._edisi = edisi        # protected
        self._penerbit = penerbit  # protected

    def get_detail(self) -> str:
        """Override: detail khusus majalah."""
        return (f"MAJALAH   | {self}\n"
                f"           Edisi: {self._edisi} | Penerbit: {self._penerbit}")

    def hitung_denda(self, hari_terlambat: int) -> float:
        """Override: denda majalah Rp 500 per hari."""
        return max(0, hari_terlambat) * self.DENDA_PER_HARI
