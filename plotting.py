import matplotlib.pyplot as plt

def plot_results(spread, z_score, portfolio, entry_threshold, exit_threshold, ticker_a, ticker_b):
    """
    Generates plots for spread, Z-score with thresholds, and PnL.
    
    Note: We pass in ticker_a and ticker_b so the plot titles
    are accurate, which is better than using global variables.
    """
    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(14, 10), sharex=True)
    
    ax1.plot(spread.index, spread)
    ax1.set_title(f'Pair Spread ({ticker_a} - Beta * {ticker_b})')
    ax1.set_ylabel('Spread')
    ax1.grid(True)
    
    ax2.plot(z_score.index, z_score, label='Z-Score')
    ax2.axhline(entry_threshold, color='red', linestyle='--', label=f'Entry Threshold ({entry_threshold})')
    ax2.axhline(-entry_threshold, color='red', linestyle='--')
    ax2.axhline(exit_threshold, color='green', linestyle='--', label=f'Exit Threshold ({exit_threshold})')
    ax2.axhline(-exit_threshold, color='green', linestyle='--')
    ax2.set_title('Spread Z-Score')
    ax2.set_ylabel('Z-Score')
    ax2.legend()
    ax2.grid(True)
    
    ax3.plot(portfolio.index, portfolio['cumulative_pnl'], label='Strategy PnL')
    ax3.set_title('Cumulative Strategy Performance')
    ax3.set_ylabel('Cumulative Returns ($)')
    ax3.set_xlabel('Date')
    ax3.legend()
    ax3.grid(True)
    
    plt.tight_layout()
    plt.show()