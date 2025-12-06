from pydantic import BaseModel


class CreateRoomSchema(BaseModel):
    user_id_owner: str
    max_players: int


class ResponseSchema(BaseModel):
    cod_room: str
    message: str


class ErrorResponseSchema(BaseModel):
    detail: str
    code: int
