from fastapi import APIRouter, HTTPException

from src.app.features.room.domain.schema.create_room import (
    CreateRoomSchema,
    ErrorResponseSchema,
    ResponseSchema,
)

from src.app.features.room.use_case.create_room import CreateRoomUseCase


router_room = APIRouter(prefix='/room', tags=['Room'])

@router_room.post(
    '/create',
    summary='Create Room',
    description='Create a new room for players to join',
    status_code=201,
    response_model=ResponseSchema,
    responses={
        422: {'model': ErrorResponseSchema, 'description': 'Validation Error'}
    },
)
def router_create_room(create_room_dto: CreateRoomSchema):
    create_room_dto.user_id_owner

    try:
        return CreateRoomUseCase().create_room(
            **create_room_dto.model_dump()
        )
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
