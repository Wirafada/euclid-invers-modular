# euclid-invers-modular

Implementasi algoritma Euclid diperluas dan invers modulo dalam Python, buat bahan belajar Teori Bilangan. Targetnya: masukkan a dan m, lalu keluar FPB, koefisien Bezout, invers a mod m, dan tabel langkahnya.

Tidak butuh library luar, cukup Python 3.8 ke atas.

## Yang sudah ada

`egcd(a, b)` mengembalikan `(fpb, x, y)` dengan a·x + b·y = FPB(a, b). Versi `egcd_langkah(a, b)` juga mengembalikan daftar langkahnya (q, r, x, y) supaya bisa ditampilkan sebagai tabel.

```python
>>> from euclid import egcd
>>> egcd(17, 43)
(1, -5, 2)
```

Cek: 17·(−5) + 43·2 = −85 + 86 = 1.

## Rencana berikutnya

- [ ] `invers_mod(a, m)` dan CLI dengan tabel langkah
- [ ] tes pakai `unittest` dan penjelasan matematika yang lebih lengkap
