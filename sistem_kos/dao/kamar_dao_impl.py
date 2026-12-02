from typing import List, Optional

from dao.base_dao import BaseDAO
from dao.kamar_dao import KamarDAO
from model.kamar import Kamar

_KOLOM = "id_kamar, nomor_kamar, harga, status_tersedia"


def _ke_kamar(row) -> Kamar:
    return Kamar(row[0], row[1], float(row[2]), bool(row[3]))


class KamarDAOImpl(BaseDAO, KamarDAO):
    def find_by_id(self, id_kamar: str) -> Optional[Kamar]:
        rows = self._ambil(f"SELECT {_KOLOM} FROM kamar WHERE id_kamar = %s", (id_kamar,))
        return _ke_kamar(rows[0]) if rows else None

    def find_all(self) -> List[Kamar]:
        return [_ke_kamar(r) for r in self._ambil(f"SELECT {_KOLOM} FROM kamar ORDER BY nomor_kamar")]

    def find_tersedia(self) -> List[Kamar]:
        sql = f"SELECT {_KOLOM} FROM kamar WHERE status_tersedia = 1 ORDER BY nomor_kamar"
        return [_ke_kamar(r) for r in self._ambil(sql)]

    def cek_status(self, id_kamar: str) -> bool:
        rows = self._ambil("SELECT status_tersedia FROM kamar WHERE id_kamar = %s", (id_kamar,))
        return bool(rows[0][0]) if rows else False

    def update_status(self, id_kamar: str, status: bool) -> None:
        self._jalankan("UPDATE kamar SET status_tersedia = %s WHERE id_kamar = %s",
                       (1 if status else 0, id_kamar))

    def insert(self, kamar: Kamar, id_pemilik: str) -> None:
        self._jalankan(
            "INSERT INTO kamar (id_kamar, nomor_kamar, harga, status_tersedia, id_pemilik) "
            "VALUES (%s, %s, %s, %s, %s)",
            (kamar.id_kamar, kamar.nomor_kamar, kamar.harga,
             1 if kamar.status_tersedia else 0, id_pemilik))

    def update(self, kamar: Kamar) -> None:
        self._jalankan("UPDATE kamar SET nomor_kamar = %s, harga = %s WHERE id_kamar = %s",
                       (kamar.nomor_kamar, kamar.harga, kamar.id_kamar))

    def delete(self, id_kamar: str) -> None:
        self._jalankan("DELETE FROM kamar WHERE id_kamar = %s", (id_kamar,))
