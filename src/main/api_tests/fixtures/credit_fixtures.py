import pytest

from src.main.api_tests.classes.api_manager import ApiManager
from src.main.api_tests.models.create_user_request import CreateUserRequest
from src.main.api_tests.models.request_credit_request import RequestCreditRequest
from src.main.api_tests.models.create_account_response import CreateAccountResponse



@pytest.fixture
def request_credit_fixture(
        api_manager: ApiManager,
        create_user_credit_request: CreateUserRequest,
        create_account_credit_fixture: CreateAccountResponse,
        request_credit_params: RequestCreditRequest
):
    response = api_manager.user_steps.request_credit(request_credit_params, create_user_credit_request)
    return response
