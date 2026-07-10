from src.main.api_tests.models.base_model import BaseModel




class RequestCreditRequest(BaseModel):
    accountId: int
    amount: float
    termMonths: int
