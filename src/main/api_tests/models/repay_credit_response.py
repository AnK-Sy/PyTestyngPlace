from src.main.api_tests.models.base_model import BaseModel




class RepayCreditResponse(BaseModel):
    creditId: int
    amountDeposited: float