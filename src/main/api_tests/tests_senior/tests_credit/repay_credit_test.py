import pytest
from sqlalchemy.orm import Session

from src.main.api_tests.classes.api_manager import ApiManager
from src.main.api_tests.models.create_account_response import CreateAccountResponse
from src.main.api_tests.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api_tests.models.repay_credit_request import RepayCreditRequest
from src.main.api_tests.models.request_credit_request import RequestCreditRequest
from src.main.api_tests.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api_tests.models.request_credit_response import RequestCreditResponse


@pytest.mark.api
class TestRepayCredit():
    def test_repay_credit(
            self,
            db_session: Session,
            api_manager: ApiManager,
            create_account_credit_fixture: CreateAccountResponse,
            request_credit_params: RequestCreditRequest,
            create_user_credit_request: CreateUserCreditRequest,
            request_credit_fixture: RequestCreditResponse,
            repay_credit_params: RepayCreditRequest,
    ):

        credit_from_db = Credit.get_credit_by_id(db_session, request_credit_fixture.creditId)
        assert credit_from_db.id == request_credit_fixture.creditId, "id кредита в запросе и в бд должны совпадать"
        assert credit_from_db.balance == -1*request_credit_fixture.balance, "Сумма кредита в запросе и в бд должна совпадать"

        response = api_manager.user_steps.repay_credit(repay_credit_params, create_user_credit_request)
        assert response.amountDeposited == request_credit_fixture.balance, "Сумма кредита должна совпадать с суммой погашения"

        db_session.expire_all()
        credit_from_db = Credit.get_credit_by_id(db_session, response.creditId)
        assert credit_from_db.balance == 0, "Сумма кредита должна быть равна нулю"




    def test_repay_credit_invalid(
            self,
            db_session: Session,
            api_manager: ApiManager,
            create_account_credit_fixture: CreateAccountResponse,
            request_credit_params: RequestCreditRequest,
            create_user_credit_request: CreateUserCreditRequest,
            request_credit_fixture: RequestCreditResponse,
            repay_credit_params_invalid: RepayCreditRequest,
    ):

        credit_from_db = Credit.get_credit_by_id(db_session, request_credit_fixture.creditId)
        assert credit_from_db.id == request_credit_fixture.creditId, "id кредита в запросе и в бд должны совпадать"
        assert credit_from_db.balance == -1*request_credit_fixture.balance, "Сумма кредита в запросе и в бд должна совпадать"

        response = api_manager.user_steps.repay_credit_invalid(repay_credit_params_invalid, create_user_credit_request)
        assert response.status_code == 422, "Ожидается статус код 422"

        db_session.expire_all()
        credit_from_db = Credit.get_credit_by_id(db_session, request_credit_fixture.creditId)
        assert credit_from_db.balance == -1*request_credit_fixture.balance, "Сумма кредита не должна меняться"
