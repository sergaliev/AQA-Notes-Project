from api.base_api import BaseApi


class CreateNote(BaseApi):
    def __init__(self, token=None):
        self.token = token

    def create_note(self, json):
        endpoint = "api/notes"
        return self._request(
            method="POST",
            endpoint=endpoint,
            json=json,
            token=self.token
        )
