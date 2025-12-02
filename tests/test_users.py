import pytest
from utils.read_json import load_json


def test_get_user(client):
    response = client.request("GET", "/users/1")
    assert response.status_code == 200

@pytest.mark.parametrize(
    "payload",
    load_json("data/post_user_data.json")
)
def test_post_user(client, payload):
    response = client.request("POST", "/users/add", payload)
    assert response.status_code == 201

@pytest.mark.parametrize(
    "payload",
    load_json("data/put_user_data.json")
)
def test_put_user(client, payload):
    response = client.request("PUT", "/users/1", payload)
    assert response.status_code == 200

@pytest.mark.parametrize(
    "payload",
    [
        {"lastName": "Patched1"},
        {"lastName": "Patched2"}
    ]
)
def test_patch_user(client, payload):
    response = client.request("PATCH", "/users/1", payload)
    assert response.status_code == 200

def test_delete_user(client):
    response = client.request("DELETE", "/users/1")
    assert response.status_code == 200
