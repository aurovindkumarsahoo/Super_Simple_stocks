from fastapi import FastAPI
from routers.stock_router import router as stock_router

app = FastAPI(
    title="Super Simple Stocks API",
    version="1.0.0",
    description="GBCE Stock Market backend implemented using FastAPI."
)

app.include_router(stock_router)


@app.get("/")
def root():
    return {"message": "Super Simple Stock Market API Running"}
