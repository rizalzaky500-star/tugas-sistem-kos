from abc import ABC, abstractmethod


class LaporanGenerator(ABC):
    """Kontrak: apa pun formatnya, generator menerima data lalu menulisnya ke file."""

    @abstractmethod
    def generate(self, data: dict, path: str) -> None:
        ...
