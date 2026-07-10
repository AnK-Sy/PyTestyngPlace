from sqlite3.dbapi2 import paramstyle

import pytest

from src.main.api_tests.classes.api_manager import ApiManager
from src.main.api_tests.models.create_user_request import CreateUserRequest
from src.main.api_tests.models.login_user_request import LoginUserRequest



@pytest.mark.api
class TestUserLogin:

    @pytest.mark.parametrize("login_user_request", [LoginUserRequest(username="admin", password="123456")])
    def test_admin_login(self, api_manager: ApiManager, login_user_request: LoginUserRequest):

        response = api_manager.admin_steps.login_user(login_user_request)
        assert login_user_request.username == response.user.username, "Имя пользователя в запросе и ответе должно совпадать"
        assert response.user.role == "ROLE_ADMIN", "Роль пользователя в запросе и ответе должно совпадать"



    def test_login_user(self, api_manager: ApiManager, create_user_request: CreateUserRequest):

        response = api_manager.admin_steps.login_user(create_user_request)
        assert response.user.username == create_user_request.username, "Имя пользователя в запросе и ответе должно совпадать"
        assert response.user.role == "ROLE_USER", "Роль пользователя в запросе и ответе должно совпадать"




