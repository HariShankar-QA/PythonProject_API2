import requests
from config.config import BASE_URL

class APIClient:

    def request(self, method, endpoint, payload=None):
        url = f"{BASE_URL}{endpoint}"
        return requests.request(method, url, json=payload)
