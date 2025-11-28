from fastapi import APIRouter, HTTPException
from services.stock_service import StockService
from schemas.stock_schema import DividendRequest, PERatioRequest, TradeRequest

router = APIRouter(prefix="/stocks", tags=["Stocks"])
service = StockService()


@router.get("/")
def list_all_stocks():
    return service.stocks


@router.post("/{symbol}/dividend")
def get_dividend_yield(symbol: str, req: DividendRequest):
    if symbol not in service.stocks:
        raise HTTPException(status_code=404, detail="Stock not found")
    return {"dividend_yield": service.calc_dividend_yield(symbol, req.price)}


@router.post("/{symbol}/pe_ratio")
def get_pe_ratio(symbol: str, req: PERatioRequest):
    if symbol not in service.stocks:
        raise HTTPException(status_code=404, detail="Stock not found")
    return {"pe_ratio": service.calc_pe_ratio(symbol, req.price)}


@router.post("/{symbol}/trade")
def record_trade(symbol: str, req: TradeRequest):
    if symbol not in service.stocks:
        raise HTTPException(status_code=404, detail="Stock not found")
    return service.record_trade(symbol, req)


@router.get("/{symbol}/vwsp")
def get_vwsp(symbol: str):
    if symbol not in service.stocks:
        raise HTTPException(status_code=404, detail="Stock not found")
    return {"vwsp": service.calc_volume_weighted_price(symbol)}


@router.get("/gbce/index")
def get_gbce_index():
    return {"gbce_index": service.calc_gbce_all_share_index()}
