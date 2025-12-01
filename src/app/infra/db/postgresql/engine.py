from sqlalchemy import create_engine

from app.enviroment.settings import Settings

engine = create_engine(
    url=Settings().DATABASE_URL,
    echo=False,  # logs do SQL
    future=True,
)
