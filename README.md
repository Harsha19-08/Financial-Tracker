# 🤖 CrewAI Multi-Agent Investment System

A sophisticated multi-agent trading system powered by CrewAI that discovers, analyzes, and simulates trading of both cryptocurrencies and Indian stocks. The system fetches real-time data from multiple sources, performs advanced analysis, simulates trades, and generates comprehensive portfolio reports.

## 🌟 Features

### 🔍 Dynamic Asset Discovery
- Real-time discovery of cryptocurrencies using Binance/CoinGecko API
- Live tracking of Indian stocks from Yahoo Finance
- Multiple API sources with smart fallback mechanisms

### 🧠 Intelligent Analysis
- Advanced multi-factor scoring system
- Technical analysis with trend indicators
- Risk assessment
- Performance tracking

### 📈 Trading Simulation
- Realistic market simulation
- Portfolio rebalancing
- Real-time price updates
- Comprehensive performance logging

### 🤝 Multi-Agent Architecture

Our system uses CrewAI to orchestrate multiple specialized agents:

1. **CryptoDataAgent**: Manages cryptocurrency data collection
2. **StockDataAgent**: Handles stock market data retrieval
3. **TrendAnalysisAgent**: Performs technical analysis
4. **TradeDecisionAgent**: Makes trading decisions
5. **SimulationAgent**: Executes simulated trades
6. **LoggingAgent**: Records all activity
7. **PortfolioReportAgent**: Generates performance insights
8. **ControllerAgent**: Orchestrates all other agents

## 🚀 Getting Started

### Prerequisites
```bash
python 3.8+
pip
```

### Installation
1. Clone the repository
```bash
git clone https://github.com/yourusername/crewai-trading.git
cd crewai-trading
```

2. Install required packages
```bash
pip install -r requirements.txt
```

### Usage
Run the simulation:
```bash
python main.py
```

## 📊 Data Management

- All trading logs and portfolio data are stored in the `data/` folder
- Performance metrics are tracked in CSV format
- Real-time updates during simulation

## 📸 Screenshots & Sample Outputs

Here are some sample screenshots from the system in action:

### Market Analysis View
![Market Analysis](images/img1.png)

### Portfolio Performance
![Portfolio Performance](images/img2.png)

### Real-time Trading Activity
![Trading Activity](images/img3.png)

### Risk Analysis Dashboard
![Risk Analysis](images/img4.png)

## 🛠️ Configuration

Edit `config.py` to customize:
- API endpoints and keys
- Trading parameters
- Analysis thresholds
- Portfolio limits

## 📁 Project Structure
```
├── agents.py          # All CrewAI agents
├── config.py         # Configuration settings
├── main.py           # Main simulation runner
├── utils.py          # Utility functions
├── requirements.txt  # Dependencies
└── data/            # Performance logs and data
    ├── portfolio.csv
    └── trades.csv
```

## 🤝 Contributing
Pull requests are welcome! For major changes, please open an issue first.

## 📄 License
[MIT](https://choosealicense.com/licenses/mit/)

## 🙏 Acknowledgments
- [CrewAI](https://github.com/joaomdmoura/crewAI) for the multi-agent framework
- CoinGecko API for cryptocurrency data
- Yahoo Finance API for stock market data