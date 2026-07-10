import pytest

from src.main.api_tests.classes.api_manager import ApiManager
from src.main.api_tests.models.create_account_response import CreateAccountResponse
from src.main.api_tests.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api_tests.models.request_credit_request import RequestCreditRequest



@pytest.mark.api
class TestRequestCredit():
    def test_request_credit(
            self,
            api_manager: ApiManager,
            create_account_credit_fixture: CreateAccountResponse,
            request_credit_params: RequestCreditRequest,
            create_user_credit_request: CreateUserCreditRequest,
            request_credit_fixture: RequestCreditRequest,
    ):

        response = api_manager.user_steps.history_credit(create_user_credit_request)
        assert response.credits[0].amount == request_credit_fixture.amount, "Сумма кредита в инфо должна совпадать с запрашиваемой"