from api.base_api import BaseApi

class GetNotes(BaseApi):
    def __init__(self, token=None):
        self.token = token

    def get_notes(self):
        endpoint = "api/notes"
        return self._request(
            method="GET",
            endpoint=endpoint,
            token=self.token
        )

    def get_note(self, body=None):
        response = self.get_notes()
        all_notes = response.json()
        for n in all_notes:
            if n["content"] == body["content"] and n["title"] == body["title"]:
                return n
