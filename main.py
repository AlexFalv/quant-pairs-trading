import config
import data_handler
import strategy
import backtester
import plotting

def run_strategy():
    """
    Main function to run the pairs trading strategy.
    """
    print("Starting pairs trading strategy...")
    
    # 1. Get Data
    data = data_handler.get_data(
        config.TICKER_A, 
        config.TICKER_B, 
        config.START_DATE, 
        config.END_DATE
    )
    
    if data is None:
        print("Failed to get data. Exiting.")
        return

    # 2. Find Co-integration and Spread
    hedge_ratio, p_value, spread = strategy.find_cointegration(data)
    
    if p_value is None:
        print("Stopping due to error in cointegration test.")
    elif p_value < 0.05: 
        # 3. Calculate Z-Score
        z_score = strategy.calculate_zscore(spread)
        
        # 4. Generate Signals
        signals = strategy.generate_signals(
            z_score, 
            config.ENTRY_THRESHOLD, 
            config.EXIT_THRESHOLD
        )
        
        # 5. Run Backtest
        portfolio = backtester.run_backtest(data, signals, hedge_ratio)
        
        # 6. Calculate Metrics
        total_return, sharpe_ratio = backtester.calculate_metrics(
            portfolio, 
            config.RISK_FREE_RATE
        )
        
        # 7. Plot Results
        plotting.plot_results(
            spread, 
            z_score, 
            portfolio, 
            config.ENTRY_THRESHOLD, 
            config.EXIT_THRESHOLD,
            config.TICKER_A,
            config.TICKER_B
        )
    else:
        print(f"P-value ({p_value:.4f}) is >= 0.05. The pair is not co-integrated. Stopping backtest.")

# This standard line ensures that run_strategy() only executes
# when you run this file directly (e.g., `python main.py`)
if __name__ == "__main__":
    run_strategy()