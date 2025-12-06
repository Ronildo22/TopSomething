from abc import ABC, abstractmethod


class RepositoryRoomInterface(ABC):
    
    @abstractmethod
    def exist_user_id_(self, user_id_owner: str) -> bool:
        pass
