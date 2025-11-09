import pandas as pd
import yfinance as yf

def get_data(ticker_a, ticker_b, start_date, end_date):
    """
    Downloads historical 'Adj Close' prices for two tickers from Yahoo Finance.
    Handles changes in the yfinance API.
    """
    print(f"Downloading data for {ticker_a} and {ticker_b}...")
    try:
        data_downloaded = yf.download([ticker_a, ticker_b], start=start_date, end=end_date)
        
        if data_downloaded.empty:
            print("Error: No data downloaded. Check tickers and date range.")
            return None

        # The data we want ('Adj Close') is in a multi-level column.
        if 'Adj Close' in data_downloaded.columns.levels[0]:
             data = data_downloaded['Adj Close']
        else:
             print("Warning: 'Adj Close' not found. Falling back to 'Close'.")
             data = data_downloaded['Close']
       
        data = data.rename(columns={ticker_a: 'A', ticker_b: 'B'})

        if 'A' not in data.columns or 'B' not in data.columns:
             print(f"Error: Could not find columns 'A' or 'B' after rename.")
             return None
        
        data = data[['A', 'B']] 

        if data.isnull().values.any():
            print("Warning: Null values found. Filling forward.")
            data = data.ffill()
            data = data.bfill() 

        if data.isnull().values.any():
            print("Error: Data still contains NaNs after filling. Exiting.")
            return None
            
        print("Data downloaded and cleaned successfully.")
        return data
        
    except Exception as e:
         print(f"An unexpected error occurred in get_data: {e}")
         if 'data_downloaded' in locals():
            print("Downloaded data columns were:", data_downloaded.columns)
         return None