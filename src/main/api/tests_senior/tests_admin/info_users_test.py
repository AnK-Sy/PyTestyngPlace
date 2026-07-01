import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest



@pytest.mark.api
class TestInfoUsers:

    @pytest.mark.parametrize(
        "create_user_request",
        [CreateUserRequest(**RandomModelGenerator.generate(CreateUserRequest))]
    )
    def test_info_users(self, api_manager: ApiManager, create_user_request: CreateUserRequest):

        created_user = api_manager.admin_steps.create_user(create_user_request)

        users = api_manager.admin_steps.info_user()
        assert any(user.id == created_user.id for user in users)

