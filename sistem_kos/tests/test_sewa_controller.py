"""Uji alur tanpa MySQL: DAO diganti objek buatan (bukti loose coupling)."""
import os
import tempfile
import unittest
from datetime import date

from dao.kamar_dao import KamarDAO
from dao.pembayaran_dao import PembayaranDAO
from dao.sewa_dao import SewaDAO
from dao.user_dao import UserDAO
from model.kamar import Kamar
from model.pembayaran import Pembayaran
from model.sewa import Sewa
from model.user import Penyewa, hash_password
from report.laporan_generator import LaporanGenerator
from services.sewa_controller import SewaController


class FakeKamarDAO(KamarDAO):
    def __init__(self): self.d = {"K01": Kamar("K01", "101", 750000, True), "K02": Kamar("K02", "102", 800000, False)}
    def find_by_id(self, i): return self.d.get(i)
    def find_all(self): return list(self.d.values())
    def find_tersedia(self): return [k for k in self.d.values() if k.status_tersedia]
    def cek_status(self, i): return i in self.d and self.d[i].status_tersedia
    def update_status(self, i, s): self.d[i].set_status(s)
    def insert(self, k, p): self.d[k.id_kamar] = k
    def update(self, k): self.d[k.id_kamar] = k
    def delete(self, i): self.d.pop(i, None)


class FakePembayaranDAO(PembayaranDAO):
    def __init__(self): self.d = {}
    def insert(self, p): self.d[p.id_pembayaran] = p; return p.id_pembayaran
    def find_by_id(self, i): return self.d.get(i)
    def find_menunggu(self): return [p for p in self.d.values() if p.tgl_bayar and p.status_verifikasi is None]
    def find_by_penyewa(self, i): return list(self.d.values())
    def simpan_bayar(self, i, jumlah, tgl): self.d[i].jumlah = jumlah; self.d[i].tgl_bayar = tgl
    def update_verifikasi(self, i, valid): self.d[i].status_verifikasi = valid


class FakeSewaDAO(SewaDAO):
    def __init__(self): self.d = {}
    def insert(self, s): self.d[s.id_sewa] = s
    def find_by_id(self, i): return self.d.get(i)
    def update_status(self, i, st): self.d[i].status = st


class FakeUserDAO(UserDAO):
    def __init__(self): self.u = Penyewa("U1", "Andi", "andi", hash_password("x"), "08", "Mhs")
    def find_by_username(self, n): return self.u
    def find_by_id(self, i): return self.u
    def find_all(self): return [self.u]
    def insert(self, u): pass
    def delete(self, i): pass


class FakeKuitansi(LaporanGenerator):
    def __init__(self): self.dibuat = []
    def generate(self, data, path): self.dibuat.append((data, path))


class SewaControllerTest(unittest.TestCase):
    def setUp(self):
        self.kamar, self.bayar, self.sewa = FakeKamarDAO(), FakePembayaranDAO(), FakeSewaDAO()
        self.kuitansi = FakeKuitansi()
        self.ctrl = SewaController(self.kamar, self.bayar, self.sewa, FakeUserDAO(),
                                   self.kuitansi, tempfile.gettempdir())

    def _ajukan(self, id_kamar="K01", durasi=3):
        return self.ctrl.proses_pengajuan(Sewa("S1", "U1", id_kamar, date.today(), durasi))

    def test_kamar_penuh(self):
        self.assertIsNone(self._ajukan("K02"))
        self.assertEqual(self.bayar.d, {})

    def test_pengajuan_membuat_tagihan(self):
        id_p = self._ajukan()
        self.assertEqual(self.bayar.d[id_p].jumlah, 750000 * 3)

    def test_alur_valid(self):
        id_p = self._ajukan()
        self.ctrl.proses_pembayaran(id_p, 2250000)
        self.assertEqual(self.bayar.d[id_p].status_teks(), "menunggu verifikasi")
        path = self.ctrl.verifikasi_transaksi(id_p, True)
        self.assertFalse(self.kamar.d["K01"].status_tersedia)
        self.assertEqual(self.sewa.d["S1"].status, "aktif")
        self.assertEqual(path, os.path.join(tempfile.gettempdir(), f"kuitansi_{id_p}.pdf"))
        self.assertEqual(len(self.kuitansi.dibuat), 1)

    def test_alur_ditolak(self):
        id_p = self._ajukan()
        self.ctrl.proses_pembayaran(id_p, 2250000)
        self.assertIsNone(self.ctrl.verifikasi_transaksi(id_p, False))
        self.assertTrue(self.kamar.d["K01"].status_tersedia)
        self.assertEqual(self.sewa.d["S1"].status, "dibatalkan")
        self.assertEqual(self.kuitansi.dibuat, [])

    def test_verifikasi_sebelum_bayar_ditolak(self):
        id_p = self._ajukan()
        with self.assertRaises(ValueError):
            self.ctrl.verifikasi_transaksi(id_p, True)

    def test_bayar_dua_kali(self):
        id_p = self._ajukan()
        self.ctrl.proses_pembayaran(id_p, 100)
        with self.assertRaises(ValueError):
            self.ctrl.proses_pembayaran(id_p, 100)

    def test_durasi_tidak_valid(self):
        with self.assertRaises(ValueError):
            Sewa("S2", "U1", "K01", date.today(), 0)


if __name__ == "__main__":
    unittest.main()
