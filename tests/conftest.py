import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.app import app
from app.infra.db.postgresql.engine import engine
from app.infra.db.postgresql.models import mapper_registry


@pytest.fixture
def fastapi_client():
    client = TestClient(app)
    return client


@pytest.fixture
def session_postgresql():
    mapper_registry.metadata.create_all(engine)

    with Session(engine) as session:
        yield session

    mapper_registry.metadata.drop_all(engine)
