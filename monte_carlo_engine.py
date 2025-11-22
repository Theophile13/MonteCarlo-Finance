import numpy as np
from scipy.stats import norm

def run_simulation(last_price, drift, stdev, days, iterations):
    """
    Executes a Monte Carlo Simulation using Geometric Brownian Motion (GBM).
    
    Formula: St = St-1 * exp((drift)dt + sigma * sqrt(dt) * Z)
    
    Args:
        last_price (float): The most recent stock price.
        drift (float): The expected return parameter.
        stdev (float): The volatility parameter.
        days (int): Number of days to simulate (time horizon).
        iterations (int): Number of scenarios to generate.
        
    Returns:
        np.array: A matrix of simulated price paths (Shape: [days, iterations]).
    """
    # 1. Generate random shocks (Z) corresponding to a standard normal distribution
    # norm.ppf converts uniform probabilities (0-1) to z-scores
    random_shocks = norm.ppf(np.random.rand(days, iterations))
    
    # 2. Calculate daily returns based on GBM formula
    daily_returns = np.exp(drift + stdev * random_shocks)
    
    # 3. Initialize price matrix
    price_paths = np.zeros_like(daily_returns)
    price_paths[0] = last_price
    
    # 4. Iterate to compute cumulative price paths
    for t in range(1, days):
        price_paths[t] = price_paths[t - 1] * daily_returns[t]
        
    return price_paths