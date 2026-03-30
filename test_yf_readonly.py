import os
import yfinance as yf
import traceback

def main():
    os.chdir('/usr') # Read only
    ticker = yf.Ticker("RELIANCE.NS")
    try:
        print("Fetching history...")
        hist = ticker.history(period="1mo")
        print("Success!", len(hist), "rows")
    except Exception as e:
        print("Exception during fetch:")
        traceback.print_exc()

if __name__ == '__main__':
    main()
