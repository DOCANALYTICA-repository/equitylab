# Technical Analyzer Service Documentation

## Overview
The Technical Analyzer is EquityLab's service for explainable, trend-focused technical analysis. It computes moving averages, RSI, and trend assessments using price data from DataSnapshot objects, with educational explanations for each indicator.

## File Location
`app/services/technical_analyzer.py`

## Purpose
Transform price history into actionable technical insights while maintaining educational transparency. The service explains what the chart is saying, not what to do—no buy/sell signals, no price predictions.

## Design Philosophy

### Core Principles

1. **Educational Transparency**: Every calculation is explained in human-readable terms
2. **Deterministic Analysis**: Same input always produces same output; no randomness
3. **Analyst-Style Reasoning**: Presents information as a professional analyst would
4. **No Prescriptive Advice**: Describes technical state without recommending actions
5. **Confidence Awareness**: Explicitly states data quality and calculation reliability

### What This Service Does NOT Do

❌ Generate buy/sell signals  
❌ Predict future prices  
❌ Recommend trading actions  
❌ Modify snapshot data  
❌ Use external indicator libraries  

### What This Service DOES

✅ Calculate moving averages (50-day and 200-day SMA)  
✅ Compute RSI (14-period)  
✅ Assess trend direction  
✅ Classify technical regimes (bullish/neutral/bearish)  
✅ Explain indicator meanings educationally  
✅ Report confidence levels based on data availability  

## Technical Indicators

### 1. Moving Averages

**Computed:**
- **50-day SMA**: Short-term trend indicator
- **200-day SMA**: Long-term trend indicator

**Regime Classification:**

| Condition | Regime | Interpretation |
|-----------|--------|----------------|
| SMA50 > SMA200 | `bullish` | Golden Cross configuration |
| SMA50 < SMA200 | `bearish` | Death Cross configuration |
| SMA50 ≈ SMA200 | `neutral` | SMAs aligned |
| Data insufficient | `unavailable` | Cannot compute |

**Price vs SMA:**
- Calculates percentage difference between current price and each SMA
- Reports if price is above or below each average
- Helps identify support/resistance levels

**Confidence Levels:**

| Data Available | Confidence | Reasoning |
|----------------|------------|-----------|
| ≥ 200 days + both SMAs | `high` | Full calculation possible |
| ≥ 50 days + SMA50 only | `medium` | SMA200 unavailable |
| < 50 days | `low` | Insufficient data |

**Example Output:**
```python
{
    'indicator_name': 'Moving Averages',
    'computed_values': {
        'sma_50': 2450.25,
        'sma_200': 2380.10,
        'current_price': 2500.00
    },
    'regime': 'bullish',
    'confidence_level': 'high',
    'explanation': '50-day SMA: ₹2450.25. 200-day SMA: ₹2380.10. Current price is 2.03% above the 50-day SMA. Current price is 5.04% above the 200-day SMA. 50-day SMA is above 200-day SMA (Golden Cross configuration). Based on 250 days of price data.',
    'data_used': {
        'total_days': 250,
        'sma_50_available': True,
        'sma_200_available': True
    }
}
```

### 2. RSI (Relative Strength Index)

**Calculation Method:**
- 14-period RSI using standard formula
- Delta = price changes (Close[t] - Close[t-1])
- Avg Gain = average of positive deltas over 14 periods
- Avg Loss = average of negative deltas over 14 periods
- RS = Avg Gain / Avg Loss
- RSI = 100 - (100 / (1 + RS))

**Regime Classification:**

| RSI Value | Regime | Interpretation |
|-----------|--------|----------------|
| RSI > 60 | `bullish` | Bullish momentum |
| 40 ≤ RSI ≤ 60 | `neutral` | Neutral momentum |
| RSI < 40 | `bearish` | Bearish momentum |

**Special Conditions:**

| RSI Value | Condition | Note |
|-----------|-----------|------|
| RSI ≥ 70 | Overbought | Potential exhaustion |
| RSI ≤ 30 | Oversold | Potential exhaustion |
| 30 < RSI < 70 | Normal | Typical trading range |

**Confidence Levels:**

| Data Available | Confidence | Reasoning |
|----------------|------------|-----------|
| ≥ 34 days (14 + 20) | `high` | Well-established RSI |
| ≥ 15 days (14 + 1) | `medium` | Minimal but valid RSI |
| < 15 days | `low` | Insufficient data |

**Example Output:**
```python
{
    'indicator_name': 'RSI (14-period)',
    'computed_values': {
        'rsi': 65.42,
        'period': 14
    },
    'regime': 'bullish',
    'confidence_level': 'high',
    'explanation': 'Current RSI: 65.42. Indicates bullish momentum (RSI > 60). Based on 100 days of price data.',
    'data_used': {
        'total_days': 100,
        'rsi_available': True,
        'condition': 'normal'
    }
}
```

### 3. Trend Assessment

**Analysis Method:**
Combines multiple signals to determine overall trend:

1. **Price Structure Signal**
   - Compare 5-day vs 20-day price changes
   - Both positive → uptrend signal
   - Both negative → downtrend signal
   - Mixed → sideways signal

2. **MA Alignment Signal**
   - If MA regime is `bullish` → uptrend signal
   - If MA regime is `bearish` → downtrend signal

3. **Price vs SMA50 Signal**
   - If price > SMA50 → uptrend signal
   - If price < SMA50 → downtrend signal

**Trend Classification:**

| Signals | Trend Direction | Logic |
|---------|----------------|-------|
| Majority bullish | `uptrend` | More up signals than down |
| Majority bearish | `downtrend` | More down signals than up |
| Balanced or weak | `sideways` | No clear direction |
| Insufficient data | `unavailable` | Cannot assess |

**Confidence Levels:**

| Conditions | Confidence | Reasoning |
|------------|------------|-----------|
| ≥ 3 signals + high MA confidence | `high` | Multiple confirming signals |
| ≥ 2 signals | `medium` | Some confirmation |
| < 2 signals | `low` | Limited confirmation |

**Example Output:**
```python
{
    'indicator_name': 'Trend Assessment',
    'computed_values': {
        'trend_direction': 'uptrend',
        'change_1d': 1.25,
        'change_5d': 3.50,
        'change_20d': 7.80
    },
    'regime': 'uptrend',
    'confidence_level': 'high',
    'explanation': 'Trend Direction: UPTREND. 1-day change: +1.25%. 5-day change: +3.50%. 20-day change: +7.80%. Price structure and technical indicators suggest upward movement (3/3 bullish signals). Multiple confirming technical signals.',
    'data_used': {
        'total_days': 250,
        'trend_signals': 3
    }
}
```

## Class Structure

### TechnicalAnalyzer

**Main Class:** `TechnicalAnalyzer`

**Purpose:** Stateless service for technical analysis

**Key Methods:**

#### `__init__()`
```python
def __init__(self):
    """Initialize the TechnicalAnalyzer service."""
```

Initializes the analyzer. No configuration needed; all calculations are deterministic.

#### `analyze(snapshot, metric_weights=None)`
```python
def analyze(self, snapshot, metric_weights: Optional[Dict[str, float]] = None) -> Dict[str, Any]:
    """
    Perform comprehensive technical analysis on a DataSnapshot.
    
    Args:
        snapshot: DataSnapshot instance with price data
        metric_weights: Optional dict with weights (not used for calculations)
    
    Returns:
        Dict with metric_results and summary
    """
```

**Main entry point** for technical analysis.

**Process:**
1. Validate price data availability
2. Extract current price
3. Analyze moving averages
4. Analyze RSI
5. Analyze trend
6. Generate summary

**Returns:**
```python
{
    'metric_results': [
        {/* Moving Averages */},
        {/* RSI */},
        {/* Trend Assessment */}
    ],
    'summary': {
        'overall_technical_state': '...',
        'key_observations': [...],
        'data_availability': {...}
    }
}
```

#### `_analyze_moving_averages(price_data, current_price)`

**Internal method** to compute and analyze SMAs.

**Logic:**
1. Calculate 50-day and 200-day rolling means
2. Extract latest SMA values
3. Compare current price to SMAs
4. Determine MA regime (Golden Cross / Death Cross)
5. Assess confidence based on data length
6. Build educational explanation

**Returns:** Dict with MA results or None on error

#### `_analyze_rsi(price_data, current_price)`

**Internal method** to compute and analyze RSI.

**Logic:**
1. Call `_calculate_rsi()` for RSI values
2. Extract latest RSI value
3. Classify regime (bullish/neutral/bearish)
4. Check for overbought/oversold conditions
5. Assess confidence based on data length
6. Build educational explanation

**Returns:** Dict with RSI results or None on error

#### `_calculate_rsi(prices, period=14)`

**Pure calculation method** for RSI.

**Algorithm:**
```python
delta = prices.diff()
gain = delta.where(delta > 0, 0)
loss = -delta.where(delta < 0, 0)
avg_gain = gain.rolling(window=period).mean()
avg_loss = loss.rolling(window=period).mean()
rs = avg_gain / avg_loss
rsi = 100 - (100 / (1 + rs))
```

**Returns:** Series of RSI values or None if insufficient data

#### `_analyze_trend(price_data, current_price, ma_result, rsi_result)`

**Internal method** to assess overall trend.

**Logic:**
1. Calculate price changes (1-day, 5-day, 20-day)
2. Collect trend signals from price structure
3. Add MA alignment signal if available
4. Add price vs SMA50 signal if available
5. Determine majority trend direction
6. Assess confidence based on signal count
7. Build educational explanation

**Returns:** Dict with trend results or None on error

#### `_generate_summary(ticker, metric_results, current_price)`

**Internal method** to generate overall summary.

**Logic:**
1. Extract regimes from all indicators
2. Build key observations list
3. Count bullish vs bearish observations
4. Determine overall technical posture
5. Note data availability and indicator count

**Returns:** Dict with summary information

#### `_empty_results(ticker, reason)`

**Helper method** for error cases.

Returns standardized empty results structure with reason for failure.

### Convenience Function

#### `analyze_technical(snapshot, metric_weights=None)`

**Standalone function** for quick usage without instantiating class.

```python
from app.services.technical_analyzer import analyze_technical

results = analyze_technical(snapshot)
```

Internally creates TechnicalAnalyzer instance and calls analyze().

## Response Structure

### Full Response Example

```json
{
  "metric_results": [
    {
      "indicator_name": "Moving Averages",
      "computed_values": {
        "sma_50": 2450.25,
        "sma_200": 2380.10,
        "current_price": 2500.00
      },
      "regime": "bullish",
      "confidence_level": "high",
      "explanation": "50-day SMA: ₹2450.25. 200-day SMA: ₹2380.10. Current price is 2.03% above the 50-day SMA. Current price is 5.04% above the 200-day SMA. 50-day SMA is above 200-day SMA (Golden Cross configuration). Based on 250 days of price data.",
      "data_used": {
        "total_days": 250,
        "sma_50_available": true,
        "sma_200_available": true
      }
    },
    {
      "indicator_name": "RSI (14-period)",
      "computed_values": {
        "rsi": 65.42,
        "period": 14
      },
      "regime": "bullish",
      "confidence_level": "high",
      "explanation": "Current RSI: 65.42. Indicates bullish momentum (RSI > 60). Based on 100 days of price data.",
      "data_used": {
        "total_days": 100,
        "rsi_available": true,
        "condition": "normal"
      }
    },
    {
      "indicator_name": "Trend Assessment",
      "computed_values": {
        "trend_direction": "uptrend",
        "change_1d": 1.25,
        "change_5d": 3.50,
        "change_20d": 7.80
      },
      "regime": "uptrend",
      "confidence_level": "high",
      "explanation": "Trend Direction: UPTREND. 1-day change: +1.25%. 5-day change: +3.50%. 20-day change: +7.80%. Price structure and technical indicators suggest upward movement (3/3 bullish signals). Multiple confirming technical signals.",
      "data_used": {
        "total_days": 250,
        "trend_signals": 3
      }
    }
  ],
  "summary": {
    "overall_technical_state": "RELIANCE.NS is currently showing bullish technical characteristics based on available technical indicators. This analysis is educational and does not constitute trading advice.",
    "key_observations": [
      "Price is in an uptrend based on technical indicators",
      "Moving averages are in bullish alignment (Golden Cross)",
      "RSI indicates bullish momentum"
    ],
    "data_availability": {
      "note": "3 of 3 technical indicators successfully computed.",
      "indicators_available": 3,
      "indicators_total": 3
    }
  }
}
```

## Educational Explanations

### Explanation Components

Each indicator includes:

1. **Computed Values**: Actual numbers (SMA values, RSI value, price changes)
2. **Regime**: Classification (bullish/neutral/bearish/unavailable)
3. **Context**: How current price relates to indicators
4. **Interpretation**: What the regime means
5. **Confidence Note**: Data quality and reliability statement

### Example Explanations

**Moving Averages (Bullish):**
> "50-day SMA: ₹2450.25. 200-day SMA: ₹2380.10. Current price is 2.03% above the 50-day SMA. Current price is 5.04% above the 200-day SMA. 50-day SMA is above 200-day SMA (Golden Cross configuration). Based on 250 days of price data."

**RSI (Overbought):**
> "Current RSI: 72.15. Indicates bullish momentum (RSI > 60). The stock is currently overbought, which may indicate potential exhaustion. Based on 100 days of price data."

**Trend (Downtrend):**
> "Trend Direction: DOWNTREND. 1-day change: -0.85%. 5-day change: -2.30%. 20-day change: -5.60%. Price structure and technical indicators suggest downward movement (2/3 bearish signals). Some confirming technical signals."

## Error Handling

### Data Validation

**No Price Data:**
```python
if snapshot.price_data is None or snapshot.price_data.empty:
    return _empty_results(ticker, "No price data available")
```

**Missing Close Column:**
```python
if 'Close' not in price_data.columns:
    return _empty_results(ticker, "Missing required price columns")
```

**Cannot Extract Current Price:**
```python
try:
    current_price = float(price_data['Close'].iloc[-1])
except (IndexError, ValueError):
    return _empty_results(ticker, "Cannot determine current price")
```

### Graceful Degradation

**Insufficient Data for Individual Indicators:**

If one indicator fails (e.g., not enough data for SMA200):
- That indicator returns with `regime: 'unavailable'`
- Other indicators continue processing
- Summary reflects reduced indicator count

**Example:**
```python
{
    'indicator_name': 'Moving Averages',
    'computed_values': {'sma_50': None, 'sma_200': None, 'current_price': 2500.00},
    'regime': 'unavailable',
    'confidence_level': 'low',
    'explanation': 'Insufficient data for moving average calculations. Requires 50+ days.',
    'data_used': {'total_days': 30, 'sma_50_available': False, 'sma_200_available': False}
}
```

### Exception Handling

All analysis methods wrapped in try-except:

```python
try:
    # Perform calculation
except Exception as e:
    logger.error(f"Error analyzing RSI: {e}", exc_info=True)
    return None
```

Errors logged with full stack trace for debugging.

## Logging

### Log Levels

**INFO:**
- Service initialization
- Analysis start/completion
- Successful calculations

**WARNING:**
- No price data available
- Missing required columns
- Insufficient data for indicators
- Empty results returned

**ERROR:**
- Exceptions during calculations
- Unexpected errors with stack traces

### Example Log Output

```
INFO - TechnicalAnalyzer service initialized
INFO - Starting technical analysis for RELIANCE.NS
INFO - Analyzing moving averages...
INFO - Analyzing RSI...
INFO - Analyzing trend...
INFO - Generating technical analysis summary...
INFO - Technical analysis completed for RELIANCE.NS with 3 indicators
```

## Integration Example

### Full Usage Flow

```python
from app.services.data_fetcher import fetch_stock_data
from app.services.data_normalizer import normalize_stock_data
from app.services.technical_analyzer import analyze_technical

# 1. Fetch raw data
raw_data = fetch_stock_data('RELIANCE.NS')

# 2. Normalize to snapshot
snapshot = normalize_stock_data(raw_data)

# 3. Analyze technical indicators
technical_results = analyze_technical(snapshot)

# 4. Access results
print(technical_results['summary']['overall_technical_state'])

for indicator in technical_results['metric_results']:
    print(f"{indicator['indicator_name']}: {indicator['regime']}")
    print(f"  {indicator['explanation']}")
```

### With Metric Weights (Metadata Only)

```python
# Weights don't affect calculations, just passed through
metric_weights = {
    'moving_avg': 70.0,
    'rsi': 60.0
}

technical_results = analyze_technical(snapshot, metric_weights)
```

## Testing

### Unit Test Scenarios

**Test 1: Sufficient Data (200+ days)**
- Expected: All indicators computed with high confidence
- SMA50 and SMA200 available
- RSI computed
- Trend assessment with multiple signals

**Test 2: Medium Data (50-199 days)**
- Expected: SMA50 available, SMA200 unavailable
- RSI computed
- Trend assessment with limited signals
- Medium confidence

**Test 3: Insufficient Data (< 50 days)**
- Expected: Most indicators unavailable
- Low confidence across board
- Summary reflects limited data

**Test 4: Bullish Scenario**
- Price > SMA50 > SMA200
- RSI > 60
- Positive price changes
- Expected: Overall bullish technical state

**Test 5: Bearish Scenario**
- Price < SMA50 < SMA200
- RSI < 40
- Negative price changes
- Expected: Overall bearish technical state

**Test 6: Mixed Scenario**
- Price > SMA50 but SMA50 < SMA200
- RSI neutral (40-60)
- Mixed price changes
- Expected: Sideways or neutral assessment

### Manual Testing

```bash
# Test with actual stock
python -m app.services.technical_analyzer

# Expected output: Usage instructions and design philosophy
```

## Design Decisions

### 1. Why SMA Instead of EMA?

**Decision:** Use Simple Moving Averages (SMA) instead of Exponential Moving Averages (EMA)

**Rationale:**
- Simpler to understand for educational purposes
- More widely recognized (50-day and 200-day standards)
- Less complex to calculate and explain
- Sufficient for educational trend analysis

### 2. Why 14-Period RSI?

**Decision:** Use standard 14-period RSI

**Rationale:**
- Industry standard period
- Widely recognized and understood
- Balances sensitivity and stability
- Educational familiarity

### 3. Why Custom Trend Assessment?

**Decision:** Build trend assessment from multiple signals instead of single indicator

**Rationale:**
- More robust than single indicator
- Educational: shows how analysts combine signals
- Transparent: shows which signals contributed
- Flexible: adapts to available data

### 4. Why Regime Classification?

**Decision:** Use regime labels (bullish/neutral/bearish) instead of scores

**Rationale:**
- Easier to understand than numerical scores
- Aligns with analyst terminology
- Clearer communication of technical state
- Avoids false precision

### 5. Why No External Indicator Libraries?

**Decision:** Implement indicators from scratch

**Rationale:**
- Educational transparency: show exact calculations
- No black-box dependencies
- Full control over logic
- Easier to explain to users

## Performance

### Computational Complexity

**Moving Averages:**
- SMA50: O(n) where n = number of price points
- SMA200: O(n)
- Overall: O(n) - linear with data size

**RSI:**
- Price deltas: O(n)
- Rolling averages: O(n)
- Overall: O(n)

**Trend Assessment:**
- Price lookbacks: O(1) - constant time
- Signal aggregation: O(1)
- Overall: O(1)

**Total Analysis:** O(n) where n = length of price history

### Typical Performance

**Input:** 250 days of price data

**Expected Time:**
- Moving averages: < 10ms
- RSI calculation: < 10ms
- Trend assessment: < 5ms
- Summary generation: < 5ms
- **Total: < 30ms**

**Memory:** Minimal - operates on DataFrames already in memory

## Future Enhancements

### Planned Features

1. **Additional Indicators**
   - MACD (Moving Average Convergence Divergence)
   - Bollinger Bands
   - Volume analysis
   - Support/Resistance levels

2. **Advanced Trend Analysis**
   - Higher highs / lower lows detection
   - Trend strength measurement
   - Reversal pattern recognition

3. **Multi-Timeframe Analysis**
   - Compare short-term vs long-term trends
   - Timeframe confluence detection

4. **Historical Regime Tracking**
   - Track regime changes over time
   - Show how long current regime has persisted

5. **Comparative Analysis**
   - Compare stock's technical state to sector/index

---

**Technical Layer:** 1  
**Component:** Technical Analysis Engine  
**Created:** 16 January 2026  
**Dependencies:** DataSnapshot, pandas, numpy
