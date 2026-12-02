from typing import List, Optional

from dao.base_dao import BaseDAO
from dao.user_dao import UserDAO
from model.user import Admin, Pemilik, Penyewa, User

_KOLOM = ("id_user, nama, username, password, role, "
          "kode_admin, no_rekening, nama_bank, kontak_darurat, pekerjaan")


def _ke_user(r) -> User:
    """Factory: membuat subclass User yang sesuai dengan kolom role."""
    id_user, nama, username, password, role = r[0], r[1], r[2], r[3], r[4]
    if role == "admin":
        return Admin(id_user, nama, username, password, r[5] or "")
    if role == "pemilik":
        return Pemilik(id_user, nama, username, password, r[6] or "", r[7] or "")
    return Penyewa(id_user, nama, username, password, r[8] or "", r[9] or "")


class UserDAOImpl(BaseDAO, UserDAO):
    def find_by_username(self, username: str) -> Optional[User]:
        rows = self._ambil(f"SELECT {_KOLOM} FROM users WHERE username = %s", (username,))
        return _ke_user(rows[0]) if rows else None

    def find_by_id(self, id_user: str) -> Optional[User]:
        rows = self._ambil(f"SELECT {_KOLOM} FROM users WHERE id_user = %s", (id_user,))
        return _ke_user(rows[0]) if rows else None

    def find_all(self) -> List[User]:
        return [_ke_user(r) for r in self._ambil(f"SELECT {_KOLOM} FROM users ORDER BY id_user")]

    def insert(self, user: User) -> None:
        kolom = {
            "id_user": user.id_user, "nama": user.nama, "username": user.username,
            "password": user.password_hash, "role": user.get_role().lower(),
        }
        if isinstance(user, Admin):
            kolom["kode_admin"] = user.kode_admin
        elif isinstance(user, Pemilik):
            kolom["no_rekening"] = user.no_rekening
            kolom["nama_bank"] = user.nama_bank
        elif isinstance(user, Penyewa):
            kolom["kontak_darurat"] = user.kontak_darurat
            kolom["pekerjaan"] = user.pekerjaan
        nama_kolom = ", ".join(kolom)  # nama kolom berasal dari kode, bukan input pengguna
        placeholder = ", ".join(["%s"] * len(kolom))
        self._jalankan(f"INSERT INTO users ({nama_kolom}) VALUES ({placeholder})", tuple(kolom.values()))

    def delete(self, id_user: str) -> None:
        self._jalankan("DELETE FROM users WHERE id_user = %s", (id_user,))
