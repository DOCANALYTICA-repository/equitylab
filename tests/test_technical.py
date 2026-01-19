#!/usr/bin/env python3
import requests
import json

# Test all three tickers
tickers = ['ITC.NS', 'RELIANCE.NS', 'TCS.NS']

for ticker in tickers:
    print(f'\n{"="*60}')
    print(f'Testing {ticker}')
    print("="*60)
    
    try:
        response = requests.post('http://127.0.0.1:5000/run-analysis', data={
            'stock_ticker': ticker,
            'analysis_types': 'technical',
            'weight_rsi': '70',
            'weight_moving_average': '80'
        }, timeout=60)
        
        data = response.json()
        print(f'Status: {data.get("status")}')
        
        if 'technical_analysis' in data:
            tech = data['technical_analysis']
            metrics = tech.get('metric_results', [])
            print(f'Indicators found: {len(metrics)}')
            for metric in metrics:
                name = metric.get('indicator_name')
                regime = metric.get('regime')
                conf = metric.get('confidence_level')
                values = metric.get('computed_values', {})
                print(f'  [{name}]')
                print(f'    Regime: {regime}, Confidence: {conf}')
                if name == 'Moving Averages':
                    print(f'    SMA-50: {values.get("sma_50")}, SMA-200: {values.get("sma_200")}')
                elif name == 'RSI (14-period)':
                    print(f'    RSI: {values.get("rsi")}')
            
            if 'technical_attribution' in data:
                attr = data['technical_attribution']
                print(f'\nAttribution:')
                print(f'  Primary: {len(attr.get("primary_drivers", []))}')
                print(f'  Secondary: {len(attr.get("secondary_contributors", []))}')
                print(f'  Drag: {len(attr.get("drag_factors", []))}')
        else:
            print(f'Error: {data.get("message")}')
    except Exception as e:
        print(f'Exception: {e}')
