from fastapi import FastAPI

from app.features.room.router.create_room import router_room

app = FastAPI(
    title='TopSomething', description='TopSomething API', version='1.0.0'
)

app.include_router(router=router_room)
