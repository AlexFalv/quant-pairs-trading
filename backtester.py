import pandas as pd
import numpy as np

def run_backtest(data, signals, hedge_ratio):
    """
    Runs a vectorized backtest on the trading signals.
    Calculates portfolio holdings and daily returns.
    """
    print("Running backtest...")
    
    portfolio = pd.DataFrame(index=data.index)
    portfolio['A_price'] = data['A']
    portfolio['B_price'] = data['B']
    portfolio['signal'] = signals
    
    portfolio['A_weight'] = signals
    portfolio['B_weight'] = -signals * hedge_ratio
    
    portfolio['A_returns'] = data['A'].pct_change().fillna(0)
    portfolio['B_returns'] = data['B'].pct_change().fillna(0)
    
    portfolio['strategy_returns'] = (
        portfolio['A_weight'] * portfolio['A_returns'] +
        portfolio['B_weight'] * portfolio['B_returns']
    )
    
    portfolio['cumulative_pnl'] = (1 + portfolio['strategy_returns']).cumprod()
    
    return portfolio

def calculate_metrics(portfolio, risk_free_rate):
    """
    Calculates total return and annualized Sharpe Ratio.
    """
    total_return = portfolio['cumulative_pnl'].iloc[-1] - 1
    
    daily_returns = portfolio['strategy_returns']
    trading_days = 252
    
    daily_risk_free = (1 + risk_free_rate)**(1/trading_days) - 1
    excess_returns = daily_returns - daily_risk_free
    
    if excess_returns.std() == 0:
        sharpe_ratio = 0.0
    else:
        sharpe_ratio = np.sqrt(trading_days) * (
            excess_returns.mean() / excess_returns.std()
        )
    
    print("\n--- Backtest Performance ---")
    print(f"Total Return: {total_return * 100:.2f}%")
    print(f"Annualized Sharpe Ratio: {sharpe_ratio:.2f}")
    
    return total_return, sharpe_ratio