from api.base_api import BaseApi


class Authorization(BaseApi):

    def authorization(self, email=None, password=None):
        endpoint = "api/login"
        user_data = {"email": email, "password": password}
        return self._request(
            method="POST",
            endpoint=endpoint,
            json=user_data
        )

    def get_token(self, email=None, password=None):
        response = self.authorization(email, password)
        token = f"Bearer {response.json()["token"]}"
        return token
