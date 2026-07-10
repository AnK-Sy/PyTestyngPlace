from src.main.api_tests.models.base_model import BaseModel




class InfoUsersResponse(BaseModel):
    id: int
    username: str
    role: str