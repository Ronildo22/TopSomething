from src.app.features.room.service.create_room import (
    validate_user_id_owner,
    validate_max_players
)
from .interface.create_room import CreateRoomInterface

from src.app.features.room.domain.schema.create_room import (
    ResponseSchema
)


class CreateRoomUseCase(CreateRoomInterface):

    def create_room(self, 
        user_id_owner: str, 
        max_players: int
    ) -> ResponseSchema:
        
        validate_user_id_owner(user_id_owner)
        validate_max_players(max_players)

        

        return ResponseSchema(
            cod_room='ROOM1234',
            message='Room created successfully',
        )
