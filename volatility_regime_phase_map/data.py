import pandas as pd

def load_price_data(filepath=None):
    """
    Load historical price data. If no filepath is given, generates synthetic data for demo.
    Returns DataFrame with at least a 'Close' column and datetime index.
    """
    if filepath:
        df = pd.read_csv(filepath, parse_dates=True, index_col=0)
        return df
    # Generate synthetic data for demonstration
    import numpy as np
    np.random.seed(42)
    n = 1000
    dates = pd.date_range(end=pd.Timestamp.today(), periods=n)
    price = 100 + np.cumsum(np.random.randn(n) * 0.5 + 0.1)
    df = pd.DataFrame({'Close': price}, index=dates)
    return df
