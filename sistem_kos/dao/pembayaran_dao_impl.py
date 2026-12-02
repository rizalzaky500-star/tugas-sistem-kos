from datetime import date
from typing import List, Optional

from dao.base_dao import BaseDAO
from dao.pembayaran_dao import PembayaranDAO
from model.pembayaran import Pembayaran

_KOLOM = "p.id_pembayaran, p.id_sewa, p.tgl_bayar, p.jumlah, p.status_verifikasi"


def _ke_pembayaran(row) -> Pembayaran:
    status = None if row[4] is None else bool(row[4])
    return Pembayaran(row[0], row[1], row[2], float(row[3]), status)


class PembayaranDAOImpl(BaseDAO, PembayaranDAO):
    def insert(self, p: Pembayaran) -> str:
        self._jalankan(
            "INSERT INTO pembayaran (id_pembayaran, id_sewa, tgl_bayar, jumlah, status_verifikasi) "
            "VALUES (%s, %s, %s, %s, %s)",
            (p.id_pembayaran, p.id_sewa, p.tgl_bayar, p.jumlah, p.status_verifikasi))
        return p.id_pembayaran

    def find_by_id(self, id_pembayaran: str) -> Optional[Pembayaran]:
        rows = self._ambil(f"SELECT {_KOLOM} FROM pembayaran p WHERE p.id_pembayaran = %s",
                           (id_pembayaran,))
        return _ke_pembayaran(rows[0]) if rows else None

    def find_menunggu(self) -> List[Pembayaran]:
        sql = (f"SELECT {_KOLOM} FROM pembayaran p "
               "WHERE p.tgl_bayar IS NOT NULL AND p.status_verifikasi IS NULL "
               "ORDER BY p.tgl_bayar")
        return [_ke_pembayaran(r) for r in self._ambil(sql)]

    def find_by_penyewa(self, id_penyewa: str) -> List[Pembayaran]:
        sql = (f"SELECT {_KOLOM} FROM pembayaran p JOIN sewa s ON s.id_sewa = p.id_sewa "
               "WHERE s.id_penyewa = %s ORDER BY p.id_pembayaran")
        return [_ke_pembayaran(r) for r in self._ambil(sql, (id_penyewa,))]

    def simpan_bayar(self, id_pembayaran: str, jumlah: float, tgl_bayar: date) -> None:
        self._jalankan("UPDATE pembayaran SET jumlah = %s, tgl_bayar = %s WHERE id_pembayaran = %s",
                       (jumlah, tgl_bayar, id_pembayaran))

    def update_verifikasi(self, id_pembayaran: str, valid: bool) -> None:
        self._jalankan("UPDATE pembayaran SET status_verifikasi = %s WHERE id_pembayaran = %s",
                       (1 if valid else 0, id_pembayaran))
