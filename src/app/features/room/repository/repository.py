from .interface.repository import RepositoryRoomInterface

from src.app.infra.db.postgresql import engine

from sqlalchemy.orm import Session
from app.infra.db.postgresql.models import Player


class RepositoryRoom(RepositoryRoomInterface):


    def exist_user_id_(self, user_id_owner: str) -> bool:
        
        with Session(engine) as session:

            retrieved = session.query(Player).filter(
                Player.id == user_id_owner
            ).first()

            if retrieved is not None:
                return True
            else:
                return False
