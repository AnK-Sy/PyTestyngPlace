import pytest
from sqlalchemy.orm import Session

from src.main.api_tests.classes.api_manager import ApiManager
from src.main.api_tests.models.create_account_response import CreateAccountResponse
from src.main.api_tests.models.deposit_account_request import DepositAccountRequest
from src.main.api_tests.models.create_user_request import CreateUserRequest
from src.main.api_tests.db.crud.account_crud import AccountCrudDb as Account



@pytest.mark.api
class TestDepositAccount():
    def test_deposit_account(
            self,
            db_session: Session,
            api_manager: ApiManager,
            create_user_request: CreateUserRequest,
            create_account_fixture: CreateAccountResponse,
            deposit_account_params: DepositAccountRequest,
    ):

        response = api_manager.user_steps.deposit_account(deposit_account_params, create_user_request)
        assert response.balance == deposit_account_params.amount, "Баланс счета должен совпадать с суммой пополнения"

        account_from_db = Account.get_account_by_id(db_session, create_account_fixture.id)
        assert account_from_db.id == create_account_fixture.id, "id счета в запросе и в бд должны совпадать"
        assert account_from_db.balance == response.balance, "баланс счета в запросе и в бд должны совпадать"




    @pytest.mark.parametrize("_", range(10))
    def test_deposit_account_invalid(
            self,
            _,
            db_session: Session,
            api_manager: ApiManager,
            create_user_request: CreateUserRequest,
            create_account_fixture: CreateAccountResponse,
            deposit_account_params_invalid: DepositAccountRequest,
    ):

        account_from_db = Account.get_account_by_id(db_session, create_account_fixture.id)
        assert account_from_db.id == create_account_fixture.id, "id в запросе и в бд должен совпадать"
        assert account_from_db.balance == 0, "Поле баланс в дб должно быть равно нулю"

        response = api_manager.user_steps.deposit_account_invalid(deposit_account_params_invalid, create_user_request)
        assert response.status_code == 400, "Ожидается статус код 400"

        db_session.expire_all()
        account_from_db = Account.get_account_by_id(db_session, create_account_fixture.id)
        assert account_from_db.balance == 0, "Поле баланс в дб должно быть равно нулю"











