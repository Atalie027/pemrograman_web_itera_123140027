# Rak Bukuku — Aplikasi Manajemen Buku Pribadi

Tugas Praktikum Pengembangan Aplikasi Web — Pertemuan 3 (React Basics)
Teknik Informatika · ITERA

## Deskripsi Aplikasi

**Rak Bukuku** adalah aplikasi web untuk mencatat koleksi buku pribadi. Setiap buku memiliki status:

- **Dimiliki** — buku yang sudah ada di rak
- **Sedang Dibaca** — buku yang sedang dibaca
- **Ingin Dibeli** — daftar keinginan (wishlist)

Data tersimpan di `localStorage` browser sehingga tidak hilang saat halaman di-refresh.

### Fitur

- Tambah buku baru (judul, penulis, status)
- Edit dan hapus buku (hapus dengan konfirmasi)
- Filter buku berdasarkan status
- Pencarian berdasarkan judul atau nama penulis (tidak peka huruf besar/kecil)
- Validasi form: judul dan penulis wajib diisi, dengan feedback visual (border merah dan pesan error)
- Halaman statistik: total buku, jumlah dan persentase per status
- Halaman 404 untuk rute yang tidak dikenal

## Instalasi dan Cara Menjalankan

Prasyarat: Node.js LTS (v18 atau v20 ke atas) dan npm.

```bash
# 1. Masuk ke folder project
cd ataliesalsabila_123140027_pertemuan3

# 2. Pasang dependensi
npm install

# 3. Jalankan development server
npm run dev
```

Buka alamat yang tampil di terminal (biasanya `http://localhost:5173`).

Perintah lain:

| Perintah | Fungsi |
| --- | --- |
| `npm run build` | Build produksi ke folder `dist/` |
| `npm run preview` | Menjalankan hasil build secara lokal |
| `npm test` | Menjalankan seluruh unit test (sekali jalan) |
| `npm run test:watch` | Menjalankan test dalam mode watch |
| `npm run lint` | Memeriksa kualitas kode dengan oxlint |

## Screenshot Antarmuka

| Beranda (daftar buku) | Validasi form |
| --- | --- |
| ![Beranda](screenshots/03-beranda-berisi.png) | ![Validasi](screenshots/02-validasi-error.png) |

| Filter status | Halaman statistik |
| --- | --- |
| ![Filter](screenshots/04-filter-status.png) | ![Statistik](screenshots/05-statistik.png) |

Tampilan awal (belum ada buku): `screenshots/01-beranda-kosong.png`

## Fitur React yang Digunakan

| Konsep | Penerapan |
| --- | --- |
| **Functional components + Hooks** | Seluruh komponen berupa function component |
| **useState** | State form (`BookForm`), filter status, kata kunci pencarian, buku yang sedang diedit (`BookContext`) |
| **useEffect** | Menyimpan data ke `localStorage` setiap berubah (`useLocalStorage`) |
| **useMemo** | Menghitung daftar buku terfilter (`BookContext`) dan statistik (`useBookStats`) |
| **Context API** | `BookContext` menyediakan data buku dan fungsi CRUD ke seluruh aplikasi tanpa prop drilling |
| **React Router** | `BrowserRouter`, `Routes`, `Route`, `NavLink`, dan `Link` untuk rute `/`, `/stats`, dan `*` (404) |
| **Custom hooks** | `useLocalStorage` (persistensi data) dan `useBookStats` (statistik koleksi) |
| **Reusable components** | `BookForm`, `BookList` (+ `BookItem`), `BookFilter`, `Navbar` |
| **PropTypes** | Type checking pada seluruh komponen |
| **Controlled components** | Input form dan pencarian dikontrol oleh state |
| **Conditional rendering** | Pesan kosong, pesan error validasi, mode tambah vs edit |
| **Lists dan keys** | Render daftar buku dengan `key` unik |

## Struktur Folder

```
src/
├── components/
│   ├── BookForm/      (BookForm.jsx, BookForm.css, BookForm.test.jsx)
│   ├── BookList/      (BookList.jsx, BookItem.jsx, BookList.css, BookList.test.jsx)
│   ├── BookFilter/    (BookFilter.jsx, BookFilter.css, BookFilter.test.jsx)
│   └── Navbar/        (Navbar.jsx, Navbar.css)
├── pages/
│   ├── Home/          (Home.jsx, Home.css)
│   ├── Stats/         (Stats.jsx, Stats.css)
│   └── NotFound/      (NotFound.jsx, NotFound.css)
├── hooks/
│   ├── useLocalStorage.js (+ test)
│   └── useBookStats.js    (+ test)
├── context/
│   └── BookContext.jsx
├── constants/
│   └── statusOptions.js
├── App.jsx            (+ App.test.jsx: tes integrasi)
├── App.css
├── index.css          (design tokens warna ungu)
├── main.jsx
└── setupTests.js
```

## Testing

Menggunakan **Vitest** + **React Testing Library** (lingkungan `jsdom`). Total **20 test** di 6 file:

- `useLocalStorage` (3): nilai awal, membaca data tersimpan, menyimpan perubahan
- `useBookStats` (2): hitungan per status, kasus kosong tanpa NaN
- `BookForm` (3): validasi kolom kosong, submit data ter-trim, mode edit
- `BookList` (4): pesan kosong, pesan hasil filter kosong, render item, callback edit/hapus
- `BookFilter` (2): klik tab status, pengetikan pencarian dan tab aktif
- `App` integrasi (6): tambah + localStorage, pencarian, filter, edit, hapus, navigasi ke statistik

Jalankan:

```bash
npm test
```

Hasil eksekusi terakhir tersimpan di `test-report.txt` (20 dari 20 test lulus).
Untuk laporan, ambil screenshot terminal saat menjalankan `npm test` di komputer Anda.

## Teknologi

React 19, Vite, React Router, PropTypes, Vitest, React Testing Library
