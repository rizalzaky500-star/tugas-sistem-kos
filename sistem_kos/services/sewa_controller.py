import os
import uuid
from datetime import date
from typing import Optional

from dao.kamar_dao import KamarDAO
from dao.pembayaran_dao import PembayaranDAO
from dao.sewa_dao import SewaDAO
from dao.user_dao import UserDAO
from model.pembayaran import Pembayaran
from model.sewa import Sewa
from report.laporan_generator import LaporanGenerator


class SewaController:
    """Lapisan service: merangkai DAO dan generator. Tidak tahu SQL maupun ReportLab."""

    def __init__(self, kamar_dao: KamarDAO, pembayaran_dao: PembayaranDAO, sewa_dao: SewaDAO,
                 user_dao: UserDAO, kuitansi: LaporanGenerator, folder_output: str = "output"):
        self._kamar_dao = kamar_dao
        self._pembayaran_dao = pembayaran_dao
        self._sewa_dao = sewa_dao
        self._user_dao = user_dao
        self._kuitansi = kuitansi
        self._folder_output = folder_output

    # ---- Diagram A: pengajuan sewa ----
    def proses_pengajuan(self, data_sewa: Sewa) -> Optional[str]:
        """Return id_pembayaran bila kamar tersedia, None bila kamar penuh."""
        if not self._kamar_dao.cek_status(data_sewa.id_kamar):      # pesan 3-10
            return None                                              # alt: kamar penuh
        kamar = self._kamar_dao.find_by_id(data_sewa.id_kamar)
        self._sewa_dao.insert(data_sewa)
        tagihan = Pembayaran("P" + uuid.uuid4().hex[:8].upper(), data_sewa.id_sewa,
                             None, kamar.get_harga() * data_sewa.durasi, None)
        return self._pembayaran_dao.insert(tagihan)                  # pesan 11-18

    # ---- Diagram B: pembayaran ----
    def ambil_pembayaran(self, id_pembayaran: str) -> Optional[Pembayaran]:
        return self._pembayaran_dao.find_by_id(id_pembayaran)

    def proses_pembayaran(self, id_pembayaran: str, jumlah: float) -> None:
        pemb = self._pembayaran_dao.find_by_id(id_pembayaran)
        if pemb is None:
            raise ValueError("Tagihan tidak ditemukan")
        if pemb.tgl_bayar is not None:
            raise ValueError("Tagihan ini sudah dibayar")
        if jumlah <= 0:
            raise ValueError("Jumlah pembayaran harus lebih dari 0")
        self._pembayaran_dao.simpan_bayar(id_pembayaran, jumlah, date.today())

    # ---- Diagram B: verifikasi pemilik ----
    def verifikasi_transaksi(self, id_pembayaran: str, valid: bool) -> Optional[str]:
        """Return path kuitansi bila valid, None bila ditolak."""
        pemb = self._pembayaran_dao.find_by_id(id_pembayaran)
        if pemb is None or pemb.tgl_bayar is None:
            raise ValueError("Pembayaran belum ada / belum dibayar")
        if pemb.status_verifikasi is not None:
            raise ValueError("Pembayaran ini sudah diverifikasi")
        self._pembayaran_dao.update_verifikasi(id_pembayaran, valid)
        sewa = self._sewa_dao.find_by_id(pemb.id_sewa)
        if not valid:                                                # alt: tidak valid
            self._sewa_dao.update_status(sewa.id_sewa, "dibatalkan")
            return None
        self._kamar_dao.update_status(sewa.id_kamar, False)          # alt: valid
        self._sewa_dao.update_status(sewa.id_sewa, "aktif")
        pemb = self._pembayaran_dao.find_by_id(id_pembayaran)
        path = self.path_kuitansi(id_pembayaran)
        self._kuitansi.generate(self._susun_data(pemb, sewa), path)
        return path

    def path_kuitansi(self, id_pembayaran: str) -> str:
        return os.path.join(self._folder_output, f"kuitansi_{id_pembayaran}.pdf")

    def _susun_data(self, pemb: Pembayaran, sewa: Sewa) -> dict:
        penyewa = self._user_dao.find_by_id(sewa.id_penyewa)
        kamar = self._kamar_dao.find_by_id(sewa.id_kamar)
        return {
            "pembayaran": pemb,
            "nama_penyewa": penyewa.nama if penyewa else sewa.id_penyewa,
            "nomor_kamar": kamar.nomor_kamar if kamar else sewa.id_kamar,
            "durasi": sewa.durasi,
        }
