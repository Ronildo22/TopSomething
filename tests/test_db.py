from app.infra.db.postgresql.models import Player, PlayerStatusEnum


def test_db(session_postgresql):
    new_player = Player(username='testuser', password='testpass')
    print(new_player)

    session_postgresql.add(new_player)
    session_postgresql.commit()

    retrieved_player = (
        session_postgresql.query(Player).filter_by(username='testuser').first()
    )
    assert retrieved_player is not None
    assert retrieved_player.username == 'testuser'
    assert retrieved_player.status == PlayerStatusEnum.offline
