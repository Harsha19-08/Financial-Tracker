#!/usr/bin/env python3
"""
Simple test simulation - just 1 day to verify fixes
"""

import sys
sys.path.append('.')

from main import ControllerAgent

def quick_simulation():
    print("🚀 QUICK 1-DAY SIMULATION TEST")
    print("=" * 40)
    
    controller = ControllerAgent(initial_investment=100000)
    
    # Test just the discovery and analysis parts
    print("🔍 Testing Asset Discovery...")
    controller.discover_best_assets()
    
    print(f"✅ Found {len(controller.top_cryptos)} cryptos and {len(controller.top_stocks)} stocks")
    
    # Test just one day cycle
    print("\n📊 Testing Single Day Analysis...")
    
    # Get historical data
    from utils import get_date_range
    start_date, end_date = get_date_range(months=1)  # Just 1 month for speed
    
    crypto_hist = controller.crypto_agent.fetch_historical(controller.top_cryptos[:3], start_date, end_date)  # Just 3 cryptos
    stock_hist = controller.stock_agent.fetch_historical(controller.top_stocks[:3], start_date, end_date)    # Just 3 stocks
    
    # Test real-time prices
    crypto_prices = controller.crypto_agent.fetch_realtime(controller.top_cryptos[:3])
    stock_prices = controller.stock_agent.fetch_realtime(controller.top_stocks[:3])
    
    # Test intelligent analysis
    print("🧠 Testing Intelligent Analysis...")
    try:
        best_assets = controller.intel_agent.analyze_assets_comprehensive(
            controller.top_cryptos[:3], 
            controller.top_stocks[:3], 
            {
                **{crypto['id']: crypto_hist.get(crypto['id']) for crypto in controller.top_cryptos[:3]},
                **{stock['symbol']: stock_hist.get(stock['symbol']) for stock in controller.top_stocks[:3]}
            }
        )
        print(f"✅ Analysis successful! Found {len(best_assets)} analyzed assets")
        for asset in best_assets:
            print(f"   - {asset.get('name', asset.get('asset'))}: Score {asset.get('investment_score', 0):.3f}")
    except Exception as e:
        print(f"❌ Analysis failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    quick_simulation()
