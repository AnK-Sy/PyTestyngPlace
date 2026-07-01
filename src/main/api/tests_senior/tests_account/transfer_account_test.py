import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.transfer_account_request import TransferAccountRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.db.crud.account_crud import AccountCrudDb as Account


@pytest.mark.api
class TestDepositAccount():
    def test_deposit_account(self, db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest):


        response = api_manager.user_steps.create_account(create_user_request)
        first_account_id = response.id

        response = api_manager.user_steps.create_account(create_user_request)
        second_account_id = response.id

        deposit_account_request = DepositAccountRequest(accountId=first_account_id, amount=2000)
        api_manager.user_steps.deposit_account(deposit_account_request, create_user_request)

        transfer_account_request = TransferAccountRequest(fromAccountId=first_account_id, toAccountId=second_account_id, amount = 2000)
        response = api_manager.user_steps.transfer_account(transfer_account_request, create_user_request)

        assert response.fromAccountIdBalance == 0

        account_from_db = Account.get_account_by_id(db_session, first_account_id)
        assert account_from_db.id == first_account_id
        assert account_from_db.balance == 0











    @pytest.mark.parametrize("amount", [-1000, 499, 10001])
    def test_deposit_account_invalid(self,amount, db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest):
        response = api_manager.user_steps.create_account(create_user_request)
        first_account_id = response.id

        account_from_db = Account.get_account_by_id(db_session, first_account_id)
        assert account_from_db.id == first_account_id
        assert account_from_db.balance == 0

        deposit_account_request = DepositAccountRequest(accountId=first_account_id, amount=2000)
        api_manager.user_steps.deposit_account(deposit_account_request, create_user_request)

        response = api_manager.user_steps.create_account(create_user_request)
        second_account_id = response.id

        transfer_account_request = TransferAccountRequest(fromAccountId=first_account_id, toAccountId=second_account_id, amount=amount)
        response = api_manager.user_steps.transfer_account_invalid(transfer_account_request, create_user_request)

        db_session.expire_all()
        account_from_db = Account.get_account_by_id(db_session, first_account_id)
        assert account_from_db.balance == 2000

        assert response.status_code == 400
