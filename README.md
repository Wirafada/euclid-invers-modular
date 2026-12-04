# euclid-invers-modular

Implementasi algoritma Euclid diperluas dan invers modulo dalam Python, lengkap dengan tabel langkah per langkah. Repo ini kubuat sebagai bahan belajar Teori Bilangan: hitungan yang biasanya kukerjakan di kertas, di sini bisa dicek ulang lewat terminal.

Tidak butuh library luar, cukup Python 3.8 ke atas (tesnya membandingkan hasil dengan `pow(a, -1, m)`, yang baru ada sejak 3.8).

## Isi repo

| File | Isinya |
|---|---|
| `euclid.py` | fungsi `egcd`, `egcd_langkah`, `invers_mod`, dan CLI |
| `test_euclid.py` | tes pakai `unittest` bawaan |
| `README.md` | yang sedang kamu baca |

## Sedikit matematikanya

### Algoritma Euclid

FPB dua bilangan bisa dicari dengan membagi berulang kali. Misalnya untuk 43 dan 17:

```
43 = 2·17 + 9
17 = 1·9  + 8
 9 = 1·8  + 1
 8 = 8·1  + 0
```

Sisa tak nol terakhir adalah FPB-nya, jadi FPB(17, 43) = 1. Kenapa bisa begitu? Karena FPB(a, b) = FPB(b, a mod b), dan sisa pembagiannya terus mengecil sampai akhirnya nol.

### Lemma Bezout

Untuk bilangan bulat a dan b yang tidak keduanya nol, selalu ada bilangan bulat x dan y sehingga

```
a·x + b·y = FPB(a, b)
```

x dan y ini disebut koefisien Bezout. Versi "diperluas" dari algoritma Euclid mencari x dan y sambil jalan. Caranya, setiap sisa r_i ditulis sebagai kombinasi a·x_i + b·y_i. Dua baris pertama sudah jelas:

```
r_0 = a = a·1 + b·0
r_1 = b = a·0 + b·1
```

Lalu tiap baris baru dihitung dari dua baris sebelumnya dengan q yang sama:

```
q_i = r_(i-2) div r_(i-1)
r_i = r_(i-2) − q_i · r_(i-1)
x_i = x_(i-2) − q_i · x_(i-1)
y_i = y_(i-2) − q_i · y_(i-1)
```

Rumus x dan y persis meniru rumus r. Itu sebabnya kesamaan r_i = a·x_i + b·y_i tetap benar di setiap baris. Ketika sisa jadi 0, baris sebelumnya berisi FPB beserta x dan y-nya.

### Kenapa invers hanya ada kalau FPB = 1

Invers a modulo m adalah bilangan t yang memenuhi a·t ≡ 1 (mod m).

- **Kalau FPB(a, m) = 1**, lemma Bezout memberi a·x + m·y = 1. Kalau dibaca modulo m, suku m·y hilang, sisanya a·x ≡ 1 (mod m). Jadi x adalah inversnya. Karena x bisa negatif, kita ambil `x mod m` supaya hasilnya di rentang 0..m−1.
- **Kalau a punya invers t**, berarti a·t − 1 = m·k untuk suatu k, atau a·t + m·(−k) = 1. Setiap pembagi persekutuan a dan m pasti membagi ruas kiri, jadi juga membagi 1. Akibatnya FPB(a, m) = 1.

Kesimpulannya: a punya invers modulo m **jika dan hanya jika** FPB(a, m) = 1. Contoh yang gagal: 6 mod 9 tidak punya invers karena FPB(6, 9) = 3.

## Cara pakai

### Dari terminal

```bash
python euclid.py 17 43
```

Hasilnya:

```
Algoritma Euclid diperluas untuk a = 17, m = 43

i | q |  r |  x |   y
--+---+----+----+----
0 | - | 17 |  1 |   0
1 | - | 43 |  0 |   1
2 | 0 | 17 |  1 |   0
3 | 2 |  9 | -2 |   1
4 | 1 |  8 |  3 |  -1
5 | 1 |  1 | -5 |   2
6 | 8 |  0 | 43 | -17

FPB(17, 43) = 1
Koefisien Bezout: x = -5, y = 2
Cek: (17)·(-5) + (43)·(2) = 1

Invers 17 mod 43 = 38
Cek: 17 · 38 = 646 ≡ 1 (mod 43)
```

Cara baca tabelnya:

- Setiap baris memenuhi r = 17·x + 43·y. Coba cek baris 3: 17·(−2) + 43·1 = 9.
- Baris 2 punya q = 0 karena a < m. Langkah ini sebenarnya cuma menukar urutan a dan m.
- Baris terakhir selalu bersisa 0. FPB dan koefisien Bezout diambil dari baris tepat di atasnya (baris 5).
- Invers = −5 mod 43 = 38.

Kalau inversnya tidak ada:

```
$ python euclid.py 6 9
...
FPB(6, 9) = 3
Koefisien Bezout: x = -1, y = 1
Cek: (6)·(-1) + (9)·(1) = 3

Invers tidak ada: 6 tidak punya invers modulo 9 karena FPB(6, 9) = 3, bukan 1.
```

Exit code-nya 0 kalau invers ditemukan, 1 kalau tidak ada invers, dan 2 kalau input tidak valid (misalnya m ≤ 1).

### Dari Python

```python
>>> from euclid import egcd, egcd_langkah, invers_mod
>>> egcd(17, 43)
(1, -5, 2)
>>> invers_mod(17, 43)
38
>>> invers_mod(-3, 7)      # -3 ≡ 4 (mod 7), dan 4·2 = 8 ≡ 1
2
>>> invers_mod(6, 9)
Traceback (most recent call last):
  ...
euclid.InversTidakAda: 6 tidak punya invers modulo 9 karena FPB(6, 9) = 3, bukan 1
```

`egcd_langkah(a, b)` mengembalikan `(fpb, x, y, langkah)`. Isi `langkah` adalah daftar baris tabel (`i, q, r, x, y`), cocok kalau mau ditampilkan dengan cara lain.

## Kasus khusus yang ditangani

| Kasus | Perilaku |
|---|---|
| a negatif | `egcd` menghitung tabel untuk \|a\| lalu membalik tanda x. `invers_mod` mereduksi a dulu, misalnya −3 jadi 4 (mod 7). |
| a ≥ m | `invers_mod` memakai a mod m, jadi hasilnya sama dengan `pow(a, -1, m)`. |
| a = 0 | FPB(0, m) = m > 1, jadi invers tidak ada (`InversTidakAda`). |
| m ≤ 1 | `ValueError`. Catatan: `pow(5, -1, 1)` di Python justru mengembalikan 0, tapi di repo ini m = 1 sengaja ditolak karena modulo 1 tidak menarik untuk dipelajari (semua bilangan ≡ 0). |
| FPB ≠ 1 | `InversTidakAda`, turunan `ValueError`, jadi sama seperti `pow(a, -1, m)` yang juga melempar `ValueError`. |

## Menjalankan tes

```bash
python -m unittest -v
```

Ada 13 tes. Isinya antara lain mengecek identitas Bezout untuk semua pasangan a, b di −30..30, membandingkan `invers_mod` dengan `pow(a, -1, m)` untuk a di −50..50 dan m di 2..40, kasus tanpa invers, a negatif, a ≥ m, a = 0, m ≤ 1, dan keluaran CLI.
