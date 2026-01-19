import requests


class AuthClient:
    def __init__(self, base_url, username, password):
        self.base_url = base_url
        self.username = username
        self.password = password

    def register(self):
        """
        Register a new user (POST request)
        """
        url = self.base_url + "/register"
        payload = {
            "username": self.username,
            "password": self.password
        }

        response = requests.post(url, json=payload)

        # Registration may fail if user already exists — that's OK
        if response.status_code not in (200, 201):
            print("Register response:", response.text)

    def login(self):
        """
        Login and get authentication token
        """
        url = self.base_url + "/login"

        response = requests.post(
            url,
            auth=(self.username, self.password)
        )

        if response.status_code != 200:
            print("LOGIN FAILED")
            print("Status Code:", response.status_code)
            print("Response Text:", response.text)
            raise Exception("Login API failed")

        try:
            data = response.json()
        except Exception:
            print("Response is not JSON:", response.text)
            raise

        return data["token"]
