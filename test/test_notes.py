from utils.utils import payload_for_creation_note, payload_registration, payload_auth


class TestNotes:
    def test_registration(self, obj_registration):
        body = payload_registration(email="te3st@mail.ru", password="test123", username="T1234")
        response = obj_registration.registration(body)
        assert response.status_code == 201, f"ожидали 201, получили {response.status_code}"

    def test_registration_with_invalid_password(self, obj_registration):
        body = payload_registration(email="t2004@gmail.com", password="", username="Sherlock99")
        response = obj_registration.registration(body)
        assert response.status_code == 400, f"ожидали 400, получили {response.status_code}"

    def test_registration_with_registered_email(self, obj_registration, registered_user):
        body = registered_user
        response = obj_registration.registration(body)
        assert response.status_code == 409, f"ожидали 409, получили {response.status_code}"

    def test_authorization(self, obj_auth):
        body = payload_auth(email="example@gmail.com", password="example")
        response = obj_auth.authorization(body)
        assert response.status_code == 200, f"ожидали 200, получили {response.status_code}"

    def test_authorization_with_invalid_password(self, obj_auth):
        body = payload_auth(email="example@gmail.com", password="123")
        response = obj_auth.authorization(body)
        assert response.status_code == 401, f"ожидали 401, получили {response.status_code}"

    def test_get_notes(self, obj_get_notes, token):
        response = obj_get_notes.get_notes(token=token)
        assert response.status_code == 200, f"ожидали 200, получили {response.status_code}"
        print(response.json())

    def test_get_notes_without_token(self, obj_get_notes):
        response = obj_get_notes.get_notes()
        assert response.status_code == 401, f"ожидали 401, получили {response.status_code}"
        print(response.json())

    def test_get_notes_with_invalid_token(self, obj_get_notes, invalid_token):
        response = obj_get_notes.get_notes(token=invalid_token)
        assert response.status_code == 403, f"ожидали 403, получили {response.status_code}"
        print(response.json())

    def test_create_note(self, obj_create_note, obj_get_notes, teardown_note, token):
        body = payload_for_creation_note(content="Creating note 1", title="Created note")
        response = obj_create_note.create_note(body, token=token)
        note = obj_get_notes.get_note(body=body, token=token)
        teardown_note.append(note["id"])
        assert response.status_code == 201, f"ожидали 201, получили {response.status_code}"
        print(response.json())

    def test_create_note_without_token(self, obj_create_note):
        body = payload_for_creation_note("1", "2")
        response = obj_create_note.create_note(body)
        assert response.status_code == 401, f"ожидали 401, получили {response.status_code}"
        print(response.json())

    def test_create_note_with_invalid_token(self, obj_create_note, invalid_token):
        body = payload_for_creation_note("1337", "Leet")
        response = obj_create_note.create_note(body, token=invalid_token)
        assert response.status_code == 403, f"ожидали 403, получили {response.status_code}"
        print(response.json())

    def test_delete_note(self, obj_delete_note, note_id, token):
        response = obj_delete_note.delete_note(note_id=note_id, token=token)
        assert response.status_code == 200, f"ожидали 200, получили {response.status_code}"
        print(response.json())

    def test_delete_note_without_token(self, obj_delete_note, note_id):
        response = obj_delete_note.delete_note(note_id=note_id)
        assert response.status_code == 401, f"ожидали 401, получили {response.status_code}"
        print(response.json())

    def test_delete_note_with_invalid_token(self, obj_delete_note, note_id, invalid_token):
        response = obj_delete_note.delete_note(note_id=note_id, token=invalid_token)
        assert response.status_code == 403, f"ожидали 403, получили {response.status_code}"
        print(response.json())

    def test_delete_other_users_note(self, obj_delete_note, token, other_note_id):
        response = obj_delete_note.delete_note(note_id=other_note_id, token=token)
        assert response.status_code == 409, f"ожидали 409, получили {response.status_code}"
        print(response.json())