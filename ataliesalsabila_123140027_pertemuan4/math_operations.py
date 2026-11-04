"""Modul operasi matematika: geometri dan konversi suhu."""

PI = 3.14159


def luas_persegi(sisi: float) -> float:
    """Luas persegi.

    Parameter: sisi (float) - panjang sisi.
    Mengembalikan: float - luas = sisi * sisi.
    """
    return sisi * sisi


def keliling_persegi(sisi: float) -> float:
    """Keliling persegi.

    Parameter: sisi (float) - panjang sisi.
    Mengembalikan: float - keliling = 4 * sisi.
    """
    return 4 * sisi


def luas_persegi_panjang(panjang: float, lebar: float) -> float:
    """Luas persegi panjang.

    Parameter: panjang (float), lebar (float).
    Mengembalikan: float - luas = panjang * lebar.
    """
    return panjang * lebar


def keliling_persegi_panjang(panjang: float, lebar: float) -> float:
    """Keliling persegi panjang.

    Parameter: panjang (float), lebar (float).
    Mengembalikan: float - keliling = 2 * (panjang + lebar).
    """
    return 2 * (panjang + lebar)


def luas_lingkaran(jari_jari: float) -> float:
    """Luas lingkaran.

    Parameter: jari_jari (float).
    Mengembalikan: float - luas = PI * r^2.
    """
    return PI * jari_jari ** 2


def keliling_lingkaran(jari_jari: float) -> float:
    """Keliling lingkaran.

    Parameter: jari_jari (float).
    Mengembalikan: float - keliling = 2 * PI * r.
    """
    return 2 * PI * jari_jari


def celsius_ke_fahrenheit(celsius: float) -> float:
    """Konversi Celsius ke Fahrenheit.

    Parameter: celsius (float).
    Mengembalikan: float - F = C * 9/5 + 32.
    """
    return celsius * 9 / 5 + 32


def celsius_ke_kelvin(celsius: float) -> float:
    """Konversi Celsius ke Kelvin.

    Parameter: celsius (float).
    Mengembalikan: float - K = C + 273.15.
    """
    return celsius + 273.15
