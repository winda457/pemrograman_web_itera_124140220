
# Mengimpor modul
import math_operations

# Mengimpor fungsi dari modul
from math_operations import (
    luas_persegi,
    keliling_persegi,
    luas_persegi_panjang,
    keliling_persegi_panjang,
    luas_lingkaran,
    keliling_lingkaran,
    celsius_ke_fahrenheit,
    celsius_ke_kelvin
)

print("=== PROGRAM MATEMATIKA ===")

# Persegi
sisi = 5

print("\n--- Persegi ---")
print("Sisi:", sisi)
print("Luas:", luas_persegi(sisi))
print("Keliling:", keliling_persegi(sisi))

# Persegi panjang
panjang = 10
lebar = 4

print("\n--- Persegi Panjang ---")
print("Panjang:", panjang)
print("Lebar:", lebar)
print("Luas:", luas_persegi_panjang(panjang, lebar))
print("Keliling:", keliling_persegi_panjang(panjang, lebar))

# Lingkaran
r = 7

print("\n--- Lingkaran ---")
print("Jari-jari:", r)
print("Nilai PI:", math_operations.PI)
print("Luas:", luas_lingkaran(r))
print("Keliling:", keliling_lingkaran(r))

# Konversi suhu
suhu = 30

print("\n--- Konversi Suhu ---")
print("Celsius:", suhu)
print("Fahrenheit:", celsius_ke_fahrenheit(suhu))
print("Kelvin:", celsius_ke_kelvin(suhu))

print("\nProgram selesai.")
