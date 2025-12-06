from http import HTTPStatus


def test_create_room_given_invalid_data_response_422(fastapi_client):
    response = fastapi_client.post(
        '/room/create',
        json={
            'user_id_owner': 'owner123',
            'max_players': 6, # Invalid: exceeds maximum allowed
        },
    )

    assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY
