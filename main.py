import numpy as np
import data_manager as dm
import monte_carlo_engine as mc
import visualizer as viz
import portfolio_tools as pt
import options_pricing as op # Le nouveau module !
import traceback

def main():
    print("--- 1. INITIALIZATION ---")
    
    # --- CONFIGURATION ---
    TICKERS = ["AAPL", "MSFT", "GOOGL", "AMZN"]
    START = "2020-01-01"
    END = "2024-01-01"
    WEIGHTS = np.array([0.25, 0.25, 0.25, 0.25]) 
    
    # Option parameters (for the Black-Scholes test on AAPL)
    RISK_FREE_RATE = 0.04  # 4%
    STRIKE_PRICE_PCT = 1.10 # Strike is 10% above current price (Out of the Money)
    TIME_TO_MATURITY = 1.0 # 1 Year

    try:
        # --- 2. DATA LOADING ---
        print(f"Downloading data for: {TICKERS}")
        prices = dm.get_stock_data(TICKERS, START, END)
        log_returns = dm.compute_log_returns(prices)
        
        # --- 3. PORTFOLIO ANALYSIS ---
        print("\n--- Portfolio Analysis ---")
        pt.plot_correlation_heatmap(log_returns)
        metrics = pt.calculate_portfolio_performance(WEIGHTS, log_returns)
        for k, v in metrics.items():
            print(f"   -> {k}: {v:.4f}")

        # --- 4. FOCUS ON SINGLE ASSET (AAPL) FOR OPTION PRICING ---
        # It's easier to demonstrate Option Pricing on a single asset first
        print("\n--- Option Pricing Module (Asset: AAPL) ---")
        
        aapl_prices = prices['AAPL'] if 'AAPL' in prices else prices.iloc[:, 0]
        aapl_ret = dm.compute_log_returns(aapl_prices)
        drift, sigma = dm.get_stats(aapl_ret)
        
        S0 = aapl_prices.iloc[-1].item()     # Spot Price
        sigma = sigma.item() * np.sqrt(252)  # Annualized Volatility
        K = S0 * STRIKE_PRICE_PCT            # Strike Price
        
        print(f"   -> Spot Price (S0): ${S0:.2f}")
        print(f"   -> Strike Price (K): ${K:.2f}")
        print(f"   -> Volatility (Annual): {sigma:.2%}")

        # A. BLACK-SCHOLES PRICE (The Theoretical Benchmark)
        bs_price = op.black_scholes_price(S0, K, TIME_TO_MATURITY, RISK_FREE_RATE, sigma, 'call')
        bs_delta = op.calculate_greeks(S0, K, TIME_TO_MATURITY, RISK_FREE_RATE, sigma, 'call')
        print(f"   -> [Reference] Black-Scholes Price: ${bs_price:.2f}")
        print(f"   -> [Reference] Delta: {bs_delta:.2f}")

        # B. MONTE CARLO PRICE (The Numerical Estimation)
        # We run a simulation specifically for AAPL to check convergence
        print("\n--- Verifying with Monte Carlo Simulation... ---")
        # Note: For risk-neutral pricing, we use (r - 0.5*sigma^2) instead of historical drift
        risk_neutral_drift = (RISK_FREE_RATE - 0.5 * sigma**2) / 252
        daily_vol = sigma / np.sqrt(252)
        
        # Run 5000 simulations for better precision
        sim_paths = mc.run_simulation(S0, risk_neutral_drift, daily_vol, 252, 5000)
        
        # Calculate Payoff for each scenario: Max(S_T - K, 0)
        final_prices = sim_paths[-1]
        payoffs = np.maximum(final_prices - K, 0)
        
        # Discount back to present value
        mc_price = np.exp(-RISK_FREE_RATE * TIME_TO_MATURITY) * payoffs.mean()
        
        print(f"   -> [Simulation] Monte Carlo Price: ${mc_price:.2f}")
        error = abs(bs_price - mc_price)
        print(f"   -> Difference (Error): ${error:.2f}")
        
        if error < 1.0:
            print("   => SUCCESS: Monte Carlo converged close to Black-Scholes!")
        else:
            print("   => NOTE: Increase iterations to reduce error.")

        # Visualisation of the Portfolio Simulation (Bonus)
        print("\n--- Visualizing Portfolio Trajectory ---")
        # ... (Code existant pour le portefeuille global) ...
        viz.plot_simulation(sim_paths)

    except Exception as e:
        print("\n!!! ERROR !!!")
        print(e)
        traceback.print_exc()

if __name__ == "__main__":
    main()