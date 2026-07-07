from utils.utils import payload_registration, payload_auth


class TestAuth:
    def test_registration(self, obj_registration):
        body = payload_registration(email="te8t@mail.ru", password="test123", username="T128")
        response = obj_registration.registration(body)
        assert response.status_code == 201, f"ожидали 201, получили {response.status_code}"
        assert response.json()["message"] == "Успешная регистрация!", (
            f"Ожидали: Успешная регистрация!"
            f"Получили: {response.json()["message"]}"
        )

    def test_registration_with_invalid_password(self, obj_registration):
        body = payload_registration(email="t2004@gmail.com", password="", username="Sherlock99")
        response = obj_registration.registration(body)
        assert response.status_code == 400, f"ожидали 400, получили {response.status_code}"

    def test_registration_with_registered_email(self, obj_registration, registered_user):
        body = registered_user
        response = obj_registration.registration(body)
        assert response.status_code == 409, f"ожидали 409, получили {response.status_code}"
        assert response.json()["message"] == "Пользователь с таким email уже существует", (
            f"Ожидали: Пользователь с таким email уже существует"
            f"Получили: {response.json()["message"]}"
        )

    def test_authorization(self, obj_auth):
        body = payload_auth(email="example@gmail.com", password="example")
        response = obj_auth.authorization(body)
        assert response.status_code == 200, f"ожидали 200, получили {response.status_code}"
        token = response.json()["token"]
        assert token, "Токен не должен быть пустым"
        assert isinstance(token, str), "Токен должен быть строкой"

    def test_authorization_with_invalid_password(self, obj_auth):
        body = payload_auth(email="example@gmail.com", password="123")
        response = obj_auth.authorization(body)
        assert response.status_code == 401, f"ожидали 401, получили {response.status_code}"
        assert response.json()["message"] == "Ошибка авторизации... Пожалуйста, проверь почту или пароль", (
            f"Ожидали: Ошибка авторизации... Пожалуйста, проверь почту или пароль"
            f"Получили: {response.json()["message"]}"
        )
