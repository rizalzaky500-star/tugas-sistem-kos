from abc import ABC, abstractmethod
from typing import List, Optional

from model.user import User


class UserDAO(ABC):
    @abstractmethod
    def find_by_username(self, username: str) -> Optional[User]: ...

    @abstractmethod
    def find_by_id(self, id_user: str) -> Optional[User]: ...

    @abstractmethod
    def find_all(self) -> List[User]: ...

    @abstractmethod
    def insert(self, user: User) -> None: ...

    @abstractmethod
    def delete(self, id_user: str) -> None: ...
