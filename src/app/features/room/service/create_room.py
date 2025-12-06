from app.features.room.repository.repository import RepositoryRoom


MAX_PLAYERS_ALLOWED = 5

def validate_user_id_owner(
    user_id_owner: str
) -> bool:

    retrieved = RepositoryRoom().exist_user_id_(user_id_owner)

    if not retrieved:
        raise ValueError(
            'User ID owner does not exist'
        )

    return True


def validate_max_players(
    max_players: int
) -> bool:

    if max_players >= MAX_PLAYERS_ALLOWED:
        raise ValueError(
            'Maximum players must be greater than 5'
        )

    return True
