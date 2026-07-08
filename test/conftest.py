import pytest

from api.users.authorization import Authorization
from api.notes.create_note import CreateNote
from api.notes.delete_note import DeleteNote
from api.notes.get_notes import GetNotes
from api.users.registration import Registration
from utils.utils import payload_registration, payload_for_creation_note


@pytest.fixture
def obj_create_note(token):
    return CreateNote(token)


@pytest.fixture
def obj_get_notes(token):
    return GetNotes(token)


@pytest.fixture
def obj_delete_note(token):
    return DeleteNote(token)


@pytest.fixture
def obj_registration():
    return Registration()


@pytest.fixture
def obj_auth():
    return Authorization()


@pytest.fixture
def token(obj_auth):
    token = obj_auth.get_token(email="example@gmail.com", password="example")
    return token


@pytest.fixture
def note_id(obj_create_note, obj_get_notes):
    body = payload_for_creation_note(title='Note id')
    obj_create_note.create_note(json=body)
    note = obj_get_notes.get_note(body=body)
    note_id = note["id"]
    return note_id


@pytest.fixture
def teardown_note(obj_delete_note, token):
    list_note_id = []
    yield list_note_id
    cleanup_delete = DeleteNote(token)
    for n_id in list_note_id:
        cleanup_delete.delete_note(note_id=n_id)


@pytest.fixture
def setup_teardown_note(note_id, teardown_note):
    teardown_note.append(note_id)
    return note_id


@pytest.fixture
def registered_user(obj_registration):
    body = payload_registration(email="sample@gmail.com", password="sample", username="Simple")
    obj_registration.registration(body)
    return body


@pytest.fixture
def other_user_token(registered_user, obj_auth):
    other_user_token = obj_auth.get_token(
        email=registered_user["email"],
        password=registered_user["password"]
    )
    return other_user_token
