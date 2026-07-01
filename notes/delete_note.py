from base_api import BaseApi

class DeleteNote(BaseApi):

    def delete_note(self, note_id=None, token=None):
        endpoint = f"api/notes/{note_id}"
        return self._request(
            method="DELETE",
            endpoint=endpoint,
            token=token
        )
