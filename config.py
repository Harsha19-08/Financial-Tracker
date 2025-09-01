# Global configuration for CrewAI Multi-Agent Investment System

INITIAL_INVESTMENT = 100000  # in INR

# Dynamic discovery settings - these will be fetched from real-time APIs
CRYPTO_DISCOVERY_LIMIT = 20  # Top N cryptocurrencies by market cap
STOCK_DISCOVERY_LIMIT = 30   # Top N Indian stocks by market cap

# API endpoints and settings - Multiple sources for reliability
CRYPTO_APIS = {
    'coincap': 'https://api.coincap.io/v2/assets',  # Fixed: correct endpoint
    'binance': 'https://api.binance.com/api/v3/ticker/24hr',  # Real-time, fast
    'coingecko_backup': 'https://api.coingecko.com/api/v3/coins/markets'  # Backup only
}

# Real-time stock data sources
STOCK_APIS = {
    'yahoo_screener': 'https://query1.finance.yahoo.com/v1/finance/screener',
    'nse_live': 'https://www.nseindia.com/api/equity-stockIndices?index=NIFTY%2050',
    'marketstack': 'http://api.marketstack.com/v1/eod/latest'  # Backup
}

# NSE indices for dynamic discovery (will fetch live data)
NSE_INDICES = ['NIFTY 50', 'NIFTY 100', 'NIFTY 200', 'NIFTY MIDCAP 100']

DATA_FOLDER = 'data/'
LOG_FOLDER = 'logs/'

# Performance analysis settings
LOOKBACK_DAYS = 30  # Days to look back for performance analysis
MIN_VOLUME_THRESHOLD = 1000000  # Minimum trading volume filter
API_TIMEOUT = 10  # Seconds timeout for API calls
RETRY_ATTEMPTS = 2  # Number of retry attempts for failed API calls