from requests import Response
import requests

from src.main.api_tests.requests.не_актуально.requester import Requester


class DeleteAllUsersRequester(Requester):
    def post(self, model=None, ) -> Response:
        url = f"{self.base_url}/admin/users"
        response = requests.delete(
            url=url,
            headers=self.headers,
        )
        self.response_spec(response)
        return response