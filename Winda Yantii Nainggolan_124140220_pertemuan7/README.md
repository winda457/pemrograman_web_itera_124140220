# BooksAPI - REST API Manajemen Buku

Tugas Praktikum Pertemuan 7 - Pengembangan Aplikasi Web (PAW)
Basis Data: SQLAlchemy, Alembic & Pyramid

## Identitas Praktikan

| Keterangan | Isi |
|---|---|
| Nama | **ISI NAMA LENGKAP** |
| NIM | **ISI NIM** |
| Kelas | **RA / RB** |
| Program Studi | Teknik Informatika - ITERA |

## Deskripsi Proyek

BooksAPI adalah backend REST API untuk mengelola data **kategori buku** dan **buku**.
Dibangun dengan Python Pyramid, SQLAlchemy ORM, PostgreSQL, Alembic (migrasi),
Marshmallow (validasi), dan pytest (pengujian).

Arsitektur berlapis: **Views** (HTTP) -> **Schemas** (validasi) -> **Services** (logika bisnis) -> **Models** (tabel).

## Relasi Model (One-to-Many)

Satu `Category` memiliki banyak `Book`; setiap `Book` wajib milik satu `Category`.

```
+------------------+          +--------------------+
|   categories     | 1      * |       books        |
+------------------+----------+--------------------+
| id (PK)          |          | id (PK)            |
| name (unique)    |          | title (index)      |
| description      |          | author             |
| is_active        |          | isbn (unique)      |
| created_at       |          | description        |
| updated_at       |          | price, stock       |
+------------------+          | is_active          |
                              | category_id (FK)   |
                              | created_at/updated |
                              +--------------------+
```

- Foreign key: `books.category_id -> categories.id`
- SQLAlchemy: `Category.books` (list) <-> `Book.category` (satu objek) memakai `relationship(back_populates=...)`
- Aturan bisnis (service/view layer):
  - Nama kategori dan ISBN buku harus unik.
  - Buku hanya dapat dibuat/dipindah ke kategori yang ada dan aktif.
  - ISBN tidak dapat diubah setelah buku dibuat.
  - Kategori **tidak dapat dihapus (409 Conflict)** selama masih memiliki buku aktif.
  - Penghapusan bersifat **soft delete** (`is_active = False`).

## Struktur Proyek

```
books_api/                  <- root proyek (sejajar development.ini)
├── development.ini / production.ini / testing.ini
├── requirements.txt, setup.py, pytest.ini
├── .env.example            <- salin menjadi .env
├── books_api/
│   ├── __init__.py         <- entry point + CORS
│   ├── routes.py
│   ├── models/             <- meta, base, category, book
│   ├── schemas/            <- Marshmallow (category, book)
│   ├── services/           <- CategoryService, BookService
│   ├── views/              <- endpoint (category, book, cors, default)
│   ├── alembic/            <- env.py + versions/ (migrasi)
│   └── scripts/initialize_db.py   <- seeding data awal
└── tests/                  <- conftest, test_models, test_categories, test_books
```

## Langkah Instalasi

Prasyarat: Python 3.10+, PostgreSQL 15/16/17 (atau Docker), Git.

### 1. Masuk ke folder proyek & buat virtual environment

```bash
cd NAMA_NIM_pertemuan7

# macOS / Linux
python3 -m venv venv
source venv/bin/activate

# Windows (PowerShell)
python -m venv venv
venv\Scripts\Activate.ps1
```

### 2. Instal dependensi

```bash
pip install --upgrade pip
pip install -e ".[testing]"
```

### 3. Siapkan database PostgreSQL

```bash
psql -U postgres -h localhost -c "CREATE DATABASE books_api_db;"
```

Atau dengan Docker:

```bash
docker run --name pg-books-api -e POSTGRES_USER=postgres -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=books_api_db -p 5432:5432 -d postgres:15
```

### 4. Konfigurasi `.env`

```bash
# macOS / Linux
cp .env.example .env
# Windows
copy .env.example .env
```

Sesuaikan `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME` dengan PostgreSQL Anda.
File `.env` **tidak** di-commit (ada di `.gitignore`).

## Migrasi Database (Alembic)

Jalankan dari root proyek (folder yang berisi `development.ini`):

```bash
# Menerapkan migrasi ke PostgreSQL (membuat tabel categories & books)
alembic -c development.ini upgrade head

# Melihat riwayat & posisi migrasi saat ini
alembic -c development.ini history
alembic -c development.ini current

# Membuat migrasi baru setelah mengubah model
alembic -c development.ini revision --autogenerate -m "pesan perubahan"

# Rollback satu langkah / kembali ke awal
alembic -c development.ini downgrade -1
alembic -c development.ini downgrade base
```

Verifikasi: `psql -U postgres -h localhost -d books_api_db -c "\dt"`
(harus tampil `alembic_version`, `categories`, `books`).

### Seeding data awal (opsional, idempoten)

```bash
python -m books_api.scripts.initialize_db
```

Menambahkan 3 kategori dan 5 buku contoh.

## Menjalankan Server

```bash
pserve development.ini
```

Server berjalan di http://localhost:6543

## Daftar Endpoint

| Method | Endpoint | Fungsi | Status sukses |
|---|---|---|---|
| GET | `/api/v1/categories` | Daftar kategori aktif | 200 |
| POST | `/api/v1/categories` | Buat kategori | 201 |
| GET | `/api/v1/categories/{id}` | Detail kategori | 200 |
| PUT | `/api/v1/categories/{id}` | Ubah kategori (parsial) | 200 |
| DELETE | `/api/v1/categories/{id}` | Soft delete (409 jika masih ada buku aktif) | 204 |
| GET | `/api/v1/categories/{id}/books` | Buku milik kategori | 200 |
| GET | `/api/v1/books` | Daftar buku aktif (`?category_id=` & `?search=`) | 200 |
| POST | `/api/v1/books` | Buat buku | 201 |
| GET | `/api/v1/books/{id}` | Detail buku + kategorinya | 200 |
| PUT | `/api/v1/books/{id}` | Ubah buku (parsial) | 200 |
| DELETE | `/api/v1/books/{id}` | Soft delete buku | 204 |

Kode error: `400` (validasi / duplikat / JSON salah), `404` (tidak ditemukan), `409` (konflik relasi).

### Contoh penggunaan (curl)

```bash
# Buat kategori
curl -X POST http://localhost:6543/api/v1/categories \
  -H "Content-Type: application/json" \
  -d '{"name": "Fiksi", "description": "Novel dan cerita"}'

# Buat buku pada kategori id 1
curl -X POST http://localhost:6543/api/v1/books \
  -H "Content-Type: application/json" \
  -d '{"title": "Laskar Pelangi", "author": "Andrea Hirata", "isbn": "9789793062792", "price": 85000, "stock": 10, "category_id": 1}'

# Ambil semua buku, filter kategori, dan cari
curl http://localhost:6543/api/v1/books
curl "http://localhost:6543/api/v1/books?category_id=1"
curl "http://localhost:6543/api/v1/books?search=python"

# Ubah buku
curl -X PUT http://localhost:6543/api/v1/books/1 \
  -H "Content-Type: application/json" -d '{"price": 90000, "stock": 15}'

# Hapus buku (soft delete)
curl -X DELETE http://localhost:6543/api/v1/books/1
```

Pengguna Windows PowerShell: gunakan `curl.exe` (bukan alias `curl`) atau Postman/Insomnia.

## Menjalankan Unit Test (pytest)

```bash
pytest -v
```

Pengujian memakai SQLite in-memory (`testing.ini`) sehingga **tidak menyentuh** database PostgreSQL development.
Total 27 test: model & relasi (3), endpoint kategori (11), endpoint buku (13), termasuk
kasus validasi, duplikat, 404, 409, filter, dan CORS.

## Frontend React (Bonus)

Tidak dikerjakan (bagian bonus bersifat opsional).

## Teknologi

Python, Pyramid, SQLAlchemy 2.x, Alembic, PostgreSQL, Marshmallow 3, pytest, WebTest.
