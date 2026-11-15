# Praktikum Pemrograman Web - Pertemuan 5: OOP Python

## Identitas Mahasiswa
- **Nama Lengkap** : Atalie Salsabila
- **NIM**          : 123140027
- **Kelas Praktikum** : RA

## Deskripsi Program
Sistem Manajemen Perpustakaan Sederhana berbasis OOP Python.

**Alur program** (`main.py`):
1. Membuat objek `Library` lalu menambahkan beberapa `Book` dan `Magazine` (ID duplikat ditolak).
2. Menampilkan katalog item yang tersedia.
3. Mencari item berdasarkan ID dan judul.
4. Mendemonstrasikan status ketersediaan lewat peminjaman oleh `Member`, lalu pengembalian beserta denda.
5. Membuktikan enforcement abstract class dan encapsulation.

### Penerapan 4 Pilar OOP
| Pilar | Penerapan |
|---|---|
| **Class** | `LibraryItem`, `Book`, `Magazine`, `Member`, `Library` memodelkan entitas perpustakaan. |
| **Inheritance** | `Book` dan `Magazine` mewarisi `LibraryItem` dan memanfaatkan `pinjam()`, `kembalikan()`, `__str__()` secara bersama. |
| **Encapsulation** | Atribut private `__item_id`, `__is_dipinjam`, `__tahun_terbit`, `__koleksi`, `__daftar_pinjaman`; atribut protected `_judul`, `_penulis`, dll. `@property` dipakai untuk `item_id` & `is_dipinjam` (read-only) dan `tahun_terbit` (getter + setter dengan validasi). |
| **Polymorphism** | `get_detail()` dan `hitung_denda()` (abstract) dioverride berbeda oleh `Book` (Rp 1.000/hari) dan `Magazine` (Rp 500/hari). `Library` memanggilnya tanpa peduli jenis itemnya. |

`LibraryItem` adalah **Abstract Base Class** (`abc.ABC`) dengan abstract method `get_detail()` dan `hitung_denda()`, sehingga tidak dapat diinstansiasi langsung.

## Struktur Berkas
```
tugas_perpustakaan/
├── library_item.py   # LibraryItem (ABC), Book, Magazine
├── member.py         # Member
├── library.py        # Library
└── main.py           # Skrip pengujian
```

## Cara Menjalankan
```bash
cd tugas_perpustakaan
python main.py
```

## Screenshot Output

### 1. Penambahan Item dan Katalog
<img width="994" height="318" alt="image" src="https://github.com/user-attachments/assets/2f491dc0-b42b-4848-9469-b2a4dabf5d5b" />

### 2. Pencarian dan Status Ketersediaan
<img width="641" height="306" alt="image" src="https://github.com/user-attachments/assets/2fe0f36a-c4c4-4122-b679-5dd5e2612f93" />

### 3. Pengembalian, Denda, dan Enforcement
<img width="1023" height="334" alt="image" src="https://github.com/user-attachments/assets/863fd5af-2c80-4c4d-8f36-3a3010e43360" />
