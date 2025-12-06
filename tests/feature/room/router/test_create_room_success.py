from http import HTTPStatus


def test_create_room_given_valid_data_response_201(fastapi_client):
    response = fastapi_client.post(
        '/room/create',
        json={
            'user_id_owner': 'owner123',
            'max_players': 4,
        },
    )

    assert response.status_code == HTTPStatus.CREATED


def test_create_room_given_valid_data_response_json(fastapi_client):
    response = fastapi_client.post(
        '/room/create',
        json={
            'user_id_owner': 'owner123',
            'max_players': 4,
        },
    )

    assert response.json() == {
        'cod_room': 'ROOM1234',
        'message': 'Room created successfully',
    }
