from src.main.api_tests.foundation.endpoint import Endpoint
from typing import Dict, Callable


class HttpRequester:
    def __init__(self, request_spec: Dict, endpoint: Endpoint, response_spec: Callable):
        self.endpoint = endpoint
        self.request_spec = request_spec
        self.response_spec = response_spec
        