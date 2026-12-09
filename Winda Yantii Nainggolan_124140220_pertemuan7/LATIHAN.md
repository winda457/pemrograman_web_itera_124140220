# Latihan Pertemuan 7 (Opsional - Pendalaman)

Kerjakan setelah tugas utama berjalan. Latihan ini TIDAK wajib dikumpulkan,
tetapi melatih hal yang sama dengan penilaian (migrasi, validasi, service layer, pengujian).

## Latihan 1 - Ikuti Studi Kasus Modul (ProductsAPI)
Ikuti Langkah 1-8 pada modul secara berurutan di folder terpisah (mis. `latihan_products_api/`).
Tujuannya memahami alurnya dari nol dengan `cookiecutter`. Proyek BooksAPI pada tugas memakai pola
yang sama persis (models -> migrasi -> schemas -> services -> views -> test).

## Latihan 2 - Migrasi Kedua dengan Alembic (autogenerate)
1. Tambahkan kolom baru pada `books_api/models/book.py`:
   `publisher = Column(String(100), nullable=True)`
2. Buat migrasi otomatis: `alembic -c development.ini revision --autogenerate -m "Add publisher to books"`
3. Buka file di `alembic/versions/`, pastikan ada `op.add_column('books', ...)` di `upgrade()` dan
   `op.drop_column` di `downgrade()`.
4. Terapkan: `alembic -c development.ini upgrade head`, cek dengan `psql ... -c "\d books"`.
5. Uji rollback: `alembic -c development.ini downgrade -1`, lalu `upgrade head` lagi.
6. Tambahkan `publisher` di `schemas/book.py` (BookSchema dan BookUpdateSchema) agar bisa dikirim lewat API.

## Latihan 3 - Endpoint Baru: Buku Stok Menipis
Buat `GET /api/v1/books/low-stock?threshold=5` yang mengembalikan buku aktif dengan `stock <= threshold`.
Petunjuk: tambah route (daftarkan SEBELUM `api_v1.book` atau gunakan pola `\d+` yang sudah ada),
method `get_low_stock` di `BookService`, dan view baru di `views/book.py`.

## Latihan 4 - Validasi Tambahan
Tambahkan validator pada `BookSchema`: `isbn` hanya boleh berisi angka (gunakan `validate.Regexp(r'^\d+$')`),
lalu buat test yang memastikan ISBN `ABC1234567` ditolak dengan 400.

## Latihan 5 - Tambah Test
Tulis test untuk: (a) PUT buku dengan `price` negatif -> 400, (b) GET `/api/v1/books?search=` yang
tidak cocok -> list kosong, (c) menghapus buku lalu menghapus kategorinya -> sekarang 204.

## Latihan 6 - Pagination
Tambahkan `?page=1&per_page=10` pada `GET /api/v1/books` (gunakan `.limit()` dan `.offset()` di service).
