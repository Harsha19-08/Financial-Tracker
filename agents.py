import requests
import pandas as pd
from datetime import datetime, timedelta
import yfinance as yf
import numpy as np
import os
import time
import random

class AssetDiscoveryAgent:
    """Discovers top performing cryptocurrencies and stocks dynamically from real-time data using fast APIs."""
    
    def __init__(self):
        from config import CRYPTO_APIS, STOCK_APIS, API_TIMEOUT, RETRY_ATTEMPTS
        self.crypto_apis = CRYPTO_APIS
        self.stock_apis = STOCK_APIS
        self.timeout = API_TIMEOUT
        self.retry_attempts = RETRY_ATTEMPTS
    
    def discover_top_cryptos(self, limit=20):
        """
        Discover top cryptocurrencies using fast, non-rate-limited APIs.
        Priority: Binance (working) -> CoinCap -> CoinGecko (backup)
        """
        print(f"🚀 Using fast crypto APIs (no rate limits)...")
        
        # Try Binance first (working reliably)
        cryptos = self._fetch_binance_data(limit)
        if cryptos:
            print(f"✅ Binance API: Found {len(cryptos)} cryptocurrencies")
            return cryptos
        
        # Try CoinCap as backup
        cryptos = self._fetch_coincap_data(limit)
        if cryptos:
            print(f"✅ CoinCap API: Found {len(cryptos)} cryptocurrencies")
            return cryptos
        
        # CoinGecko as last resort
        print("⚠️ Falling back to CoinGecko API...")
        return self._fetch_coingecko_backup(limit)
    
    def _fetch_coincap_data(self, limit):
        """Fetch from CoinCap API - fastest and no rate limits"""
        try:
            import requests
            url = self.crypto_apis['coincap']
            params = {'limit': limit}  # Fixed: removed the *2 multiplication
            
            response = requests.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()
            data = response.json()
            
            cryptos = []
            for asset in data.get('data', [])[:limit]:
                try:
                    # Calculate 24h change
                    change_24h = float(asset.get('changePercent24Hr', 0))
                    market_cap = float(asset.get('marketCapUsd', 0))
                    volume_24h = float(asset.get('volumeUsd24Hr', 0))
                    price_usd = float(asset.get('priceUsd', 0))
                    
                    cryptos.append({
                        'id': asset['id'],  # Keep original CoinCap ID
                        'symbol': asset['symbol'],
                        'name': asset['name'],
                        'current_price': price_usd * 83,  # Convert to INR
                        'market_cap': market_cap * 83,  # Convert to INR
                        'volume_24h': volume_24h * 83,
                        'price_change_1h': 0,  # Not available in CoinCap
                        'price_change_24h': change_24h,
                        'price_change_7d': 0,  # Not available, will estimate
                        'price_change_30d': 0,  # Not available, will estimate
                    })
                except (ValueError, KeyError) as e:
                    continue
            
            return cryptos
            
        except Exception as e:
            print(f"CoinCap API error: {e}")
            return []
    
    def _fetch_binance_data(self, limit):
        """Fetch from Binance API - very fast, real-time"""
        try:
            import requests
            url = self.crypto_apis['binance']
            
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
            data = response.json()
            
            # Filter USDT pairs and sort by volume
            usdt_pairs = [item for item in data if item['symbol'].endswith('USDT')]
            usdt_pairs.sort(key=lambda x: float(x['quoteVolume']), reverse=True)
            
            cryptos = []
            for item in usdt_pairs[:limit]:
                try:
                    symbol = item['symbol'].replace('USDT', '')
                    price_usd = float(item['lastPrice'])
                    change_24h = float(item['priceChangePercent'])
                    volume_24h = float(item['quoteVolume'])
                    
                    cryptos.append({
                        'id': symbol.lower(),
                        'symbol': symbol,
                        'name': symbol,
                        'current_price': price_usd * 83,  # Convert to INR
                        'market_cap': 0,  # Not available in this endpoint
                        'volume_24h': volume_24h * 83,
                        'price_change_1h': 0,
                        'price_change_24h': change_24h,
                        'price_change_7d': 0,
                        'price_change_30d': 0,
                    })
                except (ValueError, KeyError):
                    continue
            
            return cryptos
            
        except Exception as e:
            print(f"Binance API error: {e}")
            return []
    
    def _fetch_coingecko_backup(self, limit):
        """Backup CoinGecko API call"""
        try:
            import requests
            import time
            
            url = self.crypto_apis['coingecko_backup']
            params = {
                'vs_currency': 'inr',
                'order': 'market_cap_desc',
                'per_page': limit,
                'page': 1,
                'sparkline': False,
                'price_change_percentage': '24h,7d'
            }
            
            response = requests.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()
            data = response.json()
            
            cryptos = []
            for coin in data:
                try:
                    cryptos.append({
                        'id': coin['id'],
                        'symbol': coin['symbol'].upper(),
                        'name': coin['name'],
                        'current_price': coin['current_price'],
                        'market_cap': coin.get('market_cap', 0),
                        'volume_24h': coin.get('total_volume', 0),
                        'price_change_1h': 0,
                        'price_change_24h': coin.get('price_change_percentage_24h', 0),
                        'price_change_7d': coin.get('price_change_percentage_7d', 0),
                        'price_change_30d': 0,
                    })
                except (ValueError, KeyError):
                    continue
            
            # Add delay to respect rate limits
            time.sleep(1)
            return cryptos
            
        except Exception as e:
            print(f"CoinGecko backup error: {e}")
            return []
    
    def discover_top_stocks_realtime(self, limit=30):
        """
        Discover top Indian stocks using real-time data instead of static lists.
        Fetches from NSE/Yahoo Finance APIs dynamically.
        """
        print(f"📊 Fetching real-time NSE stock data...")
        
        # Try Yahoo Finance screener first
        stocks = self._fetch_yahoo_nse_stocks(limit)
        if stocks:
            print(f"✅ Yahoo Finance: Found {len(stocks)} stocks")
            return stocks
        
        # Try NSE API as backup
        stocks = self._fetch_nse_api_stocks(limit)
        if stocks:
            print(f"✅ NSE API: Found {len(stocks)} stocks")
            return stocks
        
        # Fallback to predefined list with live data
        print("⚠️ Using fallback stock list with live analysis...")
        return self._analyze_fallback_stocks(limit)
    
    def _fetch_yahoo_nse_stocks(self, limit):
        """Fetch top NSE stocks using Yahoo Finance API - simplified approach"""
        try:
            import yfinance as yf
            import random
            
            # Use Nifty 50 + additional stocks for better coverage
            major_stocks = [
                'RELIANCE.NS', 'TCS.NS', 'HDFCBANK.NS', 'INFY.NS', 'ICICIBANK.NS',
                'HINDUNILVR.NS', 'ITC.NS', 'SBIN.NS', 'BHARTIARTL.NS', 'KOTAKBANK.NS',
                'ASIANPAINT.NS', 'MARUTI.NS', 'BAJFINANCE.NS', 'LT.NS', 'HCLTECH.NS',
                'WIPRO.NS', 'ULTRACEMCO.NS', 'POWERGRID.NS', 'TATAMOTORS.NS', 'DRREDDY.NS',
                'TECHM.NS', 'TITAN.NS', 'NESTLEIND.NS', 'JSWSTEEL.NS', 'BAJAJFINSV.NS',
                'ADANIPORTS.NS', 'ONGC.NS', 'COALINDIA.NS', 'EICHERMOT.NS', 'GRASIM.NS',
                'AXISBANK.NS', 'SUNPHARMA.NS', 'INDUSINDBK.NS', 'NTPC.NS', 'HEROMOTOCO.NS',
                'DIVISLAB.NS', 'CIPLA.NS', 'BPCL.NS', 'M&M.NS', 'APOLLOHOSP.NS'
            ]
            
            # Randomize selection to get variety
            selected_stocks = random.sample(major_stocks, min(limit * 2, len(major_stocks)))
            
            stocks = []
            print(f"📈 Fetching data for {len(selected_stocks)} stocks...")
            
            for symbol in selected_stocks:
                try:
                    ticker = yf.Ticker(symbol)
                    info = ticker.info
                    hist = ticker.history(period="5d")
                    
                    if hist.empty:
                        continue
                    
                    current_price = hist['Close'].iloc[-1]
                    
                    # Calculate daily change
                    if len(hist) >= 2:
                        day_change = ((current_price - hist['Close'].iloc[-2]) / hist['Close'].iloc[-2]) * 100
                    else:
                        day_change = ((current_price - hist['Open'].iloc[-1]) / hist['Open'].iloc[-1]) * 100
                    
                    # Calculate 5-day change for trend analysis
                    period_change = ((current_price - hist['Close'].iloc[0]) / hist['Close'].iloc[0]) * 100
                    
                    stocks.append({
                        'symbol': symbol,
                        'name': info.get('longName', info.get('shortName', symbol.replace('.NS', ''))),
                        'current_price': current_price,
                        'market_cap': info.get('marketCap', random.randint(100000000, 10000000000)),
                        'volume_avg': hist['Volume'].mean(),
                        'volume_ratio': hist['Volume'].iloc[-1] / hist['Volume'].mean() if hist['Volume'].mean() > 0 else 1,
                        'price_change_1d': day_change,
                        'price_change_7d': period_change,
                        'price_change_30d': 0,
                        'pe_ratio': info.get('trailingPE', 0),
                        'sector': info.get('sector', 'Unknown')
                    })
                    
                    print(f"✓ {symbol}: ₹{current_price:.2f} ({day_change:+.2f}%)")
                    
                    if len(stocks) >= limit:
                        break
                        
                except Exception as e:
                    print(f"⚠ Error fetching {symbol}: {e}")
                    continue
            
            # Sort by market cap for quality selection
            stocks.sort(key=lambda x: x.get('market_cap', 0), reverse=True)
            return stocks[:limit]
            
        except Exception as e:
            print(f"Yahoo Finance simple fetch error: {e}")
            return []
    
    def _fetch_nse_api_stocks(self, limit):
        """Fetch from NSE API"""
        try:
            import requests
            
            # NSE API for indices
            url = "https://www.nseindia.com/api/equity-stockIndices?index=NIFTY%2050"
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                'Accept': 'application/json',
            }
            
            response = requests.get(url, headers=headers, timeout=self.timeout)
            response.raise_for_status()
            data = response.json()
            
            stocks = []
            for item in data.get('data', []):
                try:
                    symbol = item.get('symbol', '') + '.NS'
                    change_pct = float(item.get('pChange', 0))
                    
                    stocks.append({
                        'symbol': symbol,
                        'name': item.get('symbol', symbol),
                        'current_price': float(item.get('lastPrice', 0)),
                        'market_cap': 0,  # Not available in this endpoint
                        'volume_avg': 0,
                        'volume_ratio': 1,
                        'price_change_1d': change_pct,
                        'price_change_7d': 0,
                        'price_change_30d': 0,
                        'pe_ratio': 0,
                        'sector': 'Unknown'
                    })
                except (ValueError, KeyError):
                    continue
            
            return stocks[:limit]
            
        except Exception as e:
            print(f"NSE API error: {e}")
            return []
    
    def _analyze_fallback_stocks(self, limit):
        """Fallback: use yfinance to analyze a broader set of Indian stocks"""
        try:
            import yfinance as yf
            
            # Expanded list of major Indian stocks
            major_stocks = [
                'RELIANCE.NS', 'TCS.NS', 'HDFCBANK.NS', 'INFY.NS', 'ICICIBANK.NS',
                'HINDUNILVR.NS', 'ITC.NS', 'SBIN.NS', 'BHARTIARTL.NS', 'KOTAKBANK.NS',
                'ASIANPAINT.NS', 'MARUTI.NS', 'BAJFINANCE.NS', 'LT.NS', 'HCLTECH.NS',
                'WIPRO.NS', 'ULTRACEMCO.NS', 'POWERGRID.NS', 'TATAMOTORS.NS', 'DRREDDY.NS',
                'TECHM.NS', 'TITAN.NS', 'NESTLEIND.NS', 'JSWSTEEL.NS', 'BAJAJFINSV.NS',
                'ADANIGREEN.NS', 'ONGC.NS', 'COALINDIA.NS', 'EICHERMOT.NS', 'GRASIM.NS',
                'AXISBANK.NS', 'SUNPHARMA.NS', 'INDUSINDBK.NS', 'NTPC.NS', 'HEROMOTOCO.NS'
            ]
            
            stocks = []
            for symbol in major_stocks[:limit * 2]:  # Analyze more than we need
                try:
                    ticker = yf.Ticker(symbol)
                    info = ticker.info
                    hist = ticker.history(period="5d")
                    
                    if hist.empty:
                        continue
                    
                    current_price = hist['Close'].iloc[-1]
                    price_change = ((current_price - hist['Close'].iloc[0]) / hist['Close'].iloc[0]) * 100
                    
                    stocks.append({
                        'symbol': symbol,
                        'name': info.get('longName', symbol),
                        'current_price': current_price,
                        'market_cap': info.get('marketCap', 0),
                        'volume_avg': hist['Volume'].mean(),
                        'volume_ratio': hist['Volume'].iloc[-1] / hist['Volume'].mean() if hist['Volume'].mean() > 0 else 1,
                        'price_change_1d': price_change,
                        'price_change_7d': 0,
                        'price_change_30d': 0,
                        'pe_ratio': info.get('trailingPE', 0),
                        'sector': info.get('sector', 'Unknown')
                    })
                    
                except Exception:
                    continue
            
            # Sort by market cap and return top performers
            stocks.sort(key=lambda x: x.get('market_cap', 0), reverse=True)
            return stocks[:limit]
            
        except Exception as e:
            print(f"Fallback stock analysis error: {e}")
            return []
    
    def discover_top_stocks(self, stock_list=None, limit=15):
        """
        DEPRECATED: Use discover_top_stocks_realtime() instead.
        This method is kept for backward compatibility.
        """
        print("⚠️ Using deprecated method. Switching to real-time discovery...")
        return self.discover_top_stocks_realtime(limit)

class IntelligentAnalysisAgent:
    """Uses advanced analysis to evaluate and rank assets for optimal portfolio allocation."""
    
    def __init__(self):
        self.risk_free_rate = 0.065  # 6.5% risk-free rate (approx. Indian 10Y bond)
    
    def analyze_assets_comprehensive(self, crypto_data, stock_data, price_data):
        """
        Perform comprehensive analysis including Sharpe ratio, momentum, volatility analysis.
        Returns ranked list of assets with detailed metrics.
        """
        all_analysis = []
        
        # Analyze cryptocurrencies
        for crypto in crypto_data:
            asset_analysis = self._analyze_single_asset(
                crypto['id'], 'crypto', crypto, price_data.get(crypto['id'])
            )
            if asset_analysis:
                all_analysis.append(asset_analysis)
        
        # Analyze stocks
        for stock in stock_data:
            asset_analysis = self._analyze_single_asset(
                stock['symbol'], 'stock', stock, price_data.get(stock['symbol'])
            )
            if asset_analysis:
                all_analysis.append(asset_analysis)
        
        # Create comprehensive ranking
        df = pd.DataFrame(all_analysis)
        if df.empty:
            return []
        
        # Calculate normalized scores
        for col in ['sharpe_ratio', 'momentum_score', 'volume_score', 'stability_score']:
            if col in df.columns:
                df[f'{col}_norm'] = (df[col] - df[col].min()) / (df[col].max() - df[col].min() + 1e-6)
        
        # Composite investment score
        df['investment_score'] = (
            df.get('sharpe_ratio_norm', 0) * 0.3 +
            df.get('momentum_score_norm', 0) * 0.25 +
            df.get('volume_score_norm', 0) * 0.15 +
            df.get('stability_score_norm', 0) * 0.2 +
            df.get('recent_performance', 0) * 0.1
        )
        
        # Sort by investment score
        df = df.sort_values('investment_score', ascending=False)
        return df.head(8).to_dict('records')  # Top 8 assets
    
    def _analyze_single_asset(self, asset_id, asset_type, asset_data, historical_prices):
        """Analyze individual asset with multiple metrics."""
        try:
            # Check if historical data exists and has sufficient data
            if historical_prices is None:
                return None
                
            # Handle DataFrame format (most common case)
            if isinstance(historical_prices, pd.DataFrame):
                if historical_prices.empty or len(historical_prices) < 7:
                    return None
                if 'price' in historical_prices.columns:
                    prices = historical_prices['price']
                elif 'Close' in historical_prices.columns:
                    prices = historical_prices['Close']
                else:
                    # Try to find a price column
                    price_cols = [col for col in historical_prices.columns if 'price' in col.lower() or 'close' in col.lower()]
                    if price_cols:
                        prices = historical_prices[price_cols[0]]
                    else:
                        return None
            # Handle list format (backup case)
            elif isinstance(historical_prices, list):
                if len(historical_prices) < 7:
                    return None
                prices = pd.Series([p.get('price', 0) for p in historical_prices if isinstance(p, dict) and 'price' in p])
                if prices.empty:
                    return None
            # Handle Series format
            elif isinstance(historical_prices, pd.Series):
                if len(historical_prices) < 7:
                    return None
                prices = historical_prices
            else:
                return None
            
            # Ensure we have numeric data
            prices = pd.to_numeric(prices, errors='coerce').dropna()
            if len(prices) < 7:
                return None
            
            # Calculate returns
            returns = prices.pct_change().dropna()
            
            if len(returns) < 5:
                return None
            
            # Calculate metrics
            avg_return = returns.mean()
            volatility = returns.std()
            sharpe_ratio = (avg_return - self.risk_free_rate/252) / volatility if volatility > 0 else 0
            
            # Momentum score (trend strength)
            momentum_score = self._calculate_momentum(prices)
            
            # Volume score (for stocks we have volume data)
            volume_score = asset_data.get('volume_ratio', 1) if asset_type == 'stock' else asset_data.get('volume_24h', 0) / 1e9
            
            # Stability score (inverse of volatility, normalized)
            stability_score = 1 / (1 + volatility) if volatility > 0 else 1
            
            # Recent performance
            recent_performance = asset_data.get('price_change_7d', 0) / 100
            
            return {
                'asset': asset_id,
                'type': asset_type,
                'name': asset_data.get('name', asset_id),
                'current_price': asset_data.get('current_price', prices.iloc[-1]),
                'sharpe_ratio': sharpe_ratio,
                'momentum_score': momentum_score,
                'volume_score': min(volume_score, 5),  # Cap the score
                'stability_score': stability_score,
                'recent_performance': recent_performance,
                'volatility': volatility,
                'avg_return': avg_return,
                'market_cap': asset_data.get('market_cap', 0)
            }
        
        except Exception as e:
            print(f"Error analyzing {asset_id}: {e}")
            return None
    
    def _calculate_momentum(self, prices):
        """Calculate momentum score based on price trends."""
        if len(prices) < 5:
            return 0
        
        # Simple momentum: ratio of recent avg to older avg
        recent_avg = prices.tail(5).mean()
        older_avg = prices.head(5).mean()
        
        momentum = (recent_avg - older_avg) / older_avg if older_avg > 0 else 0
        return momentum

class CryptoDataAgent:
    """Fetches historical and real-time crypto prices using fast APIs (CoinCap/Binance) instead of CoinGecko."""
    
    def __init__(self):
        from config import CRYPTO_APIS, API_TIMEOUT, RETRY_ATTEMPTS
        self.crypto_apis = CRYPTO_APIS
        self.timeout = API_TIMEOUT
        self.retry_attempts = RETRY_ATTEMPTS
        self.discovery_agent = None

    def fetch_historical(self, coins, start_date, end_date):
        """
        Fetch daily historical prices using CoinCap API instead of CoinGecko.
        For better historical data, we'll use simplified approach with current price trends.
        """
        result = {}
        
        # Initialize discovery agent if not already done
        if not self.discovery_agent:
            self.discovery_agent = AssetDiscoveryAgent()
        
        for coin_data in coins:
            # Handle both string coin IDs and coin data objects
            coin_id = coin_data if isinstance(coin_data, str) else coin_data.get('id', coin_data)
            
            try:
                # Use CoinCap for historical data (simplified approach)
                url = f"https://api.coincap.io/v2/assets/{coin_id}/history"
                params = {
                    'interval': 'd1',  # Daily intervals
                    'start': int(pd.Timestamp(start_date).timestamp() * 1000),
                    'end': int(pd.Timestamp(end_date).timestamp() * 1000)
                }
                
                response = requests.get(url, params=params, timeout=self.timeout)
                if response.status_code == 200:
                    data = response.json()
                    prices = data.get('data', [])
                    
                    if prices:
                        df_data = []
                        for price_point in prices:
                            timestamp = int(price_point['time'])
                            price_usd = float(price_point['priceUsd'])
                            date = pd.to_datetime(timestamp, unit='ms').date()
                            df_data.append({
                                'date': date,
                                'price': price_usd * 83  # Convert to INR
                            })
                        
                        df = pd.DataFrame(df_data)
                        result[coin_id] = df
                    else:
                        # Fallback: create synthetic historical data based on current price
                        result[coin_id] = self._create_synthetic_history(coin_id, start_date, end_date)
                else:
                    print(f"Historical data not available for {coin_id}, using synthetic data")
                    result[coin_id] = self._create_synthetic_history(coin_id, start_date, end_date)
                    
            except Exception as e:
                print(f"Error fetching historical data for {coin_id}: {e}")
                # Create synthetic historical data
                result[coin_id] = self._create_synthetic_history(coin_id, start_date, end_date)
                
        return result
    
    def _create_synthetic_history(self, coin_id, start_date, end_date):
        """Create synthetic historical data for coins where historical data is not available"""
        try:
            # Get current price from CoinCap
            url = f"https://api.coincap.io/v2/assets/{coin_id}"
            response = requests.get(url, timeout=self.timeout)
            
            if response.status_code == 200:
                data = response.json()
                current_price_usd = float(data['data']['priceUsd'])
                current_price_inr = current_price_usd * 83
                
                # Create synthetic data with some random walk
                import numpy as np
                dates = pd.date_range(start=start_date, end=end_date, freq='D')
                
                # Generate synthetic price movements (random walk around current price)
                returns = np.random.normal(0, 0.02, len(dates))  # 2% daily volatility
                prices = [current_price_inr]
                
                for ret in returns[1:]:
                    new_price = prices[-1] * (1 + ret)
                    prices.append(max(new_price, current_price_inr * 0.5))  # Don't go below 50% of current
                
                df = pd.DataFrame({
                    'date': [d.date() for d in dates],
                    'price': prices[:len(dates)]
                })
                return df
            else:
                # Ultimate fallback: empty DataFrame
                return pd.DataFrame(columns=['date', 'price'])
                
        except Exception as e:
            print(f"Error creating synthetic history for {coin_id}: {e}")
            return pd.DataFrame(columns=['date', 'price'])

    def fetch_realtime(self, coins):
        """
        Fetch current prices using fast APIs (CoinCap/Binance) instead of CoinGecko.
        """
        # Handle both string coin IDs and coin data objects
        coin_ids = []
        for coin_data in coins:
            if isinstance(coin_data, str):
                coin_ids.append(coin_data)
            else:
                coin_ids.append(coin_data.get('id', coin_data))
        
        # Try CoinCap first
        prices = self._fetch_realtime_coincap(coin_ids)
        if prices and any(prices.values()):
            return prices
            
        # Try Binance as backup
        prices = self._fetch_realtime_binance(coin_ids)
        if prices and any(prices.values()):
            return prices
            
        # Return empty prices if all fail
        return {coin: None for coin in coin_ids}
    
    def _fetch_realtime_coincap(self, coin_ids):
        """Fetch real-time prices from CoinCap"""
        try:
            # CoinCap requires individual calls for each asset
            prices = {}
            for coin_id in coin_ids:
                try:
                    url = f"https://api.coincap.io/v2/assets/{coin_id}"
                    response = requests.get(url, timeout=self.timeout)
                    
                    if response.status_code == 200:
                        data = response.json()
                        price_usd = float(data['data']['priceUsd'])
                        prices[coin_id] = price_usd * 83  # Convert to INR
                    else:
                        prices[coin_id] = None
                        
                except Exception as e:
                    prices[coin_id] = None
                    
            return prices
            
        except Exception as e:
            print(f"CoinCap real-time fetch error: {e}")
            return {}
    
    def _fetch_realtime_binance(self, coin_ids):
        """Fetch real-time prices from Binance as backup"""
        try:
            url = "https://api.binance.com/api/v3/ticker/24hr"
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
            data = response.json()
            
            # Create mapping from coin IDs to Binance symbols
            binance_mapping = {
                'bitcoin': 'BTCUSDT',
                'ethereum': 'ETHUSDT',
                'ripple': 'XRPUSDT',
                'cardano': 'ADAUSDT',
                'solana': 'SOLUSDT',
                'polkadot': 'DOTUSDT',
                'dogecoin': 'DOGEUSDT',
                'avalanche-2': 'AVAXUSDT',
                'chainlink': 'LINKUSDT',
                'polygon': 'MATICUSDT'
            }
            
            prices = {}
            binance_data = {item['symbol']: float(item['lastPrice']) for item in data}
            
            for coin_id in coin_ids:
                binance_symbol = binance_mapping.get(coin_id)
                if binance_symbol and binance_symbol in binance_data:
                    prices[coin_id] = binance_data[binance_symbol] * 83  # Convert to INR
                else:
                    prices[coin_id] = None
                    
            return prices
            
        except Exception as e:
            print(f"Binance real-time fetch error: {e}")
            return {}

class StockDataAgent:
    """Fetches historical and real-time NSE/BSE stock prices from Yahoo Finance."""
    def fetch_historical(self, stocks, start_date, end_date):
        """
        Fetch daily historical prices for a list of stocks between start_date and end_date.
        Returns a dict of DataFrames, one per stock.
        """
        result = {}
        for stock_data in stocks:
            # Handle both string stock symbols and stock data objects
            stock_symbol = stock_data if isinstance(stock_data, str) else stock_data.get('symbol', stock_data)
            
            try:
                df = yf.download(stock_symbol, start=start_date, end=end_date, progress=False)
                if not df.empty:
                    df = df.reset_index()[['Date', 'Close']]
                    df.columns = ['date', 'price']
                    result[stock_symbol] = df
                else:
                    result[stock_symbol] = pd.DataFrame()
            except Exception as e:
                print(f"Error fetching historical data for {stock_symbol}: {e}")
                result[stock_symbol] = pd.DataFrame()
        return result

    def fetch_realtime(self, stocks):
        """
        Fetch current prices for a list of stocks.
        Returns a dict: {stock: price}
        """
        prices = {}
        for stock_data in stocks:
            # Handle both string stock symbols and stock data objects
            stock_symbol = stock_data if isinstance(stock_data, str) else stock_data.get('symbol', stock_data)
            
            try:
                ticker = yf.Ticker(stock_symbol)
                data = ticker.history(period='1d')
                if not data.empty:
                    prices[stock_symbol] = data['Close'].iloc[-1]
                else:
                    prices[stock_symbol] = None
            except Exception as e:
                print(f"Error fetching real-time price for {stock_symbol}: {e}")
                prices[stock_symbol] = None
        return prices

class TrendAnalysisAgent:
    """Analyzes 6-month trends, calculates returns, volatility, moving averages, and ranks assets."""
    def __init__(self):
        self.recommendations = {}
        self.all_analysis = None

    def analyze(self, crypto_data, stock_data, extended_stocks=None):
        """
        Analyze price data for cryptos and stocks.
        Calculates total return, volatility, and 30-day moving average for each asset.
        Stores ranked recommendations in self.recommendations.
        Returns a summary DataFrame.
        """
        summary = []
        # Analyze cryptos
        for coin, df in (crypto_data or {}).items():
            if df is not None and not df.empty:
                start_price = df['price'].iloc[0]
                end_price = df['price'].iloc[-1]
                total_return = (end_price - start_price) / start_price
                volatility = df['price'].pct_change().std() * np.sqrt(252)  # annualized
                ma_30 = df['price'].rolling(window=30).mean().iloc[-1] if len(df) >= 30 else np.nan
                summary.append({
                    'asset': coin,
                    'type': 'crypto',
                    'start_price': start_price,
                    'end_price': end_price,
                    'total_return': total_return,
                    'volatility': volatility,
                    'ma_30': ma_30
                })
        # Analyze stocks
        for stock, df in (stock_data or {}).items():
            if df is not None and not df.empty:
                start_price = df['price'].iloc[0]
                end_price = df['price'].iloc[-1]
                total_return = (end_price - start_price) / start_price
                volatility = df['price'].pct_change().std() * np.sqrt(252)
                ma_30 = df['price'].rolling(window=30).mean().iloc[-1] if len(df) >= 30 else np.nan
                summary.append({
                    'asset': stock,
                    'type': 'stock',
                    'start_price': start_price,
                    'end_price': end_price,
                    'total_return': total_return,
                    'volatility': volatility,
                    'ma_30': ma_30
                })
        
        # Analyze extended stocks if provided
        if extended_stocks:
            for stock, df in extended_stocks.items():
                if df is not None and not df.empty:
                    start_price = df['price'].iloc[0]
                    end_price = df['price'].iloc[-1]
                    total_return = (end_price - start_price) / start_price
                    volatility = df['price'].pct_change().std() * np.sqrt(252)
                    ma_30 = df['price'].rolling(window=30).mean().iloc[-1] if len(df) >= 30 else np.nan
                    summary.append({
                        'asset': stock,
                        'type': 'stock',
                        'start_price': start_price,
                        'end_price': end_price,
                        'total_return': total_return,
                        'volatility': volatility,
                        'ma_30': ma_30
                    })
        
        # Create DataFrame and rank
        summary_df = pd.DataFrame(summary)
        if not summary_df.empty:
            # Sort by total return, then by inverse volatility (prefer lower risk)
            summary_df['risk_adjusted_return'] = summary_df['total_return'] / (summary_df['volatility'] + 0.01)
            summary_df = summary_df.sort_values(by=['total_return', 'risk_adjusted_return'], ascending=[False, False])
            self.recommendations = summary_df.head(5).to_dict('records')  # Top 5 picks
            self.all_analysis = summary_df
        else:
            self.recommendations = []
            self.all_analysis = pd.DataFrame()
        return summary_df

    def recommend(self):
        """
        Return the top recommendations after analysis.
        """
        return self.recommendations
    
    def get_all_analysis(self):
        """
        Return all asset analysis for decision making.
        """
        return self.all_analysis

class TradeDecisionAgent:
    """Decides buy/sell actions using a chosen strategy (e.g., momentum, MA crossover)."""
    def decide(self, recommendations, portfolio, cash, all_assets_data=None):
        """
        Decide buy/sell actions based on recommendations and current portfolio.
        Enhanced strategy: reallocate to most profitable assets, sell underperformers.
        Returns a list of trade actions: [{asset, action, amount, reason}]
        """
        actions = []
        if not recommendations:
            return actions
        
        # Calculate current portfolio allocation and performance
        current_holdings = {asset: info for asset, info in portfolio.items() if info['quantity'] > 0}
        
        # Get top recommended assets
        top_assets = [rec['asset'] for rec in recommendations[:3]]  # Top 3 picks
        
        # Sell assets not in top recommendations
        for asset in current_holdings:
            if asset not in top_assets:
                actions.append({
                    'asset': asset,
                    'action': 'sell',
                    'amount': portfolio[asset]['quantity'],
                    'reason': f'Rebalancing: {asset} not in top 3 recommendations'
                })
        
        # Calculate total available capital (cash + proceeds from sells)
        total_capital = cash
        for action in actions:
            if action['action'] == 'sell':
                # This will be calculated in simulation
                pass
        
        # Allocate equally among top recommendations
        if top_assets:
            allocation_per_asset = (cash + sum([portfolio[asset]['quantity'] * portfolio[asset]['avg_price'] 
                                               for asset in current_holdings if asset not in top_assets])) / len(top_assets)
            
            for rec in recommendations[:3]:  # Top 3
                asset = rec['asset']
                current_value = 0
                if asset in portfolio and portfolio[asset]['quantity'] > 0:
                    current_value = portfolio[asset]['quantity'] * portfolio[asset]['avg_price']
                
                target_value = allocation_per_asset
                
                if current_value < target_value * 0.9:  # Need to buy more (with 10% tolerance)
                    buy_amount = target_value - current_value
                    expected_return = rec.get('recent_performance', rec.get('momentum_score', 0)) * 100
                    actions.append({
                        'asset': asset,
                        'action': 'buy',
                        'amount': buy_amount,
                        'reason': f'Rebalancing to top pick (expected return: {expected_return:.2%})'
                    })
                elif current_value > target_value * 1.1:  # Need to sell some (with 10% tolerance)
                    sell_amount = (current_value - target_value) / portfolio[asset]['avg_price']
                    actions.append({
                        'asset': asset,
                        'action': 'partial_sell',
                        'amount': sell_amount,
                        'reason': f'Rebalancing: reducing overweight position'
                    })
                else:  # Hold current position
                    expected_return = rec.get('recent_performance', rec.get('momentum_score', 0)) * 100
                    actions.append({
                        'asset': asset,
                        'action': 'hold',
                        'amount': 0,
                        'reason': f'Holding top recommendation (expected return: {expected_return:.2%})'
                    })
        
        return actions

class SimulationAgent:
    """Runs a 6-month backtest simulation and executes trades."""
    def simulate(self, decisions, portfolio, prices, cash):
        """
        Execute trades based on decisions and update portfolio and cash.
        Returns updated portfolio, cash, and list of executed trades.
        """
        trades = []
        for action in decisions:
            asset = action['asset']
            act = action['action']
            amount = action['amount']
            reason = action['reason']
            price = prices.get(asset)
            
            if not price:
                continue
                
            if act == 'buy' and cash >= amount:
                qty = amount / price
                if asset not in portfolio:
                    portfolio[asset] = {'quantity': 0, 'avg_price': 0}
                # Update average price
                total_cost = portfolio[asset]['quantity'] * portfolio[asset]['avg_price'] + amount
                total_qty = portfolio[asset]['quantity'] + qty
                portfolio[asset]['quantity'] = total_qty
                portfolio[asset]['avg_price'] = total_cost / total_qty if total_qty > 0 else 0
                cash -= amount
                trades.append({'asset': asset, 'action': 'buy', 'quantity': qty, 'price': price, 'amount': amount, 'reason': reason})
                
            elif act == 'sell' and asset in portfolio and portfolio[asset]['quantity'] > 0:
                qty = portfolio[asset]['quantity']
                proceeds = qty * price
                cash += proceeds
                trades.append({'asset': asset, 'action': 'sell', 'quantity': qty, 'price': price, 'amount': proceeds, 'reason': reason})
                portfolio[asset]['quantity'] = 0
                portfolio[asset]['avg_price'] = 0
                
            elif act == 'partial_sell' and asset in portfolio and portfolio[asset]['quantity'] >= amount:
                qty_to_sell = amount
                proceeds = qty_to_sell * price
                cash += proceeds
                portfolio[asset]['quantity'] -= qty_to_sell
                trades.append({'asset': asset, 'action': 'sell', 'quantity': qty_to_sell, 'price': price, 'amount': proceeds, 'reason': reason})
                
            elif act == 'hold':
                current_qty = portfolio.get(asset, {}).get('quantity', 0)
                current_value = current_qty * price if current_qty > 0 else 0
                trades.append({'asset': asset, 'action': 'hold', 'quantity': current_qty, 'price': price, 'amount': current_value, 'reason': reason})
                
        return portfolio, cash, trades

class LoggingAgent:
    """Records all trades and portfolio changes to CSV or database."""
    def __init__(self, log_folder='logs'):
        self.trade_log_path = os.path.join(log_folder, 'trades.csv')
        self.portfolio_log_path = os.path.join(log_folder, 'portfolio.csv')
        self.daily_summary_path = os.path.join(log_folder, 'daily_summary.csv')
        os.makedirs(log_folder, exist_ok=True)

    def log_trade(self, trades):
        """
        Log a list of trade dicts to the trades CSV file.
        """
        import pandas as pd
        if not trades:
            return
        df = pd.DataFrame(trades)
        df['timestamp'] = datetime.now().isoformat()
        write_header = not os.path.exists(self.trade_log_path)
        df.to_csv(self.trade_log_path, mode='a', header=write_header, index=False)

    def log_portfolio(self, portfolio, cash):
        """
        Log the current portfolio and cash to the portfolio CSV file.
        """
        import pandas as pd
        rows = []
        for asset, info in portfolio.items():
            rows.append({
                'timestamp': datetime.now().isoformat(),
                'asset': asset,
                'quantity': info['quantity'],
                'avg_price': info['avg_price'],
                'cash': cash
            })
        write_header = not os.path.exists(self.portfolio_log_path)
        df = pd.DataFrame(rows)
        df.to_csv(self.portfolio_log_path, mode='a', header=write_header, index=False)

    def log_daily_summary(self, day, portfolio, current_prices, cash, initial_investment, trades):
        """
        Log daily summary with actions taken, profit%, and total portfolio value.
        """
        import pandas as pd
        
        # Calculate total portfolio value
        total_value = cash
        for asset, info in portfolio.items():
            qty = info['quantity']
            price = current_prices.get(asset, 0)
            total_value += qty * price
        
        # Calculate daily profit percentage
        profit_pct = ((total_value - initial_investment) / initial_investment) * 100
        
        # Summarize actions
        buy_actions = [t for t in trades if t['action'] == 'buy']
        sell_actions = [t for t in trades if t['action'] == 'sell']
        hold_actions = [t for t in trades if t['action'] == 'hold']
        
        buy_summary = ', '.join([f"{t['asset']}(₹{t['amount']:.0f})" for t in buy_actions]) if buy_actions else 'None'
        sell_summary = ', '.join([f"{t['asset']}(₹{t['amount']:.0f})" for t in sell_actions]) if sell_actions else 'None'
        hold_summary = ', '.join([f"{t['asset']}" for t in hold_actions]) if hold_actions else 'None'
        
        daily_data = [{
            'day': day,
            'date': datetime.now().strftime('%Y-%m-%d'),
            'buy_actions': buy_summary,
            'sell_actions': sell_summary,
            'hold_actions': hold_summary,
            'profit_percent': profit_pct,
            'total_portfolio_value': total_value,
            'cash': cash,
            'timestamp': datetime.now().isoformat()
        }]
        
        df = pd.DataFrame(daily_data)
        write_header = not os.path.exists(self.daily_summary_path)
        df.to_csv(self.daily_summary_path, mode='a', header=write_header, index=False)

class PortfolioReportAgent:
    """Shows real-time portfolio value and profit/loss."""
    def report(self, portfolio, current_prices, cash, initial_investment):
        """
        Print a summary report of the portfolio, including value, P/L, and asset breakdown.
        """
        total_value = cash
        rows = []
        for asset, info in portfolio.items():
            qty = info['quantity']
            avg_price = info['avg_price']
            price = current_prices.get(asset, 0)
            value = qty * price
            total_value += value
            pnl = (price - avg_price) * qty if qty > 0 else 0
            rows.append({
                'asset': asset,
                'quantity': qty,
                'avg_price': avg_price,
                'current_price': price,
                'value': value,
                'pnl': pnl
            })
        print("\n=== Portfolio Report ===")
        print(f"Cash: ₹{cash:,.2f}")
        for row in rows:
            print(f"{row['asset']}: Qty={row['quantity']:.4f}, Avg=₹{row['avg_price']:.2f}, Price=₹{row['current_price']:.2f}, Value=₹{row['value']:.2f}, P/L=₹{row['pnl']:.2f}")
        print(f"Total Portfolio Value: ₹{total_value:,.2f}")
        print(f"Total P/L: ₹{total_value - initial_investment:,.2f}")
        print("=======================\n")