from api.base_api import BaseApi


class Registration(BaseApi):

    def registration(self, email, password, username):
        endpoint = 'api/register'
        user_data = {"email": email, "password": password, "username": username}
        return self._request(
            method="POST",
            endpoint=endpoint,
            json=user_data
        )
