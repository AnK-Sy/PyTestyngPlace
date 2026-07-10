from src.main.api_tests.models.base_model import BaseModel




class RepayCreditRequest(BaseModel):
    creditId: int
    accountId: int
    amount: float