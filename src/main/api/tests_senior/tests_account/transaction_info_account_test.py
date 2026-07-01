import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.transfer_account_request import TransferAccountRequest
from src.main.api.models.create_user_request import CreateUserRequest



@pytest.mark.api
class TestTransactionsIdAccount():
    def test_transactions_id_account(self, api_manager: ApiManager, create_user_request: CreateUserRequest):

        response = api_manager.user_steps.create_account(create_user_request)
        first_account_id = response.id

        deposit_account_request = DepositAccountRequest(accountId=first_account_id, amount=2000)
        api_manager.user_steps.deposit_account(deposit_account_request, create_user_request)

        response = api_manager.user_steps.create_account(create_user_request)
        second_account_id = response.id

        transfer_account_request = TransferAccountRequest(fromAccountId=first_account_id, toAccountId=second_account_id, amount= 2000)
        api_manager.user_steps.transfer_account(transfer_account_request, create_user_request)



        response = api_manager.user_steps.transactions_info(first_account_id, create_user_request)

        assert response.id == first_account_id
        assert response.balance == 0
        assert len(response.transactions) == 2
