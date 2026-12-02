"""
euclid.py
=========

Algoritma Euclid diperluas (extended Euclidean algorithm).

Isi modul:
    egcd_langkah(a, b) -> (fpb, x, y, langkah)   versi lengkap, dengan tabel langkah
    egcd(a, b)         -> (fpb, x, y)            versi ringkas
"""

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

