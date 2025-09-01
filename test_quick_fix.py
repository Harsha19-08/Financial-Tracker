#!/usr/bin/env python3
"""
Quick test to verify the fixes work correctly
"""

import pandas as pd
from agents import AssetDiscoveryAgent, IntelligentAnalysisAgent, CryptoDataAgent, StockDataAgent

def test_asset_discovery():
    """Test asset discovery with fast APIs"""
    print("🔍 Testing Asset Discovery...")
    
    discovery_agent = AssetDiscoveryAgent()
    
    # Test crypto discovery (should use Binance first)
    print("\n📈 Testing Crypto Discovery:")
    cryptos = discovery_agent.discover_top_cryptos(limit=5)
    if cryptos:
        print(f"✅ Found {len(cryptos)} cryptocurrencies")
        for i, crypto in enumerate(cryptos[:3], 1):
            print(f"   {i}. {crypto.get('name', crypto.get('symbol'))} - {crypto.get('price_change_24h', 0):+.2f}%")
    else:
        print("❌ No cryptocurrencies found")
    
    # Test stock discovery
    print("\n📊 Testing Stock Discovery:")
    stocks = discovery_agent.discover_top_stocks_realtime(limit=5)
    if stocks:
        print(f"✅ Found {len(stocks)} stocks")
        for i, stock in enumerate(stocks[:3], 1):
            print(f"   {i}. {stock.get('name', stock.get('symbol'))} - {stock.get('price_change_1d', 0):+.2f}%")
    else:
        print("❌ No stocks found")
        
    return cryptos, stocks

def test_intelligent_analysis():
    """Test the fixed intelligent analysis"""
    print("\n🧠 Testing Intelligent Analysis...")
    
    # Create sample data
    sample_crypto = [{'id': 'bitcoin', 'name': 'Bitcoin', 'current_price': 1000000, 'volume_24h': 1000000000}]
    sample_stock = [{'symbol': 'RELIANCE.NS', 'name': 'Reliance', 'current_price': 1400, 'volume_ratio': 1.2}]
    
    # Create sample historical data (DataFrame format)
    sample_hist_data = {
        'bitcoin': pd.DataFrame({
            'date': pd.date_range('2025-01-01', periods=30, freq='D'),
            'price': [1000000 + i*1000 for i in range(30)]
        }),
        'RELIANCE.NS': pd.DataFrame({
            'Close': [1400 + i*10 for i in range(30)]
        })
    }
    
    intel_agent = IntelligentAnalysisAgent()
    
    try:
        analysis = intel_agent.analyze_assets_comprehensive(
            sample_crypto, sample_stock, sample_hist_data
        )
        
        if analysis:
            print(f"✅ Analysis completed successfully! Found {len(analysis)} analyzed assets")
            for asset in analysis:
                print(f"   - {asset.get('name')}: Score {asset.get('investment_score', 0):.3f}")
        else:
            print("⚠️ Analysis returned empty results")
            
    except Exception as e:
        print(f"❌ Analysis failed: {e}")

def main():
    print("🚀 QUICK FIX VERIFICATION TEST")
    print("=" * 50)
    
    try:
        # Test 1: Asset Discovery
        cryptos, stocks = test_asset_discovery()
        
        # Test 2: Intelligent Analysis
        test_intelligent_analysis()
        
        print("\n✅ All tests completed!")
        
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
