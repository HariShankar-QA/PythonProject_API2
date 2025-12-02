import pytest
from utils.read_json import load_json

post_data = load_json("post_user_data.json")
put_data = load_json("put_user_data.json")
patch_data = load_json("put_user_data.json")  # can also create separate patch data if needed

@pytest.mark.parametrize("payload", post_data)
def test_post_user(client, payload):
    response = client.request("POST", "/users/add", payload)
    assert response.status_code == 201
    data = response.json()
    assert data["firstName"] == payload["firstName"]

@pytest.mark.parametrize("payload", put_data)
def test_put_user(client, payload):
    response = client.request("PUT", "/users/1", payload)
    assert response.status_code == 200
    data = response.json()
    assert data["lastName"] == payload.get("lastName")

@pytest.mark.parametrize("payload", patch_data)
def test_patch_user(client, payload):
    response = client.request("PATCH", "/users/1", payload)
    assert response.status_code == 200
    data = response.json()
    if "age" in payload:
        assert data["age"] == payload["age"]

def test_get_user(client):
    response = client.request("GET", "/users/1")
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert data["id"] == 1

def test_delete_user(client):
    response = client.request("DELETE", "/users/1")
    assert response.status_code == 200
