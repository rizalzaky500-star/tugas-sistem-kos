from abc import ABC, abstractmethod
from typing import List, Optional

from model.kamar import Kamar


class KamarDAO(ABC):
    """Kontrak akses data Kamar (tanpa SQL)."""

    @abstractmethod
    def find_by_id(self, id_kamar: str) -> Optional[Kamar]: ...

    @abstractmethod
    def find_all(self) -> List[Kamar]: ...

    @abstractmethod
    def find_tersedia(self) -> List[Kamar]: ...

    @abstractmethod
    def cek_status(self, id_kamar: str) -> bool: ...

    @abstractmethod
    def update_status(self, id_kamar: str, status: bool) -> None: ...

    @abstractmethod
    def insert(self, kamar: Kamar, id_pemilik: str) -> None: ...

    @abstractmethod
    def update(self, kamar: Kamar) -> None: ...

    @abstractmethod
    def delete(self, id_kamar: str) -> None: ...
