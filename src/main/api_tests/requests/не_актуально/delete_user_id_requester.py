from requests import Response
import requests

from src.main.api_tests.models.delete_user_id_request import DeleteUserIdRequest
from src.main.api_tests.requests.не_актуально.requester import Requester


class DeleteUserIdRequester(Requester):
    def post(self, delete_user_id_request: DeleteUserIdRequest) -> Response:
        url = f"{self.base_url}/admin/users/{delete_user_id_request.id}"
        response = requests.delete(
            url=url,
            headers=self.headers,
        )
        self.response_spec(response)
        return response









