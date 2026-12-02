from abc import ABC, abstractmethod
from datetime import date
from typing import List, Optional

from model.pembayaran import Pembayaran


class PembayaranDAO(ABC):
    @abstractmethod
    def insert(self, p: Pembayaran) -> str:
        """Menyimpan tagihan baru dan mengembalikan id_pembayaran."""

    @abstractmethod
    def find_by_id(self, id_pembayaran: str) -> Optional[Pembayaran]: ...

    @abstractmethod
    def find_menunggu(self) -> List[Pembayaran]:
        """Pembayaran yang sudah dibayar penyewa tetapi belum diverifikasi pemilik."""

    @abstractmethod
    def find_by_penyewa(self, id_penyewa: str) -> List[Pembayaran]: ...

    @abstractmethod
    def simpan_bayar(self, id_pembayaran: str, jumlah: float, tgl_bayar: date) -> None: ...

    @abstractmethod
    def update_verifikasi(self, id_pembayaran: str, valid: bool) -> None: ...
