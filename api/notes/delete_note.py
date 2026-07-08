from api.base_api import BaseApi

class DeleteNote(BaseApi):
    def __init__(self, token=None):
        self.token = token

    def delete_note(self, note_id=None):
        endpoint = f"api/notes"
        return self._request(
            method="DELETE",
            endpoint=endpoint,
            token=self.token,
            note_id=note_id
        )
