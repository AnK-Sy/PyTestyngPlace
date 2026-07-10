from src.main.api_tests.models.base_model import BaseModel



class DepositAccountResponse(BaseModel):
    id: int
    balance: float