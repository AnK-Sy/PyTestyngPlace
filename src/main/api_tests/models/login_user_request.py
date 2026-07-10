from src.main.api_tests.models.base_model import BaseModel




class LoginUserRequest(BaseModel):
    username: str
    password: str
