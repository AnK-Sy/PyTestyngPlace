from http import HTTPStatus

from requests import Response
import requests

from src.main.api_tests.models.info_user_response import InfoUsersResponse
from src.main.api_tests.requests.не_актуально.requester import Requester



class InfoUsersRequester(Requester):
    def post(self, model = None) -> list[InfoUsersResponse] | Response:
        url = f"{self.base_url}/admin/users/"
        response = requests.get(
            url=url,
            headers=self.headers,
        )
        self.response_spec(response)
        if response.status_code == HTTPStatus.OK:
            return [InfoUsersResponse(**user) for user in response.json()]
        return response
