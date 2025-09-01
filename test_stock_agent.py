from agents import StockDataAgent
from utils import get_date_range

if __name__ == '__main__':
    agent = StockDataAgent()
    stocks = ['RELIANCE.NS', 'TCS.NS']
    start_date, end_date = get_date_range(months=1)  # Test with 1 month for speed
    print(f"Fetching historical data for {stocks} from {start_date} to {end_date}...")
    historical = agent.fetch_historical(stocks, start_date, end_date)
    for stock, df in historical.items():
        print(f"\nHistorical data for {stock}:")
        if df is None or df.empty:
            print(f"No data returned for {stock} or DataFrame is empty.")
        else:
            print(df.head())
    print(f"\nFetching real-time prices for {stocks}...")
    realtime = agent.fetch_realtime(stocks)
    if not realtime:
        print("No real-time price data returned.")
    else:
        print("Real-time prices:", realtime)