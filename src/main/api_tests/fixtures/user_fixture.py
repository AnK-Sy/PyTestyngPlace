import pytest

from src.main.api_tests.generators.model_generator import RandomModelGenerator
from src.main.api_tests.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api_tests.models.create_user_request import CreateUserRequest


@pytest.fixture
def create_user_request(api_manager):
    user_request = CreateUserRequest(**RandomModelGenerator.generate(CreateUserRequest))
    api_manager.admin_steps.create_user(user_request)
    return user_request

@pytest.fixture
def create_user_response(api_manager):
    user_request = CreateUserRequest(**RandomModelGenerator.generate(CreateUserRequest))
    response = api_manager.admin_steps.create_user(user_request)
    return response


@pytest.fixture
def create_user_credit_request(api_manager):
    user_request = CreateUserRequest(**RandomModelGenerator.generate(CreateUserCreditRequest))
    api_manager.admin_steps.create_user(user_request)
    return user_request

@pytest.fixture
def create_user_credit_response(api_manager):
    user_request = CreateUserRequest(**RandomModelGenerator.generate(CreateUserCreditRequest))
    response = api_manager.admin_steps.create_user(user_request)
    return response
