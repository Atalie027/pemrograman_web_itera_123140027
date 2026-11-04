"""Program utama: menggunakan modul math_operations."""

# Cara impor 1: seluruh modul (dengan prefix)
import math_operations

# Cara impor 2: fungsi/konstanta spesifik
from math_operations import (
    PI,
    luas_lingkaran,
    keliling_lingkaran,
    celsius_ke_fahrenheit,
    celsius_ke_kelvin,
)


def tampilkan_geometri() -> None:
    """Menguji fungsi geometri dengan beberapa nilai."""
    print("=" * 50)
    print("GEOMETRI")
    print("=" * 50)
    print(f"Konstanta PI = {PI}\n")

    for sisi in (4, 7.5):
        print(f"Persegi (sisi={sisi})")
        print(f"  Luas    : {math_operations.luas_persegi(sisi):.2f}")
        print(f"  Keliling: {math_operations.keliling_persegi(sisi):.2f}")

    for p, l in ((10, 5), (8.5, 3.2)):
        print(f"Persegi panjang (p={p}, l={l})")
        print(f"  Luas    : {math_operations.luas_persegi_panjang(p, l):.2f}")
        print(f"  Keliling: {math_operations.keliling_persegi_panjang(p, l):.2f}")

    for r in (7, 10.5):
        print(f"Lingkaran (r={r})")
        print(f"  Luas    : {luas_lingkaran(r):.2f}")
        print(f"  Keliling: {keliling_lingkaran(r):.2f}")


def tampilkan_suhu() -> None:
    """Menguji fungsi konversi suhu dengan beberapa nilai."""
    print("\n" + "=" * 50)
    print("KONVERSI SUHU")
    print("=" * 50)
    print(f"{'Celsius':>10}{'Fahrenheit':>14}{'Kelvin':>12}")
    for c in (-40, 0, 25, 37, 100):
        print(f"{c:>10.2f}{celsius_ke_fahrenheit(c):>14.2f}"
              f"{celsius_ke_kelvin(c):>12.2f}")


def main() -> None:
    """Menjalankan seluruh pengujian."""
    tampilkan_geometri()
    tampilkan_suhu()


if __name__ == "__main__":
    main()
