# Praktikum PAW Pertemuan 6: Pyramid Framework

## Identitas
- **Nama Lengkap**: Winda Yanti Nainggolan
- **NIM**: 124140220
- **Kelas Praktikum**: RA

## Deskripsi
RESTful API untuk mengelola data Mahasiswa dan Matakuliah menggunakan Pyramid, SQLAlchemy, Alembic, dan PostgreSQL. Setiap modul mendukung operasi tambah, lihat semua, lihat detail, ubah, dan hapus dengan respons JSON.

## Instalasi

### 1. Virtual environment
```bash
python -m venv venv

# Windows (CMD)
venv\Scripts\activate.bat
# Windows (PowerShell)
venv\Scripts\Activate.ps1
# Linux / macOS
source venv/bin/activate

pip install -e .
```

### 2. Database PostgreSQL
Masuk dengan `psql -U postgres`, lalu jalankan:
```sql
CREATE DATABASE pyramid_mahasiswa;
CREATE USER pyramid_user WITH ENCRYPTED PASSWORD 'pyramid_pass';
GRANT ALL PRIVILEGES ON DATABASE pyramid_mahasiswa TO pyramid_user;
\c pyramid_mahasiswa
GRANT ALL ON SCHEMA public TO pyramid_user;
\q
```

### 3. Migrasi dan data awal
```bash
alembic -c development.ini upgrade head
python -m pyramid_mahasiswa.scripts.initialize_db development.ini
```

### 4. Menjalankan server
```bash
pserve development.ini --reload
```
Server berjalan di `http://localhost:6543`.

## Endpoint

| Method | URL | Fungsi |
|---|---|---|
| GET | `/api/mahasiswa` | Daftar mahasiswa |
| GET | `/api/mahasiswa/{id}` | Detail mahasiswa |
| POST | `/api/mahasiswa` | Tambah mahasiswa |
| PUT | `/api/mahasiswa/{id}` | Ubah mahasiswa |
| DELETE | `/api/mahasiswa/{id}` | Hapus mahasiswa |
| GET | `/api/matakuliah` | Daftar matakuliah |
| GET | `/api/matakuliah/{id}` | Detail matakuliah |
| POST | `/api/matakuliah` | Tambah matakuliah |
| PUT | `/api/matakuliah/{id}` | Ubah matakuliah |
| DELETE | `/api/matakuliah/{id}` | Hapus matakuliah |

Status code: `200` berhasil, `400` input tidak valid, `404` data tidak ditemukan.

## Pengujian

Perintah berikut untuk Git Bash, Linux, atau macOS. Di Postman, gunakan method dan URL yang sama, dan untuk POST/PUT pilih Body > raw > JSON.

### Mahasiswa

#### Daftar mahasiswa
```bash
curl -i -X GET http://localhost:6543/api/mahasiswa
```
![Daftar mahasiswa](screenshots/mhs_01_list.png)

#### Detail mahasiswa
```bash
curl -i -X GET http://localhost:6543/api/mahasiswa/1
```
![Detail mahasiswa](screenshots/mhs_02_detail.png)

#### Tambah mahasiswa
```bash
curl -i -X POST http://localhost:6543/api/mahasiswa \
  -H "Content-Type: application/json" \
  -d '{"nim":"67890","nama":"Ahmad Fadli","jurusan":"Teknik Elektro","tanggal_lahir":"2001-11-05","alamat":"Jl. Mawar No. 10, Surabaya"}'
```
![Tambah mahasiswa](screenshots/mhs_03_tambah.png)

#### Ubah mahasiswa
```bash
curl -i -X PUT http://localhost:6543/api/mahasiswa/1 \
  -H "Content-Type: application/json" \
  -d '{"jurusan":"Informatika Medis"}'
```
![Ubah mahasiswa](screenshots/mhs_04_ubah.png)

#### Hapus mahasiswa (ganti 3 dengan ID hasil tambah)
```bash
curl -i -X DELETE http://localhost:6543/api/mahasiswa/3
```
![Hapus mahasiswa (ganti 3 dengan ID hasil tambah)](screenshots/mhs_05_hapus.png)

### Matakuliah

#### Daftar matakuliah
```bash
curl -i -X GET http://localhost:6543/api/matakuliah
```
![Daftar matakuliah](screenshots/mk_01_list.png)

#### Detail matakuliah
```bash
curl -i -X GET http://localhost:6543/api/matakuliah/1
```
![Detail matakuliah](screenshots/mk_02_detail.png)

#### Tambah matakuliah
```bash
curl -i -X POST http://localhost:6543/api/matakuliah \
  -H "Content-Type: application/json" \
  -d '{"kode_mk":"IF3150","nama_mk":"Jaringan Komputer","sks":3,"semester":5}'
```
![Tambah matakuliah](screenshots/mk_03_tambah.png)

#### Ubah matakuliah
```bash
curl -i -X PUT http://localhost:6543/api/matakuliah/1 \
  -H "Content-Type: application/json" \
  -d '{"nama_mk":"Pemrograman Web Lanjut","sks":4}'
```
![Ubah matakuliah](screenshots/mk_04_ubah.png)

#### Hapus matakuliah (ganti 4 dengan ID hasil tambah)
```bash
curl -i -X DELETE http://localhost:6543/api/matakuliah/4
```
![Hapus matakuliah (ganti 4 dengan ID hasil tambah)](screenshots/mk_05_hapus.png)

#### 400: field tidak lengkap
```bash
curl -i -X POST http://localhost:6543/api/matakuliah \
  -H "Content-Type: application/json" \
  -d '{"nama_mk":"Tanpa Kode"}'
```
![400: field tidak lengkap](screenshots/mk_06_error_400.png)

#### 400: sks negatif
```bash
curl -i -X POST http://localhost:6543/api/matakuliah \
  -H "Content-Type: application/json" \
  -d '{"kode_mk":"IF9999","nama_mk":"Uji","sks":-1,"semester":3}'
```
![400: sks negatif](screenshots/mk_07_error_sks.png)

#### 404: data tidak ditemukan
```bash
curl -i -X GET http://localhost:6543/api/matakuliah/999
```
![404: data tidak ditemukan](screenshots/mk_08_error_404.png)
