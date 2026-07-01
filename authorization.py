from base_api import BaseApi
from utils.utils import payload_auth


class Authorization(BaseApi):

    def authorization(self, json):
        endpoint = "api/login"
        return self._request(
            method="POST",
            endpoint=endpoint,
            json=json
        )

    def get_token(self, json=None):
        response = self.authorization(json=json)
        token = f"Bearer {response.json()["token"]}"
        return token
