import pytest

from src.main.api_tests.classes.api_manager import ApiManager
from src.main.api_tests.models.create_account_response import CreateAccountResponse
from src.main.api_tests.models.create_user_request import CreateUserRequest



@pytest.mark.api
class TestTransactionsIdAccount:
    def test_transactions_id_account(
            self,
            api_manager: ApiManager,
            create_user_request: CreateUserRequest,
            create_account_fixture: CreateAccountResponse,
    ):

        response = api_manager.user_steps.transactions_info(create_account_fixture.id, create_user_request)
        assert response.id == create_account_fixture.id, "id в запросе и в ответе должен совпадать"
        assert response.balance == 0, "Баланс должен быть равен нулю"
