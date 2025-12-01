from pydantic import BaseModel


class ItemSchema(BaseModel):
    id: int
    name: str
    description: str | None = None


class ResponseSchema(BaseModel):
    message: str
