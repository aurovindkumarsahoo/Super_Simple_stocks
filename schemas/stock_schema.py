from datetime import datetime
from pydantic import BaseModel


class DividendRequest(BaseModel):
    price: float


class PERatioRequest(BaseModel):
    price: float


class TradeRequest(BaseModel):
    quantity: int
    buy_sell: str
    price: float
    timestamp: datetime
