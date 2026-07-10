import pytest
from sqlalchemy.orm import Session
from src.main.api_tests.classes.api_manager import ApiManager
from src.main.api_tests.generators.model_generator import RandomModelGenerator
from src.main.api_tests.models.create_user_request import CreateUserRequest
from src.main.api_tests.db.crud.user_crud import UserCrudDb as User



@pytest.mark.api
class TestCreateUser:



    @pytest.mark.parametrize(
        "create_user_request",
        [CreateUserRequest(**RandomModelGenerator.generate(CreateUserRequest))]
    )
    def test_create_user_valid(
            self,
            api_manager: ApiManager,
            create_user_request: CreateUserRequest,
            db_session: Session
    ):


        response = api_manager.admin_steps.create_user(create_user_request)
        assert create_user_request.username == response.username,  "Не совпадают юзернейм в ответе и в запросе"
        assert create_user_request.role == response.role,  "Не совпадают роли юзера в ответе и в запросе"


        user_from_db = User.get_user_by_username(db_session, create_user_request.username)
        assert user_from_db is not None, "Юзер отсутствует в бд"
        assert user_from_db.username == create_user_request.username, "Не совпадают юзернейм в бд и в запросе"




    @pytest.mark.parametrize(
        "create_user_request",
        [
            CreateUserRequest(username="уицм", password="Pas!sw0rd", role="ROLE_USER"),
            CreateUserRequest(username="ab", password="Pas!sw0rd", role="ROLE_USER"),
            CreateUserRequest(username="!abv", password="Pas!sw0rd", role="ROLE_USER"),
            CreateUserRequest(username="Max1", password="Pas!sw0rд", role="ROLE_USER"),
            CreateUserRequest(username="Max2", password="Pas!sw0", role="ROLE_USER"),
            CreateUserRequest(username="Max3", password="pas!sw0rd", role="ROLE_USER"),
            CreateUserRequest(username="Max4", password="PAS!SW0RD", role="ROLE_USER"),
            CreateUserRequest(username="Max5", password="PASSSW0RD", role="ROLE_USER"),
            CreateUserRequest(username="Max6", password="PAS!SWRRD", role="ROLE_USER"),
        ]
    )
    def test_create_user_invalid(
            self,
            db_session: Session,
            api_manager: ApiManager,
            create_user_request: CreateUserRequest
    ):

        response = api_manager.admin_steps.create_user_invalid(create_user_request)
        assert response.status_code == 400, "Вводимые данные признаны валидными"

        user_from_db = User.get_user_by_username(db_session, create_user_request.username)
        assert user_from_db is None, "Юзер с таким именем есть в бд"
