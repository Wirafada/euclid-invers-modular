"""Tes untuk euclid.py. Jalankan dengan:  python -m unittest -v"""

import io
import math
import unittest
from contextlib import redirect_stdout

from euclid import InversTidakAda, egcd, egcd_langkah, invers_mod, main


class TesEgcd(unittest.TestCase):

    def test_contoh_17_43(self):
        # Dihitung manual: 17·(-5) + 43·2 = -85 + 86 = 1
        self.assertEqual(egcd(17, 43), (1, -5, 2))

    def test_identitas_bezout_dan_fpb(self):
        # Untuk banyak pasangan (termasuk negatif dan nol):
        # fpb harus sama dengan math.gcd dan a*x + b*y harus = fpb
        for a in range(-30, 31):
            for b in range(-30, 31):
                with self.subTest(a=a, b=b):
                    fpb, x, y = egcd(a, b)
                    self.assertEqual(fpb, math.gcd(a, b))
                    self.assertEqual(a * x + b * y, fpb)

    def test_kasus_nol(self):
        self.assertEqual(egcd(0, 5)[0], 5)
        self.assertEqual(egcd(7, 0), (7, 1, 0))
        self.assertEqual(egcd(0, 0)[0], 0)

    def test_setiap_baris_tabel_memenuhi_invarian(self):
        a, b = 240, 46
        fpb, _, _, langkah = egcd_langkah(a, b)
        self.assertEqual(fpb, 2)
        for s in langkah:
            with self.subTest(baris=s.i):
                self.assertEqual(a * s.x + b * s.y, s.r)
        # Baris awal tidak punya q, baris terakhir selalu bersisa 0
        self.assertIsNone(langkah[0].q)
        self.assertIsNone(langkah[1].q)
        self.assertEqual(langkah[-1].r, 0)


class TesInversMod(unittest.TestCase):

    def test_contoh_17_43(self):
        self.assertEqual(invers_mod(17, 43), 38)
        self.assertEqual(invers_mod(17, 43), pow(17, -1, 43))

    def test_cocok_dengan_pow_bawaan(self):
        # Bandingkan dengan pow(a, -1, m) untuk semua a di -50..50 dan m di 2..40.
        # Kalau pow gagal (tidak ada invers), invers_mod juga harus gagal.
        for m in range(2, 41):
            for a in range(-50, 51):
                with self.subTest(a=a, m=m):
                    try:
                        harapan = pow(a, -1, m)
                    except ValueError:
                        with self.assertRaises(InversTidakAda):
                            invers_mod(a, m)
                    else:
                        hasil = invers_mod(a, m)
                        self.assertEqual(hasil, harapan)
                        self.assertTrue(0 <= hasil < m)

    def test_tanpa_invers(self):
        # FPB(6, 9) = 3, jadi 6 tidak punya invers mod 9
        with self.assertRaises(InversTidakAda) as ctx:
            invers_mod(6, 9)
        self.assertIn("FPB(6, 9) = 3", str(ctx.exception))
        with self.assertRaises(ValueError):
            pow(6, -1, 9)

    def test_a_nol(self):
        with self.assertRaises(InversTidakAda):
            invers_mod(0, 7)

    def test_a_negatif(self):
        # -3 ≡ 4 (mod 7) dan 4·2 = 8 ≡ 1, jadi inversnya 2
        self.assertEqual(invers_mod(-3, 7), 2)
        self.assertEqual(invers_mod(-3, 7), pow(-3, -1, 7))

    def test_a_lebih_besar_atau_sama_dengan_m(self):
        self.assertEqual(invers_mod(50, 7), pow(50, -1, 7))
        self.assertEqual(invers_mod(60, 43), pow(60, -1, 43))
        with self.assertRaises(InversTidakAda):
            invers_mod(43, 43)  # a = m berarti a ≡ 0

    def test_m_tidak_valid(self):
        for m in (1, 0, -5):
            with self.subTest(m=m):
                with self.assertRaises(ValueError):
                    invers_mod(3, m)


class TesCli(unittest.TestCase):

    def jalankan(self, *argv):
        keluaran = io.StringIO()
        with redirect_stdout(keluaran):
            kode = main(list(argv))
        return kode, keluaran.getvalue()

    def test_cli_ada_invers(self):
        kode, teks = self.jalankan("17", "43")
        self.assertEqual(kode, 0)
        self.assertIn("FPB(17, 43) = 1", teks)
        self.assertIn("Invers 17 mod 43 = 38", teks)

    def test_cli_tanpa_invers(self):
        kode, teks = self.jalankan("6", "9")
        self.assertEqual(kode, 1)
        self.assertIn("Invers tidak ada", teks)


if __name__ == "__main__":
    unittest.main()
