from http import HTTPStatus

from requests import Response
import requests

from src.main.api_tests.models.transaction_id_account_response import TransactionAccountResponse
from src.main.api_tests.models.transaction_id_account_request import TransactionAccountRequest

from src.main.api_tests.requests.не_актуально.requester import Requester


class TransactionAccountRequester(Requester):
    def post(self, transaction_id_account_request = TransactionAccountRequest) -> TransactionAccountResponse | Response:
        url = f"{self.base_url}/account/transactions/{transaction_id_account_request.id}"
        response = requests.get(
            url=url,
            headers=self.headers,
        )
        self.response_spec(response)
        if response.status_code == HTTPStatus.OK:
            return TransactionAccountResponse(**response.json())
        return response
