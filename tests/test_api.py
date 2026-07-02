import requests

# NOTE: this suite originally targeted reqres.in, but reqres.in now
# requires a paid signup + API key for every request (it used to be
# fully free/keyless). Switched to jsonplaceholder.typicode.com, which
# is still a free, keyless fake REST API - no account needed.
BASE_URL = "https://jsonplaceholder.typicode.com"


class TestUsersAPI:
    def test_get_single_user_returns_200_and_expected_shape(self):
        response = requests.get(f"{BASE_URL}/users/2")
        assert response.status_code == 200

        body = response.json()
        assert body["id"] == 2
        assert "email" in body

    def test_get_nonexistent_user_returns_404(self):
        response = requests.get(f"{BASE_URL}/users/9999")
        assert response.status_code == 404

    def test_create_user_returns_201_and_echoes_payload(self):
        payload = {"name": "Marko", "job": "QA Engineer"}
        response = requests.post(f"{BASE_URL}/users", json=payload)

        assert response.status_code == 201
        body = response.json()
        assert body["name"] == payload["name"]
        assert body["job"] == payload["job"]
        assert "id" in body