from api.base_api import BaseApi


class Registration(BaseApi):

    def registration(self, json):
        endpoint = 'api/register'
        return self._request(
            method="POST",
            endpoint=endpoint,
            json=json
        )
