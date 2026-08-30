from api.base_api import BaseApi


class CreateNote(BaseApi):
    def __init__(self, token=None):
        self.token = token

    def create_note(self, content, title):
        endpoint = "api/notes"
        note_data = {"content": content, "title": title}
        return self._request(
            method="POST",
            endpoint=endpoint,
            json=note_data,
            token=self.token
        )
