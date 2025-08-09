import numpy as np
class MeanReversionStrategy:
    def __init__(self, window=10, threshold=0.02):
        self.window = window
        self.threshold = threshold
        self.history = {}

    def on_prices(self, prices):
        signals = {}
        for s,p in prices.items():
            hist = self.history.setdefault(s, [])
            hist.append(p)
            if len(hist) > self.window:
                hist.pop(0)
            if len(hist) >= self.window:
                avg = np.mean(hist)
                signal = (avg - p) / avg  # positive -> buy (price below mean)
                if signal > self.threshold:
                    signals[s] = 1.0  # long
                elif signal < -self.threshold:
                    signals[s] = -1.0  # short
        return signals
class MomentumStrategy:
    def __init__(self, window=5):
        self.window = window
        self.history = {}

    def on_prices(self, prices):
        signals = {}
        for s,p in prices.items():
            hist = self.history.setdefault(s, [])
            hist.append(p)
            if len(hist) > self.window+1:
                hist.pop(0)
            if len(hist) >= self.window+1:
                ret = p / hist[0] - 1.0
                if ret > 0.01:
                    signals[s] = 1.0
                elif ret < -0.01:
                    signals[s] = -1.0
        return signals
