import pytest
from sqlalchemy.orm import Session

from src.main.api_tests.classes.api_manager import ApiManager
from src.main.api_tests.models.create_account_response import CreateAccountResponse
from src.main.api_tests.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api_tests.models.request_credit_request import RequestCreditRequest
from src.main.api_tests.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api_tests.db.crud.account_crud import AccountCrudDb as Account



@pytest.mark.api
class TestRequestCredit:
    def test_request_credit(
            self,
            db_session: Session,
            api_manager: ApiManager,
            create_user_credit_request: CreateUserCreditRequest,
            create_account_credit_fixture: CreateAccountResponse,
            request_credit_params: RequestCreditRequest
    ):

        response = api_manager.user_steps.request_credit(request_credit_params, create_user_credit_request)
        assert response.amount == request_credit_params.amount, "Сумма в запросе и в ответе должна совпадать"

        credit_from_db = Credit.get_credit_by_id(db_session, response.creditId)
        assert credit_from_db.id == response.creditId, "id в запросе и в бд должна совпадать"
        assert credit_from_db.amount == response.amount, "Сумма в запросе и в бд должна совпадать"








    def test_request_credit_invalid(
            self,
            db_session: Session,
            api_manager: ApiManager,
            create_account_credit_fixture: CreateAccountResponse,
            request_credit_params: RequestCreditRequest,
            create_user_credit_request: CreateUserCreditRequest,
            request_credit_fixture: RequestCreditRequest,
    ):

        account_from_db = Account.get_account_by_id(db_session, create_account_credit_fixture.id)
        assert account_from_db.id == create_account_credit_fixture.id, "id в запросе и в бд должен совпадать"
        assert account_from_db.balance == request_credit_fixture.amount, "Баланс в запросе и в бд должен совпадать"

        response = api_manager.user_steps.request_credit_invalid(request_credit_params, create_user_credit_request)
        assert response.status_code == 404

        db_session.expire_all()
        account_from_db = Account.get_account_by_id(db_session, create_account_credit_fixture.id)
        assert account_from_db.id == create_account_credit_fixture.id, "id в запросе и в бд должен совпадать"
        assert account_from_db.balance == request_credit_fixture.amount, "Баланс в бд не должен меняться"

