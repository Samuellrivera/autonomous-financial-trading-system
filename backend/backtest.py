import pandas as pd
from engine.strategies import MeanReversionStrategy
from engine.portfolio import Portfolio

def backtest(csv_path):
    df = pd.read_csv(csv_path)
    prices = df['Close'].tolist()
    strat = MeanReversionStrategy(window=3)
    port = Portfolio()
    history = []
    for price in prices:
        signals = strat.on_prices({'SYM': price})
        if signals.get('SYM',0) > 0:
            order = {'symbol':'SYM','size':1,'price':price}
            port.apply_trade(order)
        history.append(port.nav({'SYM': price}))
    return history

if __name__ == '__main__':
    print(backtest('data/sample_history.csv'))
