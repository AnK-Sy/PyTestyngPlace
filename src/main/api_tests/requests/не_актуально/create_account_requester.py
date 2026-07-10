import requests
from http import HTTPStatus
from requests import Response

from src.main.api_tests.models.create_account_response import CreateAccountResponse
from src.main.api_tests.requests.не_актуально.requester import Requester


class CreateAccountRequester(Requester):
    def post(self, model=None) -> CreateAccountResponse | Response:
        url = f"{self.base_url}/account/create"
        response = requests.post(
            url=url,
            headers=self.headers,
        )
        self.response_spec(response)
        if response.status_code == HTTPStatus.CREATED:
            return CreateAccountResponse(**response.json())
        return response

