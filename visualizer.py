import matplotlib.pyplot as plt
import numpy as np

def plot_simulation(price_paths):
    """
    Visualizes the Monte Carlo simulation paths and the final price distribution.
    """
    last_prices = price_paths[-1]  # Prices on the final simulated day
    
    # Initialize figure with 2 subplots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    # --- Plot 1: Simulation Paths (Spaghetti Plot) ---
    ax1.plot(price_paths[:, :50], alpha=0.4)  # Show only first 50 paths for clarity
    ax1.plot(price_paths.mean(axis=1), color='black', linewidth=3, linestyle='--', label='Mean Path')
    ax1.set_title("Monte Carlo Simulation (First 50 Scenarios)")
    ax1.set_xlabel("Days")
    ax1.set_ylabel("Price ($)")
    ax1.legend()
    
    # --- Plot 2: Final Price Distribution (Histogram) ---
    ax2.hist(last_prices, bins=50, color='skyblue', edgecolor='black')
    
    # Add Mean line
    mean_price = last_prices.mean()
    ax2.axvline(mean_price, color='red', linestyle='dashed', linewidth=2, label=f'Mean: ${mean_price:.2f}')
    
    # Add VaR (Value at Risk) line at 95% confidence level
    # Meaning: In the worst 5% of cases, the price will be below this line
    var_95 = np.percentile(last_prices, 5)
    ax2.axvline(var_95, color='orange', linestyle='dashed', linewidth=2, label=f'VaR 95%: ${var_95:.2f}')
    
    ax2.set_title("Distribution of Final Prices (Histogram)")
    ax2.set_xlabel("Final Price ($)")
    ax2.legend()
    
    plt.tight_layout()
    plt.show()