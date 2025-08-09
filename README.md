# Autonomous Financial Trading System 🤖📈

A production-inspired autonomous trading platform combining real-time market ingestion (mockable), multiple pluggable strategies, risk management, order execution simulator, backtesting engine, and a performance analytics dashboard. Designed as a reference architecture for building algorithmic trading systems.

## High-level components
- Market data ingestion (mock or exchange adapters)
- Strategy manager with pluggable strategies (mean-reversion, momentum)
- Portfolio & risk manager (position sizing, max drawdown)
- Execution simulator and order book
- Backtester for historical evaluation
- FastAPI REST API for control & live metrics
- React frontend dashboard (simple stub)
- Docker friendly (Dockerfiles + docker-compose)
