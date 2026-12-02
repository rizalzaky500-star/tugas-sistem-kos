from datetime import date
from typing import Optional


class Pembayaran:
    """status_verifikasi: None = menunggu, True = valid, False = ditolak."""

    def __init__(self, id_pembayaran: str, id_sewa: str, tgl_bayar: Optional[date],
                 jumlah: float, status_verifikasi: Optional[bool] = None):
        self.__id_pembayaran = id_pembayaran
        self.__id_sewa = id_sewa
        self.__tgl_bayar = tgl_bayar
        self.__jumlah = float(jumlah)
        self.__status_verifikasi = status_verifikasi

    @property
    def id_pembayaran(self) -> str:
        return self.__id_pembayaran

    @property
    def id_sewa(self) -> str:
        return self.__id_sewa

    @property
    def tgl_bayar(self) -> Optional[date]:
        return self.__tgl_bayar

    @tgl_bayar.setter
    def tgl_bayar(self, nilai: date) -> None:
        self.__tgl_bayar = nilai

    @property
    def jumlah(self) -> float:
        return self.__jumlah

    @jumlah.setter
    def jumlah(self, nilai: float) -> None:
        if nilai <= 0:
            raise ValueError("Jumlah pembayaran harus lebih dari 0")
        self.__jumlah = float(nilai)

    @property
    def status_verifikasi(self) -> Optional[bool]:
        return self.__status_verifikasi

    @status_verifikasi.setter
    def status_verifikasi(self, nilai: Optional[bool]) -> None:
        self.__status_verifikasi = nilai

    def status_teks(self) -> str:
        if self.__tgl_bayar is None:
            return "belum dibayar"
        if self.__status_verifikasi is None:
            return "menunggu verifikasi"
        return "valid" if self.__status_verifikasi else "ditolak"
