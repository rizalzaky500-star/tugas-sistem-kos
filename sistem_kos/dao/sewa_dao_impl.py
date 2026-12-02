from typing import Optional

from dao.base_dao import BaseDAO
from dao.sewa_dao import SewaDAO
from model.sewa import Sewa


class SewaDAOImpl(BaseDAO, SewaDAO):
    def insert(self, sewa: Sewa) -> None:
        self._jalankan(
            "INSERT INTO sewa (id_sewa, id_penyewa, id_kamar, tgl_mulai, durasi, status) "
            "VALUES (%s, %s, %s, %s, %s, %s)",
            (sewa.id_sewa, sewa.id_penyewa, sewa.id_kamar, sewa.tgl_mulai, sewa.durasi, sewa.status))

    def find_by_id(self, id_sewa: str) -> Optional[Sewa]:
        rows = self._ambil(
            "SELECT id_sewa, id_penyewa, id_kamar, tgl_mulai, durasi, status "
            "FROM sewa WHERE id_sewa = %s", (id_sewa,))
        return Sewa(*rows[0]) if rows else None

    def update_status(self, id_sewa: str, status: str) -> None:
        self._jalankan("UPDATE sewa SET status = %s WHERE id_sewa = %s", (status, id_sewa))
