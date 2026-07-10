from src.main.api_tests.foundation.endpoint import Endpoint
from src.main.api_tests.foundation.requesters.crud_requester import CrudRequester
from src.main.api_tests.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api_tests.models.create_user_request import CreateUserRequest
from src.main.api_tests.models.create_user_response import CreateUserResponse
from src.main.api_tests.models.info_user_response import InfoUsersResponse
from src.main.api_tests.models.login_user_request import LoginUserRequest
from src.main.api_tests.specs.request_specs import RequestSpecs
from src.main.api_tests.specs.response_specs import ResponseSpecs
from src.main.api_tests.steps.base_steps import BaseSteps


class AdminSteps(BaseSteps):


    """Создание юзера"""
    def create_user(self, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username="admin", password="123456"),
            Endpoint.ADMIN_CREATE_USER,
            ResponseSpecs.request_ok()
        ).post(create_user_request)

        self.created_obj.append(response)
        return response

    def create_user_invalid(self, create_user_request: CreateUserRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username="admin", password="123456"),
            Endpoint.ADMIN_CREATE_USER,
            ResponseSpecs.request_bad()
        ).post(create_user_request)
        return response





    """Удаление юзера"""
    def delete_user(self, user_id: int):
        response = CrudRequester(
            RequestSpecs.auth_headers(username="admin", password="123456"),
            Endpoint.ADMIN_DELETE_USER,
            ResponseSpecs.request_ok()
        ).delete(user_id)
        self.created_obj[:] = [
            obj
            for obj in self.created_obj
            if not (isinstance(obj, CreateUserResponse) and obj.id == user_id)
        ]
        return response



    """Удаление всех юзеров"""
    def delete_users(self):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username="admin", password="123456"),
            Endpoint.ADMIN_DELETE_USER,
            ResponseSpecs.request_ok()
        ).delete()
        self.created_obj.clear()
        return response



    """Получение списка юзеров"""
    def info_user(self):
        response = CrudRequester(
            RequestSpecs.auth_headers(username="admin", password="123456"),
            Endpoint.ADMIN_INFO_USER,
            ResponseSpecs.request_ok()
        ).get(None)
        return [InfoUsersResponse(**user) for user in response.json()]







    """Авторизация юзера"""
    def login_user(self, login_user_request: LoginUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.url_headers(),
            Endpoint.LOGIN_USER,
            ResponseSpecs.request_ok()
        ).post(login_user_request)
        return response
