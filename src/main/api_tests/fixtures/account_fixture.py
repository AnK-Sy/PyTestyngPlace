import pytest

from src.main.api_tests.classes.api_manager import ApiManager
from src.main.api_tests.generators.model_generator import RandomModelGenerator
from src.main.api_tests.models.create_account_response import CreateAccountResponse
from src.main.api_tests.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api_tests.models.create_user_request import CreateUserRequest
from src.main.api_tests.models.deposit_account_request import DepositAccountRequest
from src.main.api_tests.models.transfer_account_request import TransferAccountRequest

"""Создание счета"""
@pytest.fixture
def create_account_fixture(api_manager: ApiManager, create_user_request: CreateUserRequest):
    response = api_manager.user_steps.create_account(create_user_request)
    return response

@pytest.fixture
def create_account_credit_fixture(api_manager: ApiManager, create_user_credit_request: CreateUserRequest):
    response = api_manager.user_steps.create_account(create_user_credit_request)
    return response


@pytest.fixture
def create_alien_account_fixture(
        api_manager: ApiManager,
):
    user_request = CreateUserRequest(**RandomModelGenerator.generate(CreateUserRequest))
    api_manager.admin_steps.create_user(user_request)
    response = api_manager.user_steps.create_account(user_request)
    return response



"""Пополнение счета"""
@pytest.fixture
def deposit_account_fixture(
        api_manager: ApiManager,
        create_user_request: CreateUserRequest,
        deposit_account_params: DepositAccountRequest
):
    response = api_manager.user_steps.deposit_account(deposit_account_params, create_user_request)
    return response









