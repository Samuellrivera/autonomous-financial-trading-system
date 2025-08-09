from fastapi import FastAPI
from pydantic import BaseModel
from engine.manager import TradingManager
import threading

app = FastAPI(title="Autonomous Financial Trading System API")
manager = TradingManager()

@app.on_event("startup")
def start_background():
    # start market feed in background thread (mock)
    t = threading.Thread(target=manager.market_feed.run, daemon=True)
    t.start()

class TradeRequest(BaseModel):
    symbol: str
    size: float

@app.post("/trade")
def place_trade(req: TradeRequest):
    order = manager.execute_market_order(req.symbol, req.size)
    return {"order": order}

@app.get("/status")
def status():
    return manager.status()

@app.get("/metrics")
def metrics():
    return manager.metrics()
