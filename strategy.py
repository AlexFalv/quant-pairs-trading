import pandas as pd
import statsmodels.api as sm
from statsmodels.tsa.stattools import coint

def find_cointegration(data):
    """
    Tests for co-integration between two price series using the Engle-Granger test.
    Returns the hedge ratio, p-value, and spread.
    """
    print("Finding co-integration...")
    
    model_b = sm.add_constant(data['B'])
    model = sm.OLS(data['A'], model_b)
    results = model.fit()
    
    if 'B' not in results.params:
        print("Error: 'B' was not a parameter in the regression. Check data.")
        return None, None, None

    hedge_ratio = results.params['B']
    spread = data['A'] - hedge_ratio * data['B']
    
    try:
        _, p_value, _ = coint(data['A'], data['B'])
    except Exception as e:
        print(f"Error running cointegration test: {e}")
        return hedge_ratio, None, spread 
    
    print(f"Hedge Ratio (Beta): {hedge_ratio:.4f}")
    print(f"Co-integration Test P-Value: {p_value:.4f}")
    
    if p_value < 0.05:
        print("Result: The pair is likely co-integrated (p < 0.05).")
    else:
        print("Result: The pair is NOT likely co-integrated (p >= 0.05).")
        
    return hedge_ratio, p_value, spread

def calculate_zscore(spread):
    """
    Calculates the Z-score of a time series (the spread).
    Uses an expanding window to prevent lookahead bias.
    """
    expanding_mean = spread.expanding(min_periods=2).mean()
    expanding_std = spread.expanding(min_periods=2).std()
    
    expanding_std = expanding_std.fillna(1)
    
    z_score = (spread - expanding_mean) / expanding_std
    return z_score.fillna(0)

def generate_signals(z_score, entry_threshold, exit_threshold):
    """
    Generates trading signals based on Z-score thresholds.
    -1: Short the spread (Sell A, Buy B)
     1: Long the spread (Buy A, Sell B)
     0: No position
    """
    signals = pd.Series(index=z_score.index, dtype=int)
    position = 0 

    for i in range(len(z_score)):
        z = z_score[i]
        
        if position == 0:
            if z > entry_threshold:
                position = -1  # Short spread
            elif z < -entry_threshold:
                position = 1   # Long spread
        
        elif position == -1:
            if z < exit_threshold: # Exit short
                position = 0  
        
        elif position == 1:
            if z > -exit_threshold: # Exit long
                position = 0
        
        signals[i] = position

    return signals.shift(1).fillna(0)