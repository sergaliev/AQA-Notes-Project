import pytest

from auth.authorization import Authorization
from notes.create_note import CreateNote
from notes.delete_note import DeleteNote
from notes.get_notes import GetNotes
from auth.registration import Registration
from utils.utils import payload_registration, payload_for_creation_note, payload_auth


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
    token = obj_auth.get_token(json=payload_auth())
    return token


@pytest.fixture
def note_id(obj_create_note, obj_get_notes, obj_delete_note, token):
    body = payload_for_creation_note(title='Note id')
    obj_create_note.create_note(json=body)
    note = obj_get_notes.get_note(body=body)
    created_id = note["id"]

    yield created_id

    cleanup = DeleteNote(token)
    cleanup.delete_note(note_id=created_id)


@pytest.fixture
def teardown_note(obj_delete_note):
    list_note_id = []
    yield list_note_id
    for n_id in list_note_id:
        obj_delete_note.delete_note(note_id=n_id)


@pytest.fixture
def registered_user(obj_registration):
    body = payload_registration(email="sample@gmail.com", password="sample", username="Simple")
    obj_registration.registration(body)
    return body


@pytest.fixture
def other_user_token(registered_user, obj_auth):
    other_user_token = obj_auth.get_token(payload_auth(
        email=registered_user["email"],
        password=registered_user["password"]
    ))
    return other_user_token
