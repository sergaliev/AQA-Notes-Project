import uuid

def payload_auth(email="example@gmail.com", password="example"):
    return {"email": email, "password": password}

def payload_registration(email=None, password=None, username=None):
    unique = uuid.uuid4().hex[:8]
    return {
        "email": email if email is not None else f"{unique}@gmail.com",
        "password": password if password is not None else "test123",
        "username": username if username is not None else f"user_{unique}"
    }

def payload_for_creation_note(content="Example-content", title="Example-Title"):
    return {"content": content, "title": title}
