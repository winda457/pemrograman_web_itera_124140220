
# Input data (dalam kg dan meter)
berat = float(input("Masukkan berat badan (kg)  : "))
tinggi = float(input("Masukkan tinggi badan (m)  : "))

# Hitung BMI
bmi = berat / (tinggi * tinggi)

# Tentukan kategori dengan if-elif-else
if bmi < 18.5:
    kategori = "Berat badan kurang"
elif bmi < 25:
    kategori = "Berat badan normal"
elif bmi < 30:
    kategori = "Berat badan berlebih"
else:
    kategori = "Obesitas"

# Cetak hasil
print("\n=== HASIL PERHITUNGAN BMI ===")
print(f"Berat badan : {berat:.1f} kg")
print(f"Tinggi badan: {tinggi:.2f} m")
print(f"Nilai BMI   : {bmi:.2f}")
print(f"Kategori    : {kategori}")
