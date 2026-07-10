from src.main.api_tests.models.base_model import BaseModel



class DepositAccountRequest(BaseModel):
    accountId: int
    amount: float