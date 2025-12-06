from datetime import datetime, timezone
from enum import Enum
from uuid import uuid4

from sqlalchemy import (
    CHAR,
    BigInteger,
    Boolean,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
)
from sqlalchemy import (
    Enum as SAEnum,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, registry, relationship

mapper_registry = registry()


class PlayerStatusEnum(str, Enum):
    online = 'online'
    offline = 'offline'
    playing = 'playing'
    idle = 'idle'


@mapper_registry.mapped_as_dataclass
class Player:
    __tablename__ = 'player'

    id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid4, init=False
    )
    username: Mapped[str] = mapped_column(
        String(20), unique=True, nullable=False
    )
    password: Mapped[str] = mapped_column(String(30), nullable=True)
    is_guest: Mapped[bool] = mapped_column(
        Boolean, default=False, nullable=False
    )
    total_votes_received: Mapped[int] = mapped_column(
        Integer, default=0, nullable=False
    )
    total_games: Mapped[int] = mapped_column(
        Integer, default=0, nullable=False
    )
    total_wins: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    status: Mapped[PlayerStatusEnum] = mapped_column(
        SAEnum(PlayerStatusEnum),
        default=PlayerStatusEnum.offline,
        nullable=False,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.now(timezone.utc), nullable=False
    )

    player_contact = relationship('PlayerContact', back_populates='player')
    room_player = relationship('RoomPlayer', back_populates='player')


@mapper_registry.mapped_as_dataclass
class PlayerContact:
    __tablename__ = 'player_contact'

    __table_args__ = (
        Index('uix_player_id_email', 'fk_player_id', 'email', unique=True),
    )

    id: Mapped[int] = mapped_column(
        BigInteger, primary_key=True, autoincrement=True
    )
    fk_player_id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey('player.id'), nullable=False
    )
    email: Mapped[str] = mapped_column(
        String(150), unique=True, nullable=False
    )
    is_primary: Mapped[bool] = mapped_column(
        Boolean, default=True, nullable=False
    )

    player = relationship('Player', back_populates='player_contact')


class RoomStatusEnum(str, Enum):
    private = 'private'
    public = 'public'


@mapper_registry.mapped_as_dataclass
class Room:
    __tablename__ = 'room'

    code: Mapped[str] = mapped_column(CHAR(8), primary_key=True)
    status: Mapped[RoomStatusEnum] = mapped_column(
        SAEnum(RoomStatusEnum), nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.now(timezone.utc), nullable=False
    )

    room_player = relationship('RoomPlayer', back_populates='room')


@mapper_registry.mapped_as_dataclass
class RoomPlayer:
    __tablename__ = 'room_player'

    id: Mapped[int] = mapped_column(
        BigInteger, primary_key=True, autoincrement=True
    )
    fk_room_code: Mapped[str] = mapped_column(
        CHAR(8), ForeignKey('room.code'), nullable=False
    )
    fk_player_id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey('player.id'), nullable=False
    )
    is_owner: Mapped[bool] = mapped_column(
        Boolean, default=False, nullable=False
    )
    joined_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.now(timezone.utc), nullable=False
    )

    room = relationship('Room', back_populates='room_player')
    player = relationship('Player', back_populates='room_player')
