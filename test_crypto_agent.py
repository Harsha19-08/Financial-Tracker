from agents import CryptoDataAgent
from utils import get_date_range

if __name__ == '__main__':
    agent = CryptoDataAgent()
    coins = ['bitcoin', 'ethereum']
    start_date, end_date = get_date_range(months=1)  # Test with 1 month for speed
    print(f"Fetching historical data for {coins} from {start_date} to {end_date}...")
    historical = agent.fetch_historical(coins, start_date, end_date)
    for coin, df in historical.items():
        print(f"\nHistorical data for {coin}:")
        if df is None or df.empty:
            print(f"No data returned for {coin} or DataFrame is empty.")
        else:
            print(df.head())
    print(f"\nFetching real-time prices for {coins}...")
    realtime = agent.fetch_realtime(coins)
    if not realtime:
        print("No real-time price data returned.")
    else:
        print("Real-time prices:", realtime)