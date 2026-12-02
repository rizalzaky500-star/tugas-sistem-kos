class Kamar:
    def __init__(self, id_kamar: str, nomor_kamar: str, harga: float, status_tersedia: bool = True):
        self.__id_kamar = id_kamar
        self.__nomor_kamar = nomor_kamar
        self.harga = harga  # lewat setter agar divalidasi
        self.__status_tersedia = bool(status_tersedia)

    @property
    def id_kamar(self) -> str:
        return self.__id_kamar

    @property
    def nomor_kamar(self) -> str:
        return self.__nomor_kamar

    @property
    def harga(self) -> float:
        return self.__harga

    @harga.setter
    def harga(self, nilai: float) -> None:
        if nilai <= 0:
            raise ValueError("Harga kamar harus lebih dari 0")
        self.__harga = float(nilai)

    @property
    def status_tersedia(self) -> bool:
        return self.__status_tersedia

    def get_harga(self) -> float:
        return self.__harga

    def set_status(self, status: bool) -> None:
        self.__status_tersedia = bool(status)

    def __repr__(self) -> str:
        return f"Kamar({self.__id_kamar}, no={self.__nomor_kamar}, harga={self.__harga:.0f}, tersedia={self.__status_tersedia})"
