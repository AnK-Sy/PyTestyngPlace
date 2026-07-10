from typing import Optional

import requests
from requests import Response

from src.main.api_tests.configs.config import Config
from src.main.api_tests.foundation.http_requester import HttpRequester
from src.main.api_tests.models.base_model import BaseModel


class CrudRequester(HttpRequester):


    def post(self, model: Optional[BaseModel] = None) -> Response:
        body = model.model_dump()  if model is not None else None

        response = requests.post(
            url = f"{Config.fetch("backendUrl")}{self.endpoint.value.url}",
            headers = self.request_spec,
            json = body
        )
        self.response_spec(response)
        return response



    def delete(self, user_id: Optional[int] = None) -> Response:
        if user_id is not None:
            response = requests.delete(
                url=f"{Config.fetch("backendUrl")}{self.endpoint.value.url}/{user_id}",
                headers=self.request_spec
            )
        else:
            response = requests.delete(
                url=f"{Config.fetch("backendUrl")}{self.endpoint.value.url}",
                headers=self.request_spec
            )
        self.response_spec(response)
        return response



    def get(self, user_id: Optional[int] = None) -> BaseModel | Response:
        if user_id is not None:
            response = requests.get(
                url=f"{Config.fetch("backendUrl")}{self.endpoint.value.url}/{user_id}",
                headers = self.request_spec
            )
        else:
            response = requests.get(
                url = f"{Config.fetch("backendUrl")}{self.endpoint.value.url}",
                headers = self.request_spec
            )

        self.response_spec(response)
        return response