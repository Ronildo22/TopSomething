from fastapi import FastAPI

from app.router.item import router_items

app = FastAPI(
    title='TopSomething', description='TopSomething API', version='1.0.0'
)

app.include_router(router=router_items)
