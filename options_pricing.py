import numpy as np
from scipy.stats import norm

def black_scholes_price(S, K, T, r, sigma, option_type='call'):
    """
    Computes the Black-Scholes European option price.
    
    Args:
        S (float): Current Stock Price
        K (float): Strike Price
        T (float): Time to maturity (in years)
        r (float): Risk-free interest rate (decimal, e.g., 0.05 for 5%)
        sigma (float): Volatility (standard deviation)
        option_type (str): 'call' or 'put'
    
    Returns:
        float: Option Price
    """
    # Safety check to avoid division by zero if time is 0
    if T <= 0:
        return max(S - K, 0) if option_type == 'call' else max(K - S, 0)

    # d1 and d2 calculation
    d1 = (np.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    
    if option_type == 'call':
        price = S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    elif option_type == 'put':
        price = K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)
    else:
        raise ValueError("Option type must be 'call' or 'put'")
        
    return price

def calculate_greeks(S, K, T, r, sigma, option_type='call'):
    """
    Bonus: Calculates Delta (sensitivity to price) for risk management.
    """
    d1 = (np.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * np.sqrt(T))
    
    if option_type == 'call':
        delta = norm.cdf(d1)
    else:
        delta = norm.cdf(d1) - 1
        
    return delta