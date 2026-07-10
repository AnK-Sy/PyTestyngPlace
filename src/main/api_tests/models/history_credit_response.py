from src.main.api_tests.models.base_model import BaseModel



class Credits(BaseModel):
    creditId: int
    accountId: int
    amount: float
    termMonths: int
    balance: float
    createdAt: str


class HistoryCreditResponse(BaseModel):
    userId: int
    credits: list[Credits]


