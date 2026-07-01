import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest


@pytest.mark.api
class TestDeleteAllUsers():
    @pytest.mark.parametrize(
        "create_user_request",
        [CreateUserRequest(**RandomModelGenerator.generate(CreateUserRequest))]
    )
    def test_delete_all_users(self, api_manager: ApiManager, create_user_request: CreateUserRequest):
        api_manager.admin_steps.create_user(create_user_request)
        response = api_manager.admin_steps.delete_users()
        assert response.status_code == 200
