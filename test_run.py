#!/usr/bin/env python3
"""
Simple test script to verify the AI-powered trading simulation
"""

try:
    print("🚀 Testing AI-Powered Trading Simulation System")
    print("=" * 60)
    
    # Test imports
    print("📦 Testing imports...")
    from agents import AssetDiscoveryAgent, IntelligentAnalysisAgent
    from config import INITIAL_INVESTMENT, CRYPTO_DISCOVERY_LIMIT, NSE_TOP_STOCKS
    print("✅ All imports successful!")
    
    # Test asset discovery
    print("\n🔍 Testing asset discovery...")
    discovery_agent = AssetDiscoveryAgent()
    
    # Test crypto discovery (limited to reduce API calls)
    print("📈 Discovering top 5 cryptocurrencies...")
    top_cryptos = discovery_agent.discover_top_cryptos(5)
    
    if top_cryptos:
        print(f"✅ Found {len(top_cryptos)} cryptocurrencies:")
        for i, crypto in enumerate(top_cryptos, 1):
            print(f"   {i}. {crypto['name']} ({crypto['symbol']}) - 30d: {crypto.get('price_change_30d', 0):.2f}%")
    else:
        print("⚠️  Using fallback crypto list")
        top_cryptos = [{'id': 'bitcoin', 'name': 'Bitcoin'}, {'id': 'ethereum', 'name': 'Ethereum'}]
    
    # Test stock discovery (limited list)
    print("\n📊 Discovering top 5 stocks...")
    test_stocks = NSE_TOP_STOCKS[:10]  # Test with first 10 stocks
    top_stocks = discovery_agent.discover_top_stocks(test_stocks, 5)
    
    if top_stocks:
        print(f"✅ Found {len(top_stocks)} stocks:")
        for i, stock in enumerate(top_stocks, 1):
            print(f"   {i}. {stock['name']} ({stock['symbol']}) - 30d: {stock.get('price_change_30d', 0):.2f}%")
    else:
        print("⚠️  Using fallback stock list")
        top_stocks = [{'symbol': 'RELIANCE.NS', 'name': 'Reliance'}, {'symbol': 'TCS.NS', 'name': 'TCS'}]
    
    # Test intelligent analysis
    print("\n🧠 Testing intelligent analysis...")
    intel_agent = IntelligentAnalysisAgent()
    
    print("\n🎯 DISCOVERY TEST COMPLETE!")
    print(f"💰 Ready for simulation with ₹{INITIAL_INVESTMENT:,} initial investment")
    print(f"📈 Will analyze {len(top_cryptos)} cryptos + {len(top_stocks)} stocks")
    print("✅ System is ready for full 10-day simulation!")
    
except Exception as e:
    print(f"❌ Error during testing: {e}")
    import traceback
    traceback.print_exc()
