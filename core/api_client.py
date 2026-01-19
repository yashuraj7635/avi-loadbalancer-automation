import requests


class APIClient:
    def __init__(self, base_url, token):
        self.base_url = base_url
        self.headers = {
            "Authorization": f"Bearer {token}"
        }

    def get(self, endpoint):
        """
        Generic GET request
        """
        response = requests.get(
            self.base_url + endpoint,
            headers=self.headers
        )
        return response.json()

    def put(self, endpoint, payload):
        """
        Generic PUT request
        """
        response = requests.put(
            self.base_url + endpoint,
            headers=self.headers,
            json=payload
        )
        return response.json()
