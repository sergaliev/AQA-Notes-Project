from base_api import BaseApi


class CreateNote(BaseApi):

    def create_note(self, json, token=None):
        endpoint = "api/notes"
        return self._request(
            method="POST",
            endpoint=endpoint,
            json=json,
            token=token
        )
