# 📚 Buku Saya — Aplikasi Manajemen Buku Pribadi

**Nama:** Winda Yanti Nainggolan  
**NIM:** 124140220  
**Tugas:** Pertemuan 3 — React (Vite)

## Deskripsi Aplikasi

Aplikasi web untuk mencatat buku pribadi dengan tiga status: **Milik**, **Sedang Dibaca**, dan **Ingin Dibeli**. Pengguna dapat menambah, mengedit, menghapus, memfilter berdasarkan status, dan mencari buku berdasarkan judul atau penulis. Data tersimpan otomatis di `localStorage` sehingga tidak hilang saat halaman di-refresh. Tersedia halaman statistik untuk melihat ringkasan koleksi.

## Instalasi dan Menjalankan

Prasyarat: Node.js 18+ dan npm.

```bash
cd "Winda Nainggolan_124140220_pertemuan3"
npm install
npm run dev        # jalankan aplikasi (http://localhost:5173)
npm test           # jalankan unit test
npm run build      # build produksi
```

Dependensi yang dipasang: `react-router-dom`, `prop-types`, serta (dev) `vitest`, `@testing-library/react`, `@testing-library/jest-dom`, `@testing-library/user-event`, `jsdom`.

## Screenshot

| Beranda | Validasi form |
|---|---|
| ![Beranda](docs/01-beranda.png) | ![Validasi](docs/02-validasi-error.png) |
| **Pencarian** | **Filter status** |
| ![Pencarian](docs/03-pencarian.png) | ![Filter](docs/04-filter-status.png) |
| **Edit buku** | **Statistik** |
| ![Edit](docs/05-edit.png) | ![Statistik](docs/06-statistik.png) |

## Fitur React yang Digunakan

| Konsep | Penerapan |
|---|---|
| `useState` | State form, error validasi, buku yang sedang diedit (`BookForm`, `Home`) |
| `useEffect` | Sinkronisasi ke localStorage (`useLocalStorage`), reset form saat mode edit (`BookForm`) |
| `useMemo` / `useCallback` | Daftar buku terfilter (`BookContext`), perhitungan statistik (`useBookStats`) |
| Context API | `BookContext.jsx` menyediakan data buku, filter, pencarian, dan fungsi CRUD |
| React Router | Dua halaman: `/` (Beranda) dan `/stats` (Statistik) dengan `NavLink` |
| Custom hooks | `useLocalStorage` (persistensi data) dan `useBookStats` (statistik) |
| Komponen reusable | `BookForm`, `BookList`/`BookItem`, `BookFilter`, `Navbar`, `StatCard` |
| PropTypes | Dipasang pada seluruh komponen yang menerima props |
| Error handling | Judul dan penulis wajib diisi; input memerah + pesan error; error hilang saat mengetik |

## Struktur Folder

```
src/
├── components/
│   ├── BookForm/      (BookForm.jsx, BookForm.css)
│   ├── BookList/      (BookList.jsx, BookList.css)
│   ├── BookFilter/    (BookFilter.jsx, BookFilter.css)
│   └── Navbar/
├── pages/
│   ├── Home/
│   └── Stats/
├── hooks/             (useLocalStorage.js, useBookStats.js)
├── context/           (BookContext.jsx)
├── test/              (unit test + setup)
├── constants.js
└── App.jsx
```

## Laporan Testing

Total **14 test** (4 file pengujian: form, list, hooks, integrasi aplikasi) menggunakan Vitest + React Testing Library — semuanya lulus.

![Hasil test](docs/07-hasil-test.png)

Cakupan: validasi form kosong, submit data valid, render daftar & pesan kosong, tombol edit/hapus, `useLocalStorage`, `useBookStats`, serta alur tambah, cari, filter, edit, dan hapus buku pada `App`.
