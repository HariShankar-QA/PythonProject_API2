def test_get_user(client):
    response = client.request("GET", "/users/1")
    assert response.status_code == 200


def test_post_user(client):
    payload = {"firstName": "Hari"}
    response = client.request("POST", "/users/add", payload)
    assert response.status_code == 201


def test_put_user(client):
    payload = {"lastName": "Updated"}
    response = client.request("PUT", "/users/1", payload)
    assert response.status_code == 200


def test_patch_user(client):
    payload = {"age": 55}
    response = client.request("PATCH", "/users/1", payload)
    assert response.status_code == 200


def test_delete_user(client):
    response = client.request("DELETE", "/users/1")
    assert response.status_code == 200
