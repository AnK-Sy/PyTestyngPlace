from http import HTTPStatus

from requests import Response
import requests

from src.main.api_tests.models.history_credit_response import HistoryCreditResponse
from src.main.api_tests.requests.не_актуально.requester import Requester



class HistoryCreditRequester(Requester):
    def post(self, model = None) -> HistoryCreditResponse | Response:
        url = f"{self.base_url}/credit/history/"
        response = requests.get(
            url=url,
            headers=self.headers,
        )
        self.response_spec(response)
        if response.status_code == HTTPStatus.OK:
            return HistoryCreditResponse(**response.json())
        return response
