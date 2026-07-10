import pytest

from src.main.api_tests.classes.api_manager import ApiManager
from src.main.api_tests.fixtures.api_fixture import api_manager
from src.main.api_tests.models.create_user_response import CreateUserResponse


@pytest.mark.api
class TestDeleteUserId:

    def test_delete_user_id(self, api_manager: ApiManager, create_user_response: CreateUserResponse):

        response1 = api_manager.admin_steps.delete_user(create_user_response.id)
        assert response1.status_code == 200, "Response code should be 200"
