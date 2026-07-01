import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.request_credit_request import RequestCreditRequest



@pytest.mark.api
class TestRequestCredit():
    def test_request_credit(self, api_manager: ApiManager, create_user_credit_request: CreateUserCreditRequest):
        response = api_manager.user_steps.create_account(create_user_credit_request)

        first_account_id = response.id
        request_credit_request = RequestCreditRequest(accountId=first_account_id, amount=10000, termMonths=12)
        api_manager.user_steps.request_credit(request_credit_request, create_user_credit_request)

        response = api_manager.user_steps.history_credit(create_user_credit_request)

        assert response.credits[0].amount == 10000