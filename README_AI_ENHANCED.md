# AI-Powered Dynamic Trading Simulation

## 🚀 Overview

This enhanced trading simulation system uses artificial intelligence to dynamically discover and analyze the best performing cryptocurrencies and stocks from real-time market data. Instead of using a static list of assets, the system intelligently identifies opportunities and adapts the portfolio in real-time.

## 🧠 Key AI Features

### 1. **Dynamic Asset Discovery**
- **Crypto Discovery**: Analyzes top cryptocurrencies by market cap and recent performance
- **Stock Discovery**: Evaluates Indian stocks (NSE) for momentum and fundamentals
- **Real-time Analysis**: Continuously updates asset universe every 3 days

### 2. **Intelligent Analysis Engine**
- **Sharpe Ratio Calculation**: Risk-adjusted return analysis
- **Momentum Scoring**: Trend strength evaluation
- **Volume Analysis**: Liquidity and market interest assessment
- **Stability Scoring**: Volatility-based risk evaluation
- **Composite Scoring**: Multi-factor investment ranking

### 3. **Adaptive Portfolio Management**
- **Smart Rebalancing**: Automatically shifts to better performing assets
- **Risk Management**: Position sizing based on volatility
- **Opportunity Detection**: Identifies emerging profitable trends

## 📊 System Architecture

```
AssetDiscoveryAgent ──┐
                      ├── IntelligentAnalysisAgent ──┐
CryptoDataAgent ──────┤                              ├── TradeDecisionAgent
                      └── TrendAnalysisAgent ────────┤
StockDataAgent ───────┤                              ├── SimulationAgent
                      ├── PortfolioReportAgent ──────┤
LoggingAgent ─────────┘                              └── ControllerAgent
```

## 🎯 10-Day Simulation Process

### Daily Cycle:
1. **Asset Discovery** (Every 3 days)
   - Fetch top 20 cryptocurrencies by market cap + performance
   - Analyze 30 Indian stocks for momentum and fundamentals

2. **Intelligent Analysis**
   - Calculate Sharpe ratios, momentum scores, volume metrics
   - Generate composite investment scores
   - Rank all assets for optimal allocation

3. **Smart Trading Decisions**
   - Rebalance portfolio to top-performing assets
   - Sell underperformers, buy emerging winners
   - Maintain risk-adjusted position sizes

4. **Execution & Logging**
   - Execute trades with real-time prices
   - Log detailed performance metrics
   - Generate daily AI insights

## 📈 Enhanced Logging & Analytics

### Daily Summary Logs:
- **Buy/Sell/Hold Actions**: Detailed trade execution
- **AI Top Picks**: Machine learning recommendations
- **Profit/Loss Tracking**: Real-time performance metrics
- **Portfolio Composition**: Asset allocation breakdown

### Final AI Report Includes:
- **Win Rate Analysis**: Success percentage over 10 days
- **Volatility Metrics**: Risk assessment
- **Maximum Drawdown**: Downside protection analysis
- **AI Performance Insights**: Strategy effectiveness

## 🔧 Configuration

### Key Settings in `config.py`:
```python
INITIAL_INVESTMENT = 100000     # Starting capital (₹1 Lakh)
CRYPTO_DISCOVERY_LIMIT = 20     # Top N cryptos to analyze
STOCK_DISCOVERY_LIMIT = 30      # Top N stocks to analyze
LOOKBACK_DAYS = 30             # Historical analysis period
```

## 🚀 Usage

### Basic Simulation:
```bash
python main.py
```

### Custom Investment Amount:
```bash
python main.py --initial_investment 200000
```

### Test System Components:
```bash
python test_run.py
```

## 📊 Expected Output

```
🚀 STARTING INTELLIGENT 10-DAY TRADING SIMULATION
Initial Investment: ₹100,000.00
================================================

🔍 DISCOVERING BEST PERFORMING ASSETS...
📈 Analyzing top 20 cryptocurrencies by market cap and performance...
✅ Found 10 promising cryptocurrencies:
   1. Bitcoin (BTC) - 30d: 15.30%
   2. Ethereum (ETH) - 30d: 22.10%
   ...

📊 Analyzing top 30 Indian stocks for performance...
✅ Found 15 promising stocks:
   1. Tata Consultancy Services (TCS.NS) - 30d: 8.50%
   2. Reliance Industries (RELIANCE.NS) - 30d: 12.20%
   ...

📅 DAY 1 - 2025-08-06 14:30:15
🧠 Performing intelligent asset analysis...
🎯 Top investment opportunities identified:
   1. Ethereum - Score: 0.845, Sharpe: 1.23
   2. TCS - Score: 0.792, Sharpe: 0.98
   ...

📈 DAY 1 SUMMARY:
   💼 Portfolio Value: ₹102,350.00
   💵 Cash: ₹25,000.00
   📊 Total P&L: ₹2,350.00 (+2.35%)
   🔄 Trades Executed: 3
   🏆 Top AI Pick: Ethereum (Score: 0.845)
   🟢 BUY: ethereum(₹40000), TCS.NS(₹35000)
   🟡 HOLD: bitcoin
```

## 📁 Output Files

### `logs/daily_summary.csv`:
- Complete daily performance tracking
- AI recommendations and execution
- Portfolio value evolution

### `logs/trades.csv`:
- Individual trade details
- Buy/sell prices and quantities
- AI reasoning for each trade

### `logs/portfolio.csv`:
- Portfolio composition over time
- Asset allocation changes
- Risk metrics evolution

## 🎯 AI Strategy Highlights

1. **Dynamic Adaptation**: Changes asset universe based on market conditions
2. **Multi-Factor Analysis**: Combines return, risk, momentum, and volume metrics
3. **Real-time Optimization**: Continuously rebalances for maximum efficiency
4. **Risk Management**: Maintains diversification and volatility controls
5. **Performance Tracking**: Detailed analytics for strategy improvement

## 🏆 Success Metrics

The AI system is designed to optimize for:
- **Risk-Adjusted Returns**: Sharpe ratio maximization
- **Consistency**: Minimizing volatility and drawdowns
- **Adaptability**: Quick response to market changes
- **Efficiency**: Optimal capital allocation

This represents a significant upgrade from static asset lists to intelligent, adaptive portfolio management using real-time market data and AI-driven analysis.
