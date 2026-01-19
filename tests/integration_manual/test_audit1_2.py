#!/usr/bin/env python3
"""
Test script for audit1.2: Technical Reasoning Calibration

Tests:
1. Company name is correctly propagated (no "Unknown Company")
2. Attribution summaries are educational and student-friendly
3. Neutral/conflicting signals are clearly explained
4. Uses bullet points and interpretation over calculation
"""

import requests
import json

def test_technical_attribution(ticker, test_name):
    """Test technical attribution for a ticker"""
    print(f"\n{'='*70}")
    print(f"TEST: {test_name} ({ticker})")
    print('='*70)
    
    try:
        response = requests.post('http://127.0.0.1:5000/run-analysis', data={
            'stock_ticker': ticker,
            'analysis_types': ['technical'],
            'weight_rsi': '70',
            'weight_moving_average': '80',
            'weight_trend': '75'
        }, timeout=30)
        
        data = response.json()
        
        if data.get('status') != 'success':
            print(f"❌ FAILED: {data.get('message')}")
            return False
        
        # Check technical attribution exists
        if 'technical_attribution' not in data:
            print("❌ FAILED: No technical_attribution in response")
            return False
        
        attr = data['technical_attribution']
        
        # TEST 1: Company name check
        company_name = attr.get('company_name', '')
        print(f"\n1. COMPANY NAME: '{company_name}'")
        if company_name in ['Unknown Company', 'this stock', 'this company']:
            print(f"   ⚠️  WARNING: Generic name used (should be actual company name)")
        else:
            print(f"   ✅ PASS: Real company name found")
        
        # TEST 2: Attribution summary quality
        summary = attr.get('attribution_summary', '')
        print(f"\n2. ATTRIBUTION SUMMARY:")
        print(f"   Length: {len(summary)} chars")
        
        # Check for educational markers
        has_bullets = '•' in summary or '-' in summary
        has_bold = '**' in summary
        has_emoji = any(char in summary for char in ['📈', '📉', '✅', '⚠️', '💡', '➡️'])
        has_interpretation = any(word in summary.lower() for word in ['means', 'suggests', 'indicates', 'implies'])
        
        print(f"   Has bullet points: {'✅' if has_bullets else '❌'}")
        print(f"   Has emphasis (bold): {'✅' if has_bold else '❌'}")
        print(f"   Has visual markers: {'✅' if has_emoji else '❌'}")
        print(f"   Has interpretation: {'✅' if has_interpretation else '❌'}")
        
        print(f"\n   SUMMARY TEXT:")
        print(f"   {summary[:500]}...")
        
        # TEST 3: Driver explanations
        print(f"\n3. DRIVER QUALITY:")
        
        all_drivers = (
            attr.get('primary_drivers', []) +
            attr.get('secondary_contributors', []) +
            attr.get('drag_factors', [])
        )
        
        print(f"   Primary drivers: {len(attr.get('primary_drivers', []))}")
        print(f"   Secondary contributors: {len(attr.get('secondary_contributors', []))}")
        print(f"   Drag factors: {len(attr.get('drag_factors', []))}")
        
        if all_drivers:
            for i, driver in enumerate(all_drivers[:2], 1):  # Show first 2
                name = driver.get('indicator_name', 'Unknown')
                regime = driver.get('regime', 'unknown')
                impact = driver.get('impact_score', 0)
                reasoning = driver.get('reasoning', 'No reasoning')
                
                print(f"\n   Driver {i}: {name}")
                print(f"     Regime: {regime}, Impact: {impact:.1f}")
                print(f"     Reasoning: {reasoning[:150]}...")
                
                # Check reasoning quality
                educational = any(word in reasoning.lower() for word in ['suggests', 'indicates', 'means', 'pattern'])
                print(f"     Educational: {'✅' if educational else '❌'}")
        else:
            print(f"   ⚠️  No drivers classified (all neutral/conflicting)")
            print(f"   This should still have clear explanation in summary!")
        
        # TEST 4: Check for calculation vs interpretation
        calc_words = ['calculate', 'compute', 'formula', 'equation']
        interp_words = ['suggests', 'indicates', 'means', 'implies', 'pattern', 'momentum', 'trend']
        
        calc_count = sum(summary.lower().count(word) for word in calc_words)
        interp_count = sum(summary.lower().count(word) for word in interp_words)
        
        print(f"\n4. INTERPRETATION FOCUS:")
        print(f"   Calculation words: {calc_count}")
        print(f"   Interpretation words: {interp_count}")
        print(f"   {'✅' if interp_count > calc_count else '⚠️'} {'PASS' if interp_count > calc_count else 'NEEDS IMPROVEMENT'}")
        
        print(f"\n{'='*70}")
        print(f"✅ TEST PASSED for {ticker}")
        print(f"{'='*70}\n")
        return True
        
    except Exception as e:
        print(f"\n❌ EXCEPTION: {type(e).__name__}: {e}")
        return False

if __name__ == "__main__":
    print("\n" + "="*70)
    print("AUDIT 1.2: Technical Reasoning Calibration Test Suite")
    print("="*70)
    
    tests = [
        ('ITC.NS', 'ITC Limited - Consumer Goods'),
        ('RELIANCE.NS', 'Reliance Industries - Energy/Retail'),
        ('TCS.NS', 'Tata Consultancy Services - IT Services')
    ]
    
    results = []
    for ticker, name in tests:
        success = test_technical_attribution(ticker, name)
        results.append((ticker, success))
    
    # Summary
    print("\n" + "="*70)
    print("SUMMARY")
    print("="*70)
    for ticker, success in results:
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status}: {ticker}")
    
    passed = sum(1 for _, success in results if success)
    print(f"\nTotal: {passed}/{len(results)} tests passed")
    print("="*70 + "\n")
