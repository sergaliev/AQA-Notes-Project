from base_api import BaseApi
from utils.utils import payload_registration


class Registration(BaseApi):

    def registration(self, json):
        endpoint = 'api/register'
        return self._request(
            method="POST",
            endpoint=endpoint,
            json=json
        )
