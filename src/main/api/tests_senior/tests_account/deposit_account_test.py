import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.db.crud.account_crud import AccountCrudDb as Account



@pytest.mark.api
class TestDepositAccount():
    def test_deposit_account(self, db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest):
        response = api_manager.user_steps.create_account(create_user_request)

        account_id = response.id
        deposit_account_request = DepositAccountRequest(accountId=account_id, amount= 2000)

        response = api_manager.user_steps.deposit_account(deposit_account_request, create_user_request)

        assert response.balance == deposit_account_request.amount

        account_from_db = Account.get_account_by_id(db_session, account_id)
        assert account_from_db.id == account_id
        assert account_from_db.balance == deposit_account_request.amount



    @pytest.mark.parametrize("amount", [-1000, 500, 999, 9001, 1000000])

    def test_deposit_account_invalid(self, amount, db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest):


        response = api_manager.user_steps.create_account(create_user_request)
        account_id = response.id

        account_from_db = Account.get_account_by_id(db_session, account_id)
        assert account_from_db.id == account_id
        assert account_from_db.balance == 0

        deposit_account_request = DepositAccountRequest(accountId=account_id, amount=amount)
        response = api_manager.user_steps.deposit_account_invalid(deposit_account_request, create_user_request)


        db_session.expire_all()
        account_from_db = Account.get_account_by_id(db_session, account_id)
        assert account_from_db.balance == 0


        assert response.status_code == 400








