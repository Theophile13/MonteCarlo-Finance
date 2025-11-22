# 📈 Monte Carlo Asset Simulator & Option Pricing

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python)
![Finance](https://img.shields.io/badge/Quantitative-Finance-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Educational-orange?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-lightgrey?style=for-the-badge)

## 💼 Executive Summary

This project is a modular Python implementation designed for **quantitative financial modeling**. It bridges the gap between numerical simulation and analytical pricing methods.

The core objective is to simulate future asset price trajectories using **Stochastic Calculus** and validate the results against theoretical benchmarks. It features:
1.  **Monte Carlo Simulation:** Generates thousands of scenarios based on Geometric Brownian Motion (GBM).
2.  **Black-Scholes Model:** Computes exact European option prices to verify the convergence of the simulation.
3.  **Portfolio Management:** Analyzes diversification benefits via Correlation Matrices and Sharpe Ratio calculations.

---

## 🧮 Mathematical Framework

### 1. Geometric Brownian Motion (GBM)
The simulation engine relies on the discretized solution of the Stochastic Differential Equation (SDE) for stock motion. This assumes log-normal distribution of prices:

$$S_t = S_{t-1} \cdot \exp\left( (\mu - \frac{\sigma^2}{2})\Delta t + \sigma \sqrt{\Delta t} Z_t \right)$$

Where:
* $S_t$: Asset Price at time $t$
* $\mu$: Expected Return (Drift)
* $\sigma$: Historical Volatility
* $Z_t$: Standard Normal Random Variable $Z \sim N(0, 1)$

### 2. Model Validation (Black-Scholes-Merton)
To ensure the Monte Carlo engine is calibrated correctly, we compare the simulated price of a European Call Option against the analytical Black-Scholes formula:

$$C(S, t) = N(d_1)S_t - N(d_2)Ke^{-rt}$$

*This dual approach demonstrates the **Law of Large Numbers**: as the number of Monte Carlo iterations ($N$) increases, the simulated price converges to the theoretical Black-Scholes price.*

---

## 🏗️ Software Architecture

The codebase adheres to **Clean Code** principles, utilizing a modular design to separate data extraction, calculation logic, and visualization.

| Module | Responsibility |
| :--- | :--- |
| **`main.py`** | **Orchestrator**: Handles the workflow, error handling, and execution flow. |
| **`monte_carlo_engine.py`** | **Numerical Engine**: Vectorized NumPy implementation of GBM for high-performance simulation. |
| **`options_pricing.py`** | **Analytical Engine**: Contains Black-Scholes formulas and Greeks (Delta) calculations. |
| **`portfolio_tools.py`** | **Risk Analysis**: Computes Covariance, Correlation Heatmaps, and Portfolio Volatility. |
| **`data_manager.py`** | **ETL**: Extracts financial data via Yahoo Finance API, handles cleaning and log-return computation. |
| **`visualizer.py`** | **UI/UX**: Generates Matplotlib/Seaborn plots for trajectory analysis and distribution histograms. |

---

## 📊 Sample Output & Analysis

Upon execution, the system performs a real-time audit of a specific asset (e.g., AAPL) to validate the pricing model.

**Console Output Example:**
```text
--- Option Pricing Module (Asset: AAPL) ---
   -> Spot Price (S0): $190.73
   -> Strike Price (K): $209.80
   -> Volatility (Annual): 33.55%

   -> [Reference] Black-Scholes Price: $21.06
   -> [Reference] Delta: 0.50

--- Verifying with Monte Carlo Simulation... ---
   -> [Simulation] Monte Carlo Price: $21.75
   -> Difference (Error): $0.68
   => SUCCESS: Monte Carlo converged close to Black-Scholes!
```

### Visualizations Generated:
1. **Correlation Heatmap:** To assess portfolio diversification. 
2. **Monte Carlo Trajectories:** Visualizing volatility cones and potential future paths.
3. **Distribution Histogram:** Analyzing the "Fat Tails" and Value at Risk (VaR 95%).

---

## ⚠️ Disclaimer
*This software is for educational purposes only. It demonstrates the application of stochastic calculus in programming. It is not financial advice, and past performance is not indicative of future results.*

---

## 🚀 Setup & Execution Instructions
Follow these steps to run the simulation on your local machine.

**Prerequisites**
* Python 3.8+
* pip package manager

**1. Clone the repository** 
```bash
git clone [https://github.com/Theophile13/MonteCarlo-Finance.git](https://github.com/Theophile13/MonteCarlo-Finance.git)
cd MonteCarlo-Finance
```

**2. Create a virtual environment (recommended)**
```bash
python -m venv venv
venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Run the simulation(with your stocks of choice)**
```
python main.py
```