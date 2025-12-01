from http import HTTPStatus

from fastapi import APIRouter

from app.domain.schema.item import ItemSchema, ResponseSchema

router_items = APIRouter(prefix='/items', tags=['Items'])


@router_items.post(
    '/create',
    summary='Create an Item',
    description='Create an item with id, name, and optional description.',
    status_code=HTTPStatus.CREATED,
    response_model=ResponseSchema,
)
def create_item(item: ItemSchema):
    return ResponseSchema(message=f'Item created with id: {item.id}')
