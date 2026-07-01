from base_api import BaseApi

class GetNotes(BaseApi):

    def get_notes(self, token=None):
        endpoint = "api/notes"
        return self._request(
            method="GET",
            endpoint=endpoint,
            token=token
        )

    def get_note(self, body=None, token=None):
        response = self.get_notes(token=token)
        all_notes = response.json()
        return next(n for n in all_notes if n["content"] == body["content"] and n["title"] == body["title"])
