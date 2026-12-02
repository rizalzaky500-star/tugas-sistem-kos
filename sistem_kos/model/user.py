import hashlib
from abc import ABC, abstractmethod


def hash_password(teks: str) -> str:
    """SHA-256 hex; sama dengan SHA2(x,256) di MySQL."""
    return hashlib.sha256(teks.encode("utf-8")).hexdigest()


class User(ABC):
    """Abstract class: atribut # (protected) -> awalan satu underscore."""

    def __init__(self, id_user: str, nama: str, username: str, password: str):
        self._id_user = id_user
        self._nama = nama
        self._username = username
        self._password = password  # sudah berupa hash

    @property
    def id_user(self) -> str:
        return self._id_user

    @property
    def nama(self) -> str:
        return self._nama

    @property
    def username(self) -> str:
        return self._username

    @property
    def password_hash(self) -> str:
        return self._password

    def login(self, password_input: str) -> bool:
        return hash_password(password_input) == self._password

    def logout(self) -> None:
        print(f"{self._nama} telah logout.")

    @abstractmethod
    def get_role(self) -> str:
        """Setiap turunan wajib menyebutkan perannya (abstraksi + polimorfisme)."""


class Admin(User):
    def __init__(self, id_user, nama, username, password, kode_admin: str):
        super().__init__(id_user, nama, username, password)
        self.__kode_admin = kode_admin

    @property
    def kode_admin(self) -> str:
        return self.__kode_admin

    def get_role(self) -> str:
        return "Admin"


class Pemilik(User):
    def __init__(self, id_user, nama, username, password, no_rekening: str, nama_bank: str):
        super().__init__(id_user, nama, username, password)
        self.__no_rekening = no_rekening
        self.__nama_bank = nama_bank

    @property
    def no_rekening(self) -> str:
        return self.__no_rekening

    @property
    def nama_bank(self) -> str:
        return self.__nama_bank

    def get_role(self) -> str:
        return "Pemilik"


class Penyewa(User):
    def __init__(self, id_user, nama, username, password, kontak_darurat: str, pekerjaan: str):
        super().__init__(id_user, nama, username, password)
        self.__kontak_darurat = kontak_darurat
        self.__pekerjaan = pekerjaan

    @property
    def kontak_darurat(self) -> str:
        return self.__kontak_darurat

    @property
    def pekerjaan(self) -> str:
        return self.__pekerjaan

    def get_role(self) -> str:
        return "Penyewa"
