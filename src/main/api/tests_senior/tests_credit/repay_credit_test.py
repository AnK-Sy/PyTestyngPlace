import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.repay_credit_request import RepayCreditRequest
from src.main.api.models.request_credit_request import RequestCreditRequest
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit


@pytest.mark.api
class TestRepayCredit():
    def test_repay_credit(self, db_session: Session, api_manager: ApiManager, create_user_credit_request: CreateUserCreditRequest):
        response = api_manager.user_steps.create_account(create_user_credit_request)
        account_id = response.id

        request_credit_request = RequestCreditRequest(accountId=account_id, amount=10000, termMonths=12)
        response = api_manager.user_steps.request_credit(request_credit_request, create_user_credit_request)

        credit_from_db = Credit.get_credit_by_id(db_session, response.creditId)
        assert credit_from_db.id == response.creditId
        assert credit_from_db.amount == response.amount
        credit_balance = -1 * (response.amount)
        assert credit_from_db.balance == credit_balance

        repay_credit_request = RepayCreditRequest(creditId=response.creditId, accountId=account_id, amount= 10000)
        response = api_manager.user_steps.repay_credit(repay_credit_request, create_user_credit_request)



        db_session.expire_all()
        credit_from_db = Credit.get_credit_by_id(db_session, response.creditId)
        assert credit_from_db.balance == 0




    def test_repay_credit_invalid(self, db_session: Session, api_manager: ApiManager, create_user_credit_request: CreateUserCreditRequest):
        response = api_manager.user_steps.create_account(create_user_credit_request)

        account_id = response.id
        request_credit_request = RequestCreditRequest(accountId=account_id, amount=10000, termMonths=12)
        response = api_manager.user_steps.request_credit(request_credit_request, create_user_credit_request)

        credit_id = response.creditId
        credit_balance = -1 * (response.amount)

        credit_from_db = Credit.get_credit_by_id(db_session, credit_id)
        
        assert credit_from_db.id == credit_id
        assert credit_from_db.amount == response.amount
        assert credit_from_db.balance == credit_balance

        repay_credit_request = RepayCreditRequest(creditId=response.creditId, accountId=account_id, amount= 9000)
        response = api_manager.user_steps.repay_credit_invalid(repay_credit_request, create_user_credit_request)
        assert response.status_code == 422

        db_session.expire_all()
        credit_from_db = Credit.get_credit_by_id(db_session, credit_id)
        assert credit_from_db.balance == credit_balance
