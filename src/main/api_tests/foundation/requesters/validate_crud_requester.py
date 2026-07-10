from typing import Optional

from src.main.api_tests.foundation.http_requester import HttpRequester
from src.main.api_tests.foundation.requesters.crud_requester import CrudRequester
from src.main.api_tests.models.base_model import BaseModel


class ValidateCrudRequester(HttpRequester):
    def __init__(self, request_spec, endpoint, response_spec):
        super().__init__(request_spec, endpoint, response_spec)
        self.crud_requester = CrudRequester(
            request_spec=request_spec,
            endpoint=endpoint,
            response_spec=response_spec
        )


    def post(self, model: Optional[BaseModel] = None) -> BaseModel:
        response = self.crud_requester.post(model)
        self.response_spec(response)
        return self.endpoint.value.response_model.model_validate(response.json())


    def delete(self, user_id: Optional[int] = None):
        if user_id is None:
            response = self.crud_requester.delete()
        else:
            response = self.crud_requester.delete(user_id)
        self.response_spec(response)
        if user_id is None:
            return response
        else:
            return self.endpoint.value.response_model.model_validate(response.json())

    def get(self, user_id: Optional[int] = None) -> BaseModel:
        if user_id is None:
            response = self.crud_requester.get()
        else:
            response = self.crud_requester.get(user_id)
        self.response_spec(response)
        return self.endpoint.value.response_model.model_validate(response.json())
