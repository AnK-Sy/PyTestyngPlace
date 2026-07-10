from src.main.api_tests.models.base_model import BaseModel




class RequestCreditResponse(BaseModel):
    id: int
    amount: float
    termMonths: int
    balance: float
    creditId: int
