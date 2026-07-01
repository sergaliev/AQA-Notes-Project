import pytest

from authorization import Authorization
from notes.create_note import CreateNote
from notes.delete_note import DeleteNote
from notes.get_notes import GetNotes
from registration import Registration
from utils.utils import payload_registration, payload_for_creation_note, payload_auth


@pytest.fixture
def obj_create_note():
    return CreateNote()


@pytest.fixture
def obj_get_notes():
    return GetNotes()


@pytest.fixture
def obj_delete_note():
    return DeleteNote()


@pytest.fixture
def obj_registration():
    return Registration()


@pytest.fixture
def obj_auth():
    return Authorization()


@pytest.fixture
def token(obj_auth):
    token = obj_auth.get_token(payload_auth())
    return token


@pytest.fixture
def invalid_token(token):
    invalid_token = token + "invalid"
    return invalid_token


@pytest.fixture
def note_id(obj_create_note, obj_get_notes, token):
    body = payload_for_creation_note(title='Note id')
    obj_create_note.create_note(json=body, token=token)
    note = obj_get_notes.get_note(body=body, token=token)
    note_id = note["id"]
    return note_id

# @pytest.fixture()
# def example(obj_get_notes,token):
#     note = obj_get_notes.get_note()
#     note_id = note["id"]

@pytest.fixture
def teardown_note(obj_delete_note, token):
    list_note_id = []
    yield list_note_id
    for n_id in list_note_id:
        obj_delete_note.delete_note(note_id=n_id, token=token)


@pytest.fixture
def registered_user(obj_registration):
    body = payload_registration(email="sample@gmail.com", password="sample", username="Simple")
    obj_registration.registration(body)
    return body

@pytest.fixture
def other_note_id(
        registered_user,
        obj_auth,
        obj_create_note,
        obj_get_notes,
):
    token = obj_auth.get_token(payload_auth(
        email=registered_user["email"],
        password=registered_user["password"]
    ))
    body = payload_for_creation_note(title="Other user note")
    obj_create_note.create_note(body, token=token)
    note = obj_get_notes.get_note(body=body, token=token)
    return note["id"]