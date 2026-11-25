
PI = 3.14159


# Menghitung luas dan keliling persegi
def luas_persegi(sisi):
    """Menghitung luas persegi. Mengembalikan hasil luas."""
    return sisi * sisi


def keliling_persegi(sisi):
    """Menghitung keliling persegi. Mengembalikan hasil keliling."""
    return 4 * sisi


# Menghitung luas dan keliling persegi panjang
def luas_persegi_panjang(panjang, lebar):
    """Menghitung luas persegi panjang."""
    return panjang * lebar


def keliling_persegi_panjang(panjang, lebar):
    """Menghitung keliling persegi panjang."""
    return 2 * (panjang + lebar)


# Menghitung luas dan keliling lingkaran
def luas_lingkaran(r):
    """Menghitung luas lingkaran berdasarkan jari-jari."""
    return PI * r * r


def keliling_lingkaran(r):
    """Menghitung keliling lingkaran berdasarkan jari-jari."""
    return 2 * PI * r


# Konversi suhu
def celsius_ke_fahrenheit(celsius):
    """Mengubah suhu Celsius menjadi Fahrenheit."""
    return (celsius * 9 / 5) + 32


def celsius_ke_kelvin(celsius):
    """Mengubah suhu Celsius menjadi Kelvin."""
    return celsius + 273.15
