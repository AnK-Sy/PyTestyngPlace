import pytest
from sqlalchemy.orm import Session

from src.main.api_tests.classes.api_manager import ApiManager
from src.main.api_tests.models.create_account_response import CreateAccountResponse
from src.main.api_tests.models.deposit_account_request import DepositAccountRequest
from src.main.api_tests.models.transfer_account_request import TransferAccountRequest
from src.main.api_tests.models.create_user_request import CreateUserRequest
from src.main.api_tests.db.crud.account_crud import AccountCrudDb as Account


@pytest.mark.api
class TestTransferAccount():
    def test_transfer_account(
            self,
            db_session: Session,
            api_manager: ApiManager,
            create_user_request: CreateUserRequest,
            deposit_account_params: DepositAccountRequest,
            deposit_account_fixture: CreateAccountResponse,
            create_account_fixture: CreateAccountResponse,
            transfer_account_params: TransferAccountRequest,
    ):

        response = api_manager.user_steps.transfer_account(transfer_account_params, create_user_request)
        assert response.fromAccountIdBalance == 0, "баланс в запросе и в ответе должны совпадать"

        account_from_db = Account.get_account_by_id(db_session, response.fromAccountId)
        assert account_from_db.id == response.fromAccountId, "id в запросе и в бд должны совпадать"
        assert account_from_db.balance == response.fromAccountIdBalance, "баланс счета в запросе и в бд должны совпадать"




    def test_transfer_account_invalid(
            self,
            db_session: Session,
            api_manager: ApiManager,
            create_user_request: CreateUserRequest,
            deposit_account_params: DepositAccountRequest,
            deposit_account_fixture: CreateAccountResponse,
            create_account_fixture: CreateAccountResponse,
            transfer_account_params_invalid: TransferAccountRequest,
    ):

        account_from_db = Account.get_account_by_id(db_session, deposit_account_fixture.id)
        assert account_from_db.id == deposit_account_fixture.id, "id в запросе и в бд должны совпадать"
        assert account_from_db.balance == deposit_account_fixture.balance, "баланс в запросе и в бд должны совпадать"

        response = api_manager.user_steps.transfer_account_invalid(transfer_account_params_invalid, create_user_request)
        assert response.status_code == 400, "Ожидается статус код 400"


        db_session.expire_all()
        account_from_db_exp = Account.get_account_by_id(db_session, deposit_account_fixture.id)
        assert account_from_db_exp.balance == account_from_db.balance, "Баланс не должен меняться"


