"""
euclid.py
=========

Algoritma Euclid diperluas (extended Euclidean algorithm) dan invers modulo.

Isi modul:
    egcd_langkah(a, b) -> (fpb, x, y, langkah)   versi lengkap, dengan tabel langkah
    egcd(a, b)         -> (fpb, x, y)            versi ringkas
    invers_mod(a, m)   -> invers a mod m di rentang 0..m-1

Pemakaian dari terminal:
    python euclid.py 17 43
"""

import argparse
import sys
from typing import List, NamedTuple, Optional, Tuple


class Langkah(NamedTuple):
    """Satu baris tabel algoritma Euclid diperluas.

    Setiap baris memenuhi invarian  r = a*x + b*y  (untuk a, b tak negatif).
    Dua baris pertama adalah baris awal, jadi q-nya kosong (None).
    """

    i: int
    q: Optional[int]
    r: int
    x: int
    y: int


class InversTidakAda(ValueError):
    """Dilempar kalau FPB(a, m) != 1, sehingga a tidak punya invers mod m."""


def egcd_langkah(a: int, b: int) -> Tuple[int, int, int, List[Langkah]]:
    """Algoritma Euclid diperluas versi iteratif, sekaligus mencatat langkahnya.

    Mengembalikan (fpb, x, y, langkah) dengan  a*x + b*y = fpb  dan fpb >= 0.

    Idenya: kita menyimpan barisan sisa r_0, r_1, r_2, ... dengan
        r_0 = a,  r_1 = b,  r_{i} = r_{i-2} - q_i * r_{i-1},  q_i = r_{i-2} // r_{i-1}
    Bersamaan dengan itu kita simpan x_i dan y_i sehingga r_i = a*x_i + b*y_i.
    Karena rumus r_i linear, x_i dan y_i ikut rumus yang sama persis:
        x_i = x_{i-2} - q_i * x_{i-1}
        y_i = y_{i-2} - q_i * y_{i-1}
    Proses berhenti saat sisa = 0. Sisa tak nol terakhir adalah FPB-nya.

    Kalau a atau b negatif, tabel dihitung untuk |a| dan |b|, lalu tanda x / y
    dibalik di akhir. Alasannya: FPB(a, b) = FPB(|a|, |b|), dan
    |a|*x = a*(-x) bila a < 0.
    """
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("a dan b harus bilangan bulat (int)")

    a_abs, b_abs = abs(a), abs(b)

    # Baris awal: r_0 = a = a*1 + b*0  dan  r_1 = b = a*0 + b*1
    langkah = [
        Langkah(0, None, a_abs, 1, 0),
        Langkah(1, None, b_abs, 0, 1),
    ]

    # Dua baris terakhir yang sedang "dipegang"
    r_lama, r_baru = a_abs, b_abs
    x_lama, x_baru = 1, 0
    y_lama, y_baru = 0, 1

    while r_baru != 0:
        q = r_lama // r_baru
        # Geser jendela: baris baru dihitung dari dua baris sebelumnya
        r_lama, r_baru = r_baru, r_lama - q * r_baru
        x_lama, x_baru = x_baru, x_lama - q * x_baru
        y_lama, y_baru = y_baru, y_lama - q * y_baru
        langkah.append(Langkah(len(langkah), q, r_baru, x_baru, y_baru))

    # Saat loop selesai, r_baru = 0, jadi FPB ada di r_lama
    fpb, x, y = r_lama, x_lama, y_lama

    # Kembalikan tanda kalau inputnya negatif
    if a < 0:
        x = -x
    if b < 0:
        y = -y

    return fpb, x, y, langkah


def egcd(a: int, b: int) -> Tuple[int, int, int]:
    """Versi ringkas: hanya (fpb, x, y) dengan a*x + b*y = fpb."""
    fpb, x, y, _ = egcd_langkah(a, b)
    return fpb, x, y


def invers_mod(a: int, m: int) -> int:
    """Invers a modulo m, yaitu bilangan t di 0..m-1 dengan a*t ≡ 1 (mod m).

    Kasus khusus:
      - m <= 1        -> ValueError (modulus harus minimal 2)
      - a negatif     -> diganti dulu dengan a mod m (misal -3 mod 7 = 4)
      - a >= m        -> juga direduksi ke a mod m
      - FPB(a, m) ≠ 1 -> InversTidakAda (termasuk a = 0 atau a kelipatan m)
    """
    if not isinstance(a, int) or not isinstance(m, int):
        raise TypeError("a dan m harus bilangan bulat (int)")
    if m <= 1:
        raise ValueError(f"modulus m harus lebih dari 1, tetapi m = {m}")

    a_red = a % m  # di Python, hasil % selalu di 0..m-1 untuk m > 0
    fpb, x, _ = egcd(a_red, m)

    if fpb != 1:
        raise InversTidakAda(
            f"{a} tidak punya invers modulo {m} karena FPB({a}, {m}) = {fpb}, bukan 1"
        )

    # a*x + m*y = 1  =>  a*x ≡ 1 (mod m). Tinggal rapikan x ke rentang 0..m-1.
    return x % m


# ---------------------------------------------------------------------------
# Bagian CLI
# ---------------------------------------------------------------------------

def format_tabel(langkah: List[Langkah]) -> str:
    """Ubah daftar Langkah jadi tabel teks yang rata kanan."""
    judul = ("i", "q", "r", "x", "y")
    baris = [
        (str(s.i), "-" if s.q is None else str(s.q), str(s.r), str(s.x), str(s.y))
        for s in langkah
    ]
    lebar = [max(len(judul[k]), *(len(b[k]) for b in baris)) for k in range(5)]

    def susun(sel):
        return " | ".join(isi.rjust(lebar[k]) for k, isi in enumerate(sel))

    garis = "-+-".join("-" * w for w in lebar)
    return "\n".join([susun(judul), garis] + [susun(b) for b in baris])


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Algoritma Euclid diperluas dan invers a modulo m."
    )
    parser.add_argument("a", type=int, help="bilangan yang dicari inversnya")
    parser.add_argument("m", type=int, help="modulus (harus > 1)")
    args = parser.parse_args(argv)
    a, m = args.a, args.m

    if m <= 1:
        parser.error(f"modulus m harus lebih dari 1, tetapi m = {m}")

    fpb, x, y, langkah = egcd_langkah(a, m)

    print(f"Algoritma Euclid diperluas untuk a = {a}, m = {m}\n")
    if a < 0:
        print(f"(a negatif, jadi tabel dihitung untuk |a| = {abs(a)}, "
              f"lalu tanda x dibalik di akhir)\n")
    print(format_tabel(langkah))
    print()
    print(f"FPB({a}, {m}) = {fpb}")
    print(f"Koefisien Bezout: x = {x}, y = {y}")
    print(f"Cek: ({a})·({x}) + ({m})·({y}) = {a * x + m * y}")
    print()

    try:
        t = invers_mod(a, m)
    except InversTidakAda as e:
        print(f"Invers tidak ada: {e}.")
        return 1

    print(f"Invers {a} mod {m} = {t}")
    print(f"Cek: {a} · {t} = {a * t} ≡ {(a * t) % m} (mod {m})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
