from abc import ABC, abstractmethod

from app.features.room.domain.schema.create_room import ResponseSchema


class CreateRoomInterface(ABC):

    @abstractmethod
    def create_room(self, 
        user_id_owner: str, 
        max_players: int
    ) -> ResponseSchema:
        pass
