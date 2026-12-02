from datetime import date


class Sewa:
    """Penghubung Penyewa dan Kamar (association): menyimpan id keduanya."""

    def __init__(self, id_sewa: str, id_penyewa: str, id_kamar: str,
                 tgl_mulai: date, durasi: int, status: str = "diajukan"):
        self.__id_sewa = id_sewa
        self.__id_penyewa = id_penyewa
        self.__id_kamar = id_kamar
        self.__tgl_mulai = tgl_mulai
        self.durasi = durasi  # lewat setter
        self.__status = status

    @property
    def id_sewa(self) -> str:
        return self.__id_sewa

    @property
    def id_penyewa(self) -> str:
        return self.__id_penyewa

    @property
    def id_kamar(self) -> str:
        return self.__id_kamar

    @property
    def tgl_mulai(self) -> date:
        return self.__tgl_mulai

    @property
    def durasi(self) -> int:
        return self.__durasi

    @durasi.setter
    def durasi(self, nilai: int) -> None:
        if nilai < 1:
            raise ValueError("Durasi sewa minimal 1 bulan")
        self.__durasi = int(nilai)

    @property
    def status(self) -> str:
        return self.__status

    @status.setter
    def status(self, nilai: str) -> None:
        self.__status = nilai
