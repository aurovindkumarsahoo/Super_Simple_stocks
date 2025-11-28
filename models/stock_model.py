from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel


class Trade(BaseModel):
    timestamp: datetime
    quantity: int
    buy_sell: str
    price: float


class Stock(BaseModel):
    symbol: str
    type: str                  # "Common" or "Preferred"
    last_dividend: float
    fixed_dividend: float | None = None  # percentage like 0.02
    par_value: float
    trades: List[Trade] = []
