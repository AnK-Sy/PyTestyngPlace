import pytest

from src.main.api_tests.classes.api_manager import ApiManager
from src.main.api_tests.models.create_user_response import CreateUserResponse


@pytest.mark.api
class TestInfoUsers:

    def test_info_users(self, api_manager: ApiManager, create_user_response: CreateUserResponse):

        users = api_manager.admin_steps.info_user()
        assert any(user.id == create_user_response.id for user in users)

