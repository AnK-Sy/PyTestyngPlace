import requests
from http import HTTPStatus

from src.main.api_tests.models.request_credit_response import RequestCreditResponse
from src.main.api_tests.models.request_credit_request import RequestCreditRequest
from src.main.api_tests.requests.не_актуально.requester import Requester


class RequestCreditRequester(Requester):
    def post(self, request_credit_request: RequestCreditRequest):
        url = f"{self.base_url}/credit/request"
        response = requests.post(
            url=url,
            json=request_credit_request.model_dump(),
            headers=self.headers,
        )
        self.response_spec(response)
        if response.status_code == HTTPStatus.CREATED:
            return RequestCreditResponse(**response.json())
        return response