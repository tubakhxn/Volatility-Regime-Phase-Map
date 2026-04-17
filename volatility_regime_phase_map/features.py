import numpy as np
import pandas as pd

def compute_returns(prices, method='log'):
    """
    Compute returns from price series.
    method: 'log' or 'simple'
    """
    if method == 'log':
        return np.log(prices).diff()
    else:
        return prices.pct_change()

def compute_rolling_volatility(returns, window=21):
    """
    Compute rolling volatility (std dev) of returns.
    """
    return returns.rolling(window=window, min_periods=1).std()
