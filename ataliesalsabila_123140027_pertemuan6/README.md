<img width="1366" height="768" alt="Screenshot (1959)" src="https://github.com/user-attachments/assets/7b865d1d-76f7-4fcf-9dbd-23d06b1e09e5" />
# Praktikum Pemrograman Web - Pertemuan 6: RESTful API Pyramid (Mahasiswa & Matakuliah)

## Identitas Mahasiswa
- **Nama Lengkap**    : Atalie Salsabila
- **NIM**             : 123140027
- **Kelas Praktikum** : RA 

## Deskripsi
Aplikasi RESTful API berbasis Pyramid dengan database PostgreSQL. Terdapat dua
modul: **Mahasiswa** (praktikum) dan **Matakuliah** (tugas). Aplikasi memakai
model ORM SQLAlchemy, migrasi Alembic, routing URL Dispatch, dan view CRUD
yang mengembalikan JSON.

## Struktur Proyek (berkas yang ditambah/diubah)
```
pyramid_mahasiswa/
├── alembic/versions/
│   ├── 2026MMDD_xxxx.py   # revisi: create mahasiswa table
│   └── 2026MMDD_yyyy.py   # revisi: create matakuliah table
├── models/
│   ├── mahasiswa.py       # model Mahasiswa
│   ├── matakuliah.py      # model Matakuliah
│   └── __init__.py        # registrasi model
├── views/
│   ├── mahasiswa.py       # view CRUD Mahasiswa
│   └── matakuliah.py      # view CRUD Matakuliah
├── routes.py              # 10 route (5 mahasiswa + 5 matakuliah)
└── scripts/initialize_db.py  # seeding data awal
```

## Petunjuk Instalasi & Eksekusi
```powershell
# 1. Buat & aktifkan virtual environment
python -m venv venv
venv\Scripts\Activate.ps1

# 2. Pasang dependensi dan proyek
python -m pip install --upgrade pip setuptools
pip install -e .
pip install psycopg2-binary

# 3. Siapkan database PostgreSQL (lewat psql / pgAdmin)
#    CREATE DATABASE pyramid_mahasiswa;
#    CREATE USER pyramid_user WITH ENCRYPTED PASSWORD 'pyramid_pass';
#    GRANT ALL PRIVILEGES ON DATABASE pyramid_mahasiswa TO pyramid_user;
#    \c pyramid_mahasiswa
#    GRANT ALL ON SCHEMA public TO pyramid_user;
#    Lalu atur sqlalchemy.url di development.ini:
#    postgresql://pyramid_user:pyramid_pass@localhost:5432/pyramid_mahasiswa

# 4. Migrasi database
alembic -c development.ini upgrade head

# 5. Seeding data awal
python -m pyramid_mahasiswa.scripts.initialize_db development.ini

# 6. Jalankan server (http://localhost:6543)
pserve development.ini --reload
```

## Endpoint API
### Mahasiswa
| Method | URL | Fungsi | Status |
|---|---|---|---|
| GET | `/api/mahasiswa` | Daftar seluruh mahasiswa | 200 |
| GET | `/api/mahasiswa/{id}` | Detail mahasiswa | 200 / 404 |
| POST | `/api/mahasiswa` | Tambah mahasiswa | 200 / 400 |
| PUT | `/api/mahasiswa/{id}` | Perbarui mahasiswa | 200 / 400 / 404 |
| DELETE | `/api/mahasiswa/{id}` | Hapus mahasiswa | 200 / 404 |

### Matakuliah
| Method | URL | Fungsi | Status |
|---|---|---|---|
| GET | `/api/matakuliah` | Daftar seluruh matakuliah | 200 |
| GET | `/api/matakuliah/{id}` | Detail matakuliah | 200 / 404 |
| POST | `/api/matakuliah` | Tambah matakuliah | 200 / 400 |
| PUT | `/api/matakuliah/{id}` | Perbarui matakuliah | 200 / 400 / 404 |
| DELETE | `/api/matakuliah/{id}` | Hapus matakuliah | 200 / 404 |

Validasi: `kode_mk`, `nama_mk`, `sks`, `semester` wajib diisi; `sks` dan
`semester` harus bilangan bulat lebih dari 0; `kode_mk` tidak boleh duplikat.

## Pengujian dengan cURL
```bash
# --- Mahasiswa ---
curl http://localhost:6543/api/mahasiswa
curl http://localhost:6543/api/mahasiswa/1
curl -X POST http://localhost:6543/api/mahasiswa -H "Content-Type: application/json" -d "{\"nim\":\"11111\",\"nama\":\"Andi\",\"jurusan\":\"Teknik Informatika\",\"tanggal_lahir\":\"2002-01-01\"}"
curl -X PUT http://localhost:6543/api/mahasiswa/1 -H "Content-Type: application/json" -d "{\"alamat\":\"Bandar Lampung\"}"
curl -X DELETE http://localhost:6543/api/mahasiswa/3

# --- Matakuliah ---
curl http://localhost:6543/api/matakuliah
curl http://localhost:6543/api/matakuliah/1
curl -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" -d "{\"kode_mk\":\"IF3250\",\"nama_mk\":\"Jaringan Komputer\",\"sks\":3,\"semester\":5}"
curl -X PUT http://localhost:6543/api/matakuliah/1 -H "Content-Type: application/json" -d "{\"sks\":4}"
curl -X DELETE http://localhost:6543/api/matakuliah/4
curl http://localhost:6543/api/matakuliah/999
curl -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" -d "{\"kode_mk\":\"IF9999\"}"
curl -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" -d "{\"kode_mk\":\"IF9999\",\"nama_mk\":\"Uji\",\"sks\":0,\"semester\":3}"
```

## Screenshot Pengujian
> Tambahkan tangkapan layar hasil pengujian di sini.

### 1. Migrasi Alembic dan Seeding
<img width="1366" height="768" alt="Screenshot (1959)" src="https://github.com/user-attachments/assets/47a04e97-37cf-4202-9436-1a18533f42b5" />

### 2. Mahasiswa: GET, POST, PUT, DELETE
<img width="1366" height="768" alt="Screenshot (1960)" src="https://github.com/user-attachments/assets/308331cf-21a9-49b4-825b-83a7cfb238cb" />

### 3. Matakuliah: GET (daftar dan detail)
<img width="1366" height="768" alt="Screenshot (1961)" src="https://github.com/user-attachments/assets/e8a4c7b8-0a78-4d39-ba65-1cd64242a792" />

### 4. Matakuliah: POST (berhasil dan 400)
<img width="1366" height="768" alt="Screenshot (1962)" src="https://github.com/user-attachments/assets/5db91589-a800-45c7-8f35-627c58c9ec1f" />

### 5. Matakuliah: PUT
<img width="1366" height="768" alt="Screenshot (1963)" src="https://github.com/user-attachments/assets/5fe1872e-338b-409b-b275-d6554d4d776c" />


