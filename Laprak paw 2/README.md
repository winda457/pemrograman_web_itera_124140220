# Ruang Studi

Ruang Studi adalah dashboard personal untuk membantu mahasiswa mencatat dan mengatur tugas kuliah. Aplikasi berjalan langsung di browser tanpa instalasi atau akun.

## Fitur

- Tambah, edit, hapus, dan tandai tugas sebagai selesai.
- Catat mata kuliah, tenggat, dan prioritas setiap tugas.
- Cari tugas, filter berdasarkan status, serta lihat ringkasan progres.
- Simpan data tugas di `localStorage` agar tetap ada saat halaman dibuka kembali di browser yang sama.
- Tampilkan kutipan penyemangat dari DummyJSON; kutipan lokal digunakan sebagai fallback saat offline.
- Tata letak responsif untuk layar desktop dan ponsel.

## Menjalankan

Buka `index.html` di browser. Koneksi internet hanya diperlukan untuk memuat font dan kutipan harian; fitur pencatatan tetap dapat digunakan saat offline. Data disimpan pada browser dan perangkat yang sedang digunakan.

## Screenshot

![Screenshot dashboard Ruang Studi](./screenshot.png)

## Implementasi ES6+

Nomor baris di bawah merujuk pada `app.js`.

| Fitur | Implementasi | Baris |
| --- | --- | --- |
| `const` dan `let` | Konstanta konfigurasi serta label tenggat yang berubah sesuai tanggal | 1–3, 9–12, 197–200 |
| Arrow functions | Fungsi utilitas, callback event, dan pengolahan daftar tugas | 5–12, 55–71, 126–136 |
| Template literals | Label tanggal, pesan dinamis, dan rendering kartu tugas | 10–12, 157–158, 173–188 |
| Async/await | Mengambil kutipan dari API dengan penanganan kegagalan | 209–222 |
| Classes | `TaskItem` untuk model tugas dan `DashboardApp` untuk logika aplikasi | 15–25, 27–242 |
| Destructuring dan spread | Mengurai data form dan memperbarui tugas secara immutable | 93–94, 103–104 |
| `localStorage` | Memuat serta menyimpan data tugas | 42–54, 225–233 |