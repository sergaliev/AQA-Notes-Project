def payload_auth(email="example@gmail.com", password="example"):
    return {"email": email, "password": password}

def payload_registration(email=None, password=None, username=None):
    return {"email": email, "password": password, "username": username}

def payload_for_creation_note(content="Example-content", title="Example-Title"):
    return {"content": content, "title": title}
