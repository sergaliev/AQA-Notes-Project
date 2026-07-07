from utils.utils import payload_for_creation_note


class TestNotes:
    def test_get_notes(self, obj_get_notes):
        response = obj_get_notes.get_notes()
        assert response.status_code == 200, f"Ожидали: 200, Получили: {response.status_code}"
        all_notes = response.json()
        assert isinstance(all_notes, list), "Ответ должен быть списком"
        assert len(all_notes) > 0, "Список заметок не должен быть пустым"

    def test_get_notes_without_token(self, obj_get_notes):
        obj_get_notes.token = None
        response = obj_get_notes.get_notes()
        assert response.status_code == 401, f"Ожидали 401, Получили: {response.status_code}"
        assert response.json()["message"] == "Token is missing!", (
            f"Ожидали: Token is missing!"
            f"Получили: {response.json()["message"]}"
        )

    def test_get_notes_with_invalid_token(self, obj_get_notes):
        obj_get_notes.token = "Bearer "
        response = obj_get_notes.get_notes()
        assert response.status_code == 403, f"Ожидали: 403, Получили: {response.status_code}"
        assert response.json()["message"] == "Token is invalid or expired!", (
            f"Ожидали: Token is invalid or expired!"
            f"Получили: {response.json()["message"]}"
        )

    def test_create_note(self, obj_create_note, obj_get_notes, teardown_note):
        body = payload_for_creation_note(content="Creating note 1", title="Created note")
        response = obj_create_note.create_note(body)
        note = obj_get_notes.get_note(body=body)
        teardown_note.append(note["id"])
        assert response.status_code == 201, f"Ожидали: 201, Получили: {response.status_code}"
        assert response.json()["message"] == "Заметка создана!", (
            f"Ожидали: Заметка создана!"
            f"Получили: {response.json()["message"]}"
        )

    def test_create_note_without_token(self, obj_create_note):
        obj_create_note.token = None
        body = payload_for_creation_note("1", "2")
        response = obj_create_note.create_note(body)
        assert response.status_code == 401, f"Ожидали: 401, Получили: {response.status_code}"
        assert response.json()["message"] == "Token is missing!", (
            f"Ожидали: Token is missing!"
            f"Получили: {response.json()["message"]}"
        )

    def test_create_note_with_invalid_token(self, obj_create_note):
        obj_create_note.token = "Bearer "
        body = payload_for_creation_note("1337", "Leet")
        response = obj_create_note.create_note(body)
        assert response.status_code == 403, f"Ожидали: 403, Получили: {response.status_code}"
        assert response.json()["message"] == "Token is invalid or expired!", (
            f"Ожидали: Token is invalid or expired!"
            f"Получили: {response.json()["message"]}"
        )

    def test_delete_note(self, obj_delete_note, note_id):
        response = obj_delete_note.delete_note(note_id=note_id)
        assert response.status_code == 200, f"Ожидали: 200, Получили: {response.status_code}"
        assert response.json()["message"] == "Note deleted!", (
            f"Ожидали: Note deleted!"
            f"Получили: {response.json()["message"]}"
        )
        deleted_response = obj_delete_note.delete_note(note_id=note_id)
        assert deleted_response.status_code == 404, f"Ожидали: 404, Получили: {response.status_code}"

    def test_delete_note_without_token(self, obj_delete_note, note_id):
        obj_delete_note.token = None
        response = obj_delete_note.delete_note(note_id=note_id)
        assert response.status_code == 401, f"Ожидали: 401, Получили: {response.status_code}"
        assert response.json()["message"] == "Token is missing!", (
            f"Ожидали: Token is missing!"
            f"Получили: {response.json()["message"]}"
        )

    def test_delete_note_with_invalid_token(self, obj_delete_note, note_id):
        obj_delete_note.token = "Bearer "
        response = obj_delete_note.delete_note(note_id=note_id)
        assert response.status_code == 403, f"Ожидали: 403, Получили: {response.status_code}"
        assert response.json()["message"] == "Token is invalid or expired!", (
            f"Ожидали: Token is invalid or expired!"
            f"Получили: {response.json()["message"]}"
        )

    def test_delete_other_users_note(self, obj_delete_note, note_id, other_user_token):
        obj_delete_note.token = other_user_token
        response = obj_delete_note.delete_note(note_id=note_id)
        assert response.status_code == 409, f"ожидали 409, получили {response.status_code}"
        assert response.json()["message"] == "Not authorized to delete this note!", (
            f"Ожидали: Not authorized to delete this note!"
            f"Получили: {response.json()["message"]}"
        )
