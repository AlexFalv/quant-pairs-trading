Statistical Arbitrage (Pairs Trading) Backtester

This project is a complete Python-based backtester for a statistical arbitrage (pairs trading) strategy. It analyzes a pair of historically correlated stocks (e.g., Coca-Cola vs. Pepsi) to identify and capitalize on temporary price-spread deviations.

The workflow is as follows:

Hypothesis: Two stocks (KO and PEP) are co-integrated.

Analysis: Download historical price data and use the Engle-Granger test to confirm co-integration.

Strategy: Model the spread between the two stocks. When the spread widens beyond a set threshold (e.g., 2 standard deviations), short the spread. When it narrows, long the spread.

Backtest: A simple, vectorized backtester (using NumPy and Pandas) simulates this strategy on historical data.

Result: Calculate and visualize the strategy's performance, primarily the total PnL and Sharpe Ratio.

1. Project Components

pairs_backtester.py: The main Python script containing all functions for data retrieval, statistical analysis, signal generation, backtesting, and visualization.

README.md: This file, providing a complete overview and guide.

.gitignore: A standard git ignore file for Python projects.

2. How to Run This Project

Step 2.1: Local Setup & Virtual Environment

Clone the repository:

git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
cd YOUR_REPO_NAME


Create and activate a virtual environment:

# Create the environment
python -m venv venv

# Activate on Windows
.\venv\Scripts\activate

# Activate on Mac/Linux
source venv/bin/activate


Install required libraries:
A requirements.txt file is recommended, but you can install them manually:

pip install pandas numpy yfinance statsmodels matplotlib


Step 2.2: Execute the Backtest

With your virtual environment active, simply run the Python script from your terminal:

python pairs_backtester.py


The script will:

Print the co-integration test results to your console.

Print the final performance metrics (Total Return and Sharpe Ratio).

Generate and display matplotlib plots showing the spread, Z-score, and strategy performance (PnL).

3. Code & Strategy Explained

get_data(...)

Downloads historical Adjusted Close prices for two tickers from Yahoo Finance (yfinance).

find_cointegration(...)

This is the core statistical test.

It runs an Ordinary Least Squares (OLS) regression to find the optimal hedge ratio (beta) between the two stocks.

It calculates the spread (or residual) based on this hedge ratio.

It runs the Engle-Granger co-integration test (coint) on the spread.

A p-value < 0.05 from this test indicates that the two stocks are likely co-integrated, and the strategy is statistically valid.

calculate_zscore(...)

Standardizes the spread by calculating its Z-score (how many standard deviations it is from its mean). This allows us to set universal trading thresholds.

generate_signals(...)

Implements the mean-reversion trading logic:

z_score > entry_threshold: Spread is "too wide." We short the spread (Signal = -1).

z_score < -entry_threshold: Spread is "too narrow." We long the spread (Signal = 1).

abs(z_score) < exit_threshold: Spread has reverted. We exit the position (Signal = 0).

run_backtest(...)

A vectorized (no-loop) backtest that calculates the strategy's daily returns. It shifts the signal by one day (.shift(1)) to avoid look-ahead bias.

calculate_metrics(...)

Calculates the two key performance indicators:

Total Return: The total profit and loss over the backtest period.

Annualized Sharpe Ratio: The measure of risk-adjusted return (a value > 1 is generally considered good).

plot_results(...)

Generates plots to visually inspect the strategy's behavior and performance.