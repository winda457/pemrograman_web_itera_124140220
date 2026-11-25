
mahasiswa = [
    {"nama": "Andini", "nim": "124140189", "nilai_uts": 85,
     "nilai_uas": 90, "nilai_tugas": 88},

    {"nama": "Budi", "nim": "231002", "nilai_uts": 70,
     "nilai_uas": 75, "nilai_tugas": 80},

    {"nama": "Pray", "nim": "124140184", "nilai_uts": 95,
     "nilai_uas": 92, "nilai_tugas": 90},

    {"nama": "Dewi", "nim": "12414001", "nilai_uts": 60,
     "nilai_uas": 65, "nilai_tugas": 70},

    {"nama": "Baim", "nim": "12140031", "nilai_uts": 45,
     "nilai_uas": 50, "nilai_tugas": 55}
]

# Menghitung nilai akhir dan menentukan grade
for mhs in mahasiswa:
    nilai = (
        0.3 * mhs["nilai_uts"]
        + 0.4 * mhs["nilai_uas"]
        + 0.3 * mhs["nilai_tugas"]
    )

    mhs["nilai_akhir"] = nilai

    if nilai >= 80:
        mhs["grade"] = "A"
    elif nilai >= 70:
        mhs["grade"] = "B"
    elif nilai >= 60:
        mhs["grade"] = "C"
    elif nilai >= 50:
        mhs["grade"] = "D"
    else:
        mhs["grade"] = "E"

# Menampilkan data mahasiswa
print("\n=== DATA NILAI MAHASISWA ===")
print("-" * 75)
print(f"{'Nama':<12} {'NIM':<12} {'UTS':<8} {'UAS':<8} "
      f"{'Tugas':<8} {'Nilai Akhir':<13} {'Grade'}")
print("-" * 75)

for mhs in mahasiswa:
    print(
        f"{mhs['nama']:<12} "
        f"{mhs['nim']:<12} "
        f"{mhs['nilai_uts']:<8} "
        f"{mhs['nilai_uas']:<8} "
        f"{mhs['nilai_tugas']:<8} "
        f"{mhs['nilai_akhir']:<13.2f} "
        f"{mhs['grade']}"
    )

# Mencari nilai tertinggi dan terendah
tertinggi = max(mahasiswa, key=lambda x: x["nilai_akhir"])
terendah = min(mahasiswa, key=lambda x: x["nilai_akhir"])

print("\n=== NILAI TERTINGGI ===")
print(f"Nama: {tertinggi['nama']}")
print(f"Nilai: {tertinggi['nilai_akhir']:.2f}")

print("\n=== NILAI TERENDAH ===")
print(f"Nama: {terendah['nama']}")
print(f"Nilai: {terendah['nilai_akhir']:.2f}")
