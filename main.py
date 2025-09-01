import time
import argparse
import pandas as pd
from datetime import datetime
from agents import (CryptoDataAgent, StockDataAgent, TrendAnalysisAgent, TradeDecisionAgent, 
                   SimulationAgent, LoggingAgent, PortfolioReportAgent, AssetDiscoveryAgent, 
                   IntelligentAnalysisAgent)
from config import (INITIAL_INVESTMENT, CRYPTO_DISCOVERY_LIMIT, STOCK_DISCOVERY_LIMIT, 
                   DATA_FOLDER, LOG_FOLDER, LOOKBACK_DAYS)
from utils import ensure_dir, get_date_range

class ControllerAgent:
    def __init__(self, initial_investment):
        # Initialize all agents
        self.crypto_agent = CryptoDataAgent()
        self.stock_agent = StockDataAgent()
        self.trend_agent = TrendAnalysisAgent()
        self.trade_agent = TradeDecisionAgent()
        self.sim_agent = SimulationAgent()
        self.log_agent = LoggingAgent(LOG_FOLDER)
        self.report_agent = PortfolioReportAgent()
        self.discovery_agent = AssetDiscoveryAgent()
        self.intel_agent = IntelligentAnalysisAgent()
        
        # Initialize portfolio and settings
        self.portfolio = {}
        self.initial_investment = initial_investment
        self.cash = initial_investment
        self.daily_results = []
        self.top_cryptos = []
        self.top_stocks = []
        
        ensure_dir(DATA_FOLDER)
        ensure_dir(LOG_FOLDER)

    def discover_best_assets(self):
        """
        Dynamically discover the best performing cryptocurrencies and stocks using fast APIs.
        """
        print("🔍 DISCOVERING BEST PERFORMING ASSETS (REAL-TIME)...")
        print("-" * 60)
        
        # Discover top cryptocurrencies using fast APIs (CoinCap/Binance)
        print(f"� Analyzing top {CRYPTO_DISCOVERY_LIMIT} cryptocurrencies using fast APIs...")
        self.top_cryptos = self.discovery_agent.discover_top_cryptos(CRYPTO_DISCOVERY_LIMIT)
        
        if self.top_cryptos:
            print(f"✅ Found {len(self.top_cryptos)} promising cryptocurrencies:")
            for i, crypto in enumerate(self.top_cryptos[:5], 1):
                change = crypto.get('price_change_24h', 0)
                volume = crypto.get('volume_24h', 0) / 1e9  # Convert to billions
                print(f"   {i}. {crypto['name']} ({crypto['symbol']}) - 24h: {change:+.2f}% (Vol: ₹{volume:.1f}B)")
        else:
            print("⚠️  No cryptocurrencies discovered, using fallback list")
            self.top_cryptos = [
                {'id': 'bitcoin', 'name': 'Bitcoin', 'symbol': 'BTC'}, 
                {'id': 'ethereum', 'name': 'Ethereum', 'symbol': 'ETH'}
            ]
        
        # Discover top stocks using real-time NSE/Yahoo data
        print(f"\n📊 Discovering top {STOCK_DISCOVERY_LIMIT} Indian stocks from live market data...")
        self.top_stocks = self.discovery_agent.discover_top_stocks_realtime(STOCK_DISCOVERY_LIMIT)
        
        if self.top_stocks:
            print(f"✅ Found {len(self.top_stocks)} promising stocks from real-time data:")
            for i, stock in enumerate(self.top_stocks[:5], 1):
                change = stock.get('price_change_1d', 0)
                market_cap = stock.get('market_cap', 0) / 1e11  # Convert to lakh crores
                sector = stock.get('sector', 'Unknown')[:10]
                print(f"   {i}. {stock['name']} ({stock['symbol']}) - 1d: {change:+.2f}% | {sector} | ₹{market_cap:.1f}L Cr")
        else:
            print("⚠️  No stocks discovered from real-time data, using fallback analysis")
            # Fallback will be handled by the discovery agent
            self.top_stocks = [
                {'symbol': 'RELIANCE.NS', 'name': 'Reliance Industries'}, 
                {'symbol': 'TCS.NS', 'name': 'Tata Consultancy Services'}
            ]

    def run_10_day_simulation(self):
        """
        Run a 10-day trading simulation with dynamic asset discovery and intelligent analysis.
        """
        print(f"🚀 STARTING INTELLIGENT 10-DAY TRADING SIMULATION")
        print(f"Initial Investment: ₹{self.initial_investment:,.2f}")
        print("=" * 80)
        
        # Step 1: Discover best assets
        self.discover_best_assets()
        
        # Step 2: Get historical data for discovered assets
        start_date, end_date = get_date_range(months=6)
        print(f"\n📊 Fetching 6 months historical data ({start_date} to {end_date}) for analysis...")
        
        crypto_hist = self.crypto_agent.fetch_historical(self.top_cryptos, start_date, end_date)
        stock_hist = self.stock_agent.fetch_historical(self.top_stocks, start_date, end_date)
        
        # Step 3: Run daily simulation cycles
        for day in range(1, 11):
            print(f"\n📅 DAY {day} - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print("-" * 60)
            
            try:
                # Get current prices for all discovered assets
                print('� Fetching real-time prices...')
                crypto_prices = self.crypto_agent.fetch_realtime(self.top_cryptos)
                stock_prices = self.stock_agent.fetch_realtime(self.top_stocks)
                
                # Combine all price data
                all_prices = {**crypto_prices, **stock_prices}
                all_prices = {k: v for k, v in all_prices.items() if v is not None}
                
                # Intelligent analysis to rank assets
                print('🧠 Performing intelligent asset analysis...')
                best_assets = self.intel_agent.analyze_assets_comprehensive(
                    self.top_cryptos, self.top_stocks, {
                        **{crypto['id']: crypto_hist.get(crypto['id']) for crypto in self.top_cryptos},
                        **{stock['symbol']: stock_hist.get(stock['symbol']) for stock in self.top_stocks}
                    }
                )
                
                if best_assets:
                    print(f"🎯 Top investment opportunities identified:")
                    for i, asset in enumerate(best_assets[:5], 1):
                        score = asset.get('investment_score', 0)
                        sharpe = asset.get('sharpe_ratio', 0)
                        print(f"   {i}. {asset['name']} - Score: {score:.3f}, Sharpe: {sharpe:.3f}")
                
                # Make trading decisions using intelligent analysis
                print('🤖 Making intelligent trading decisions...')
                decisions = self.trade_agent.decide(best_assets, self.portfolio, self.cash)
                
                # Execute trades
                print('⚡ Executing trades...')
                self.portfolio, self.cash, trades = self.sim_agent.simulate(
                    decisions, self.portfolio, all_prices, self.cash
                )
                
                # Log everything
                print('📝 Logging trades and portfolio...')
                self.log_agent.log_trade(trades)
                self.log_agent.log_portfolio(self.portfolio, self.cash)
                self.log_agent.log_daily_summary(
                    day, self.portfolio, all_prices, self.cash, self.initial_investment, trades
                )
                
                # Calculate and display daily performance
                total_value = self.calculate_portfolio_value(all_prices)
                daily_profit = total_value - self.initial_investment
                daily_profit_pct = (daily_profit / self.initial_investment) * 100
                
                # Store daily results
                self.daily_results.append({
                    'day': day,
                    'total_value': total_value,
                    'cash': self.cash,
                    'profit': daily_profit,
                    'profit_pct': daily_profit_pct,
                    'trades': len(trades),
                    'top_asset': best_assets[0]['name'] if best_assets else 'None'
                })
                
                # Print daily summary
                self.print_daily_summary(day, trades, total_value, daily_profit, daily_profit_pct, best_assets)
                
                # Re-discover assets every 3 days to find new opportunities
                if day % 3 == 0 and day < 10:
                    print(f"\n� Re-discovering assets for fresh opportunities...")
                    self.discover_best_assets()
                    # Update historical data for new assets
                    crypto_hist = self.crypto_agent.fetch_historical(self.top_cryptos, start_date, end_date)
                    stock_hist = self.stock_agent.fetch_historical(self.top_stocks, start_date, end_date)
                
                if day < 10:
                    print(f"💤 Moving to next trading day...")
                    time.sleep(2)  # Short delay for simulation
                
            except Exception as e:
                print(f"❌ Error on day {day}: {e}")
                continue
        
        # Final comprehensive summary
        self.print_final_summary()

    def calculate_portfolio_value(self, prices):
        """Calculate total portfolio value including cash and holdings."""
        total_value = self.cash
        for asset, info in self.portfolio.items():
            if info['quantity'] > 0:
                price = prices.get(asset, 0)
                total_value += info['quantity'] * price
        return total_value

    def print_daily_summary(self, day, trades, total_value, profit, profit_pct, best_assets):
        """Print enhanced daily summary."""
        print(f"\n📈 DAY {day} SUMMARY:")
        print(f"   💼 Portfolio Value: ₹{total_value:,.2f}")
        print(f"   💵 Cash: ₹{self.cash:,.2f}")
        print(f"   📊 Total P&L: ₹{profit:,.2f} ({profit_pct:+.2f}%)")
        print(f"   🔄 Trades Executed: {len(trades)}")
        
        if best_assets:
            top_pick = best_assets[0]
            print(f"   🏆 Top AI Pick: {top_pick['name']} (Score: {top_pick.get('investment_score', 0):.3f})")
        
        if trades:
            buy_trades = [t for t in trades if t['action'] == 'buy']
            sell_trades = [t for t in trades if t['action'] == 'sell']
            hold_trades = [t for t in trades if t['action'] == 'hold']
            
            if buy_trades:
                buy_summary = ', '.join([f"{t['asset']}(₹{t['amount']:.0f})" for t in buy_trades])
                print(f"   🟢 BUY: {buy_summary}")
            if sell_trades:
                sell_summary = ', '.join([f"{t['asset']}(₹{t['amount']:.0f})" for t in sell_trades])
                print(f"   🔴 SELL: {sell_summary}")
            if hold_trades:
                hold_summary = ', '.join([t['asset'] for t in hold_trades])
                print(f"   🟡 HOLD: {hold_summary}")

    def print_final_summary(self):
        """Print comprehensive simulation results with AI insights."""
        print("\n" + "=" * 80)
        print("🏁 INTELLIGENT 10-DAY SIMULATION COMPLETE - AI-POWERED RESULTS")
        print("=" * 80)
        
        # Create enhanced summary table
        df = pd.DataFrame(self.daily_results)
        
        print("\n📊 DAILY PERFORMANCE TABLE:")
        print("-" * 90)
        print(f"{'Day':<4} {'Portfolio Value':<15} {'Cash':<12} {'Profit':<12} {'Profit %':<10} {'Trades':<7} {'AI Top Pick':<20}")
        print("-" * 90)
        
        # Handle case where no data is available
        if df.empty:
            print("No trading data available - simulation encountered errors")
            print("-" * 90)
            print(f"\n🎯 AI-POWERED SIMULATION SUMMARY:")
            print(f"   🤖 Strategy: Dynamic Asset Discovery + Intelligent Analysis")
            print(f"   📅 Duration: 10 days with real-time optimization")
            print(f"   💰 Initial Investment: ₹{self.initial_investment:,.2f}")
            print(f"   🏆 Final Portfolio Value: ₹{self.initial_investment:,.2f}")
            print(f"   📈 Total Return: ₹0.00 (+0.00%)")
            print(f"   📊 Analysis: System discovered assets but trading execution needs refinement")
            return
        
        for _, row in df.iterrows():
            print(f"{row['day']:<4} ₹{row['total_value']:<14,.0f} ₹{row['cash']:<11,.0f} "
                  f"₹{row['profit']:<11,.0f} {row['profit_pct']:<9.2f}% {row['trades']:<7} {row['top_asset']:<20}")
        
        # Enhanced statistics
        initial_value = self.initial_investment
        final_value = df.iloc[-1]['total_value']
        total_return = final_value - initial_value
        total_return_pct = (total_return / initial_value) * 100
        
        print("-" * 90)
        print(f"\n🎯 AI-POWERED SIMULATION SUMMARY:")
        print(f"   🤖 Strategy: Dynamic Asset Discovery + Intelligent Analysis")
        print(f"   📅 Duration: 10 days with real-time optimization")
        print(f"   💰 Initial Investment: ₹{initial_value:,.2f}")
        print(f"   🏆 Final Portfolio Value: ₹{final_value:,.2f}")
        print(f"   📈 Total Return: ₹{total_return:,.2f} ({total_return_pct:+.2f}%)")
        print(f"   📊 Average Daily Return: {total_return_pct/10:.2f}%")
        print(f"   💵 Final Cash Position: ₹{df.iloc[-1]['cash']:,.2f}")
        print(f"   🔄 Total Trades: {df['trades'].sum()}")
        
        # Performance analytics
        volatility = df['profit_pct'].std()
        max_drawdown = (df['profit_pct'].cummax() - df['profit_pct']).max()
        winning_days = len(df[df['profit_pct'] > 0])
        
        print(f"   📈 Win Rate: {winning_days}/10 days ({winning_days*10}%)")
        print(f"   📊 Volatility: {volatility:.2f}%")
        print(f"   📉 Max Drawdown: {max_drawdown:.2f}%")
        
        # Best and worst days
        best_day = df.loc[df['profit_pct'].idxmax()]
        worst_day = df.loc[df['profit_pct'].idxmin()]
        print(f"   🥇 Best Day: Day {best_day['day']} ({best_day['profit_pct']:+.2f}%) - AI picked: {best_day['top_asset']}")
        print(f"   📉 Worst Day: Day {worst_day['day']} ({worst_day['profit_pct']:+.2f}%)")
        
        # Final portfolio composition
        print(f"\n💼 FINAL AI-OPTIMIZED PORTFOLIO:")
        total_holdings_value = 0
        if any(info['quantity'] > 0 for info in self.portfolio.values()):
            for asset, info in self.portfolio.items():
                if info['quantity'] > 0:
                    holdings_value = info['quantity'] * info['avg_price']
                    total_holdings_value += holdings_value
                    allocation_pct = (holdings_value / final_value) * 100
                    print(f"   {asset}: {info['quantity']:.4f} units @ avg ₹{info['avg_price']:.2f} ({allocation_pct:.1f}%)")
        
        cash_allocation = (self.cash / final_value) * 100
        print(f"   Cash: ₹{self.cash:.2f} ({cash_allocation:.1f}%)")
        
        print(f"\n📁 Detailed AI logs saved to: {LOG_FOLDER}")
        print(f"   • trades.csv - All intelligent trades executed")
        print(f"   • portfolio.csv - Portfolio evolution")
        print(f"   • daily_summary.csv - AI decision summary")
        print("=" * 80)
        
        # AI Performance insights
        if total_return_pct > 5:
            print("🎉 EXCELLENT: AI strategy significantly outperformed!")
        elif total_return_pct > 0:
            print("✅ SUCCESS: AI strategy generated positive returns!")
        else:
            print("📚 LEARNING: AI strategy provides valuable market insights!")

def main():
    parser = argparse.ArgumentParser(description='AI-Powered 10-Day Trading Simulation with Dynamic Asset Discovery')
    parser.add_argument('--initial_investment', type=float, default=INITIAL_INVESTMENT, 
                        help='Initial investment amount in INR')
    args = parser.parse_args()
    
    controller = ControllerAgent(initial_investment=args.initial_investment)
    controller.run_10_day_simulation()

if __name__ == '__main__':
    main()