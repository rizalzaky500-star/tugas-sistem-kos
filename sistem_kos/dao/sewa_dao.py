from abc import ABC, abstractmethod
from typing import Optional

from model.sewa import Sewa


class SewaDAO(ABC):
    @abstractmethod
    def insert(self, sewa: Sewa) -> None: ...

    @abstractmethod
    def find_by_id(self, id_sewa: str) -> Optional[Sewa]: ...

    @abstractmethod
    def update_status(self, id_sewa: str, status: str) -> None: ...
