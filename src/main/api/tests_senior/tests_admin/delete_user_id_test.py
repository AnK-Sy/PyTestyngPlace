import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest


@pytest.mark.api
class TestDeleteUserId:

    @pytest.mark.parametrize(
        "create_user_request",
        [CreateUserRequest(**RandomModelGenerator.generate(CreateUserRequest))]
    )
    def test_delete_user_id(self, api_manager: ApiManager, create_user_request: CreateUserRequest):

        response = api_manager.admin_steps.create_user(create_user_request)

        response1 = api_manager.admin_steps.delete_user(response.id)

        assert response1.status_code == 200
