import random

import pytest

from src.main.api_tests.models import request_credit_request
from src.main.api_tests.models.create_account_response import CreateAccountResponse
from src.main.api_tests.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api_tests.models.create_user_request import CreateUserRequest
from src.main.api_tests.models.deposit_account_request import DepositAccountRequest
from src.main.api_tests.models.repay_credit_request import RepayCreditRequest
from src.main.api_tests.models.request_credit_request import RequestCreditRequest
from src.main.api_tests.models.request_credit_response import RequestCreditResponse
from src.main.api_tests.models.transfer_account_request import TransferAccountRequest


@pytest.fixture
def deposit_account_params(request, create_account_fixture):
    return DepositAccountRequest(
        accountId=create_account_fixture.id,
        amount=random.randint(1001, 9999),
    )


@pytest.fixture
def deposit_account_params_invalid(request, create_account_fixture):
    return DepositAccountRequest(
        accountId=create_account_fixture.id,
        amount=random.choice([
            random.randint(-10000, 499),
            random.randint(10001, 1000000)
        ]),
    )




@pytest.fixture
def transfer_account_params(
        create_user_request: CreateUserRequest,
        deposit_account_params: DepositAccountRequest,
        create_alien_account_fixture: CreateAccountResponse
):
    transfer_account_request = TransferAccountRequest(
        fromAccountId=deposit_account_params.accountId,
        toAccountId=create_alien_account_fixture.id,
        amount = deposit_account_params.amount
    )
    return transfer_account_request



@pytest.fixture
def transfer_account_params_invalid(
        create_user_request: CreateUserRequest,
        deposit_account_params_invalid: DepositAccountRequest,
        create_alien_account_fixture: CreateAccountResponse
):
    transfer_account_request = TransferAccountRequest(
        fromAccountId=deposit_account_params_invalid.accountId,
        toAccountId=create_alien_account_fixture.id,
        amount = deposit_account_params_invalid.amount
    )
    return transfer_account_request



@pytest.fixture
def request_credit_params(
        create_user_request: CreateUserRequest,
        create_account_credit_fixture: CreateAccountResponse
):
    request_credit_request = RequestCreditRequest(
        accountId=create_account_credit_fixture.id,
        amount=random.randint(5001, 14999),
        termMonths=12
    )
    return request_credit_request



@pytest.fixture
def repay_credit_params(
        create_user_request: CreateUserRequest,
        create_account_credit_fixture: CreateAccountResponse,
        request_credit_params: RequestCreditRequest,
        create_user_credit_request: CreateUserCreditRequest,
        request_credit_fixture: RequestCreditResponse,
):
    repay_credit_request = RepayCreditRequest(
        creditId=request_credit_fixture.creditId,
        accountId=create_account_credit_fixture.id,
        amount=request_credit_fixture.amount,
    )
    return repay_credit_request


@pytest.fixture
def repay_credit_params_invalid(
        create_user_request: CreateUserRequest,
        create_account_credit_fixture: CreateAccountResponse,
        request_credit_params: RequestCreditRequest,
        create_user_credit_request: CreateUserCreditRequest,
        request_credit_fixture: RequestCreditResponse,
):
    repay_credit_request = RepayCreditRequest(
        creditId=request_credit_fixture.creditId,
        accountId=create_account_credit_fixture.id,
        amount=request_credit_fixture.amount - 1,
    )
    return repay_credit_request