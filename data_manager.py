import yfinance as yf
import numpy as np
import pandas as pd

def get_stock_data(tickers, start_date, end_date):
    """
    Downloads historical stock data for one or multiple tickers.
    """
    print(f"Downloading data for {tickers}...")
    

    data = yf.download(tickers, start=start_date, end=end_date)
    
    if data.empty:
        raise ValueError("No data found.")   
    if 'Adj Close' in data.columns:
        return data['Adj Close']
    elif 'Close' in data.columns:
        return data['Close']
    else:
        return data

def compute_log_returns(prices):
    """
    Computes logarithmic returns from price data.
    Log returns are preferred for continuous compounding in mathematical models.
    """
    return np.log(1 + prices.pct_change())

def get_stats(log_returns):
    """
    Calculates key statistical metrics: Drift and Volatility.
    
    Returns:
        drift (float): Expected daily return adjusted for variance.
        stdev (float): Historical daily volatility (standard deviation).
    """
    u = log_returns.mean()
    var = log_returns.var()
    
    # Calculate drift: mu - (sigma^2 / 2)
    drift = u - (0.5 * var)
    stdev = log_returns.std()
    
    return drift, stdev