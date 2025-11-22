import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def plot_correlation_heatmap(log_returns):
    """
    Computes and visualizes the correlation matrix of asset returns.
    Essential for analyzing diversification benefits.
    """
    # Compute correlation matrix
    corr_matrix = log_returns.corr()
    
    # Setup the matplotlib figure
    plt.figure(figsize=(10, 8))
    
    # Generate a heatmap using Seaborn
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', linewidths=0.5, fmt=".2f")
    
    plt.title("Asset Correlation Matrix")
    plt.show()
    return corr_matrix

def calculate_portfolio_performance(weights, log_returns):
    """
    Calculates the expected annual return and volatility of a portfolio.
    
    Args:
        weights (np.array): Array of weights summing to 1 (e.g., [0.5, 0.5]).
        log_returns (pd.DataFrame): Historical log returns of the assets.
        
    Returns:
        dict: Annualized Return, Volatility, and Sharpe Ratio.
    """
    # Annualize factor (252 trading days)
    mean_daily_returns = log_returns.mean()
    cov_matrix = log_returns.cov()
    
    # 1. Expected Portfolio Return (Annualized)
    # Formula: Sum(Weight * Mean_Return) * 252
    portfolio_return = np.sum(mean_daily_returns * weights) * 252
    
    # 2. Expected Portfolio Volatility (Annualized)
    # Formula: Sqrt(w.T * CovMatrix * w) * Sqrt(252)
    # This uses matrix multiplication (dot product)
    portfolio_variance = np.dot(weights.T, np.dot(cov_matrix, weights))
    portfolio_volatility = np.sqrt(portfolio_variance) * np.sqrt(252)
    
    # 3. Sharpe Ratio (assuming Risk-Free Rate = 0 for simplicity, or 4% usually)
    risk_free_rate = 0.04 
    sharpe_ratio = (portfolio_return - risk_free_rate) / portfolio_volatility
    
    return {
        "Expected Annual Return": portfolio_return,
        "Annual Volatility": portfolio_volatility,
        "Sharpe Ratio": sharpe_ratio
    }