import pytest

from src.main.api_tests.classes.api_manager import ApiManager


@pytest.mark.api
class TestDeleteAllUsers():

    def test_delete_all_users(self, api_manager: ApiManager):

        response = api_manager.admin_steps.delete_users()
        assert response.status_code == 200, f"Response code should be 200"
