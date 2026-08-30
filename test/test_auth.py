from utils.utils import payload_registration, payload_auth


class TestAuth:
    def test_registration(self, obj_registration):
        body = payload_registration()
        response = obj_registration.registration(**body)
        assert response.status_code == 201, f"Ожидали: 201, Получили: {response.status_code}"
        assert response.json()["message"] == "Успешная регистрация!", (
            f"Ожидали: Успешная регистрация!, Получили: {response.json()["message"]}"
        )

    def test_registration_with_invalid_password(self, obj_registration):
        body = payload_registration(password="")
        response = obj_registration.registration(**body)
        assert response.status_code == 400, f"Ожидали: 400, Получили: {response.status_code}"

    def test_registration_with_registered_email(self, obj_registration, registered_user):
        body = registered_user
        response = obj_registration.registration(**body)
        assert response.status_code == 409, f"Ожидали: 409, Получили {response.status_code}"
        assert response.json()["message"] == "Пользователь с таким email уже существует", (
            f"Ожидали: Пользователь с таким email уже существует, Получили: {response.json()["message"]}"
        )

    def test_authorization(self, obj_auth):
        body = payload_auth()
        response = obj_auth.authorization(**body)
        assert response.status_code == 200, f"Ожидали: 200, Получили: {response.status_code}"
        token = response.json()["token"]
        assert token, "Токен не должен быть пустым"
        assert isinstance(token, str), "Токен должен быть строкой"

    def test_authorization_with_invalid_password(self, obj_auth):
        body = payload_auth(password="")
        response = obj_auth.authorization(**body)
        assert response.status_code == 401, f"Ожидали: 401, Получили: {response.status_code}"
        assert response.json()["message"] == "Ошибка авторизации... Пожалуйста, проверь почту или пароль", (
            f"Ожидали: Ошибка авторизации... Пожалуйста, проверь почту или пароль, Получили: {response.json()["message"]}"
        )
