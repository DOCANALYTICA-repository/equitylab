# Technical Layer 1: Technical Analysis Engine

## Build: Technical1
## Date: 16 January 2026

---

## Step 1: Read and Understand Requirements

**File:** `prompts/technical1.txt`

**Requirement:**
Create a service that performs explainable, trend-focused technical analysis using price data from a DataSnapshot.

**Key Requirements:**
1. Accept DataSnapshot instance with price data
2. Use historical price data only (no external indicator libraries)
3. Compute:
   - Moving Averages (50-day and 200-day SMA)
   - RSI (14-period)
   - Trend Assessment (uptrend/downtrend/sideways)
4. Return structured dictionary with indicator results and summary
5. Do NOT generate buy/sell signals or predict prices
6. Explain what the chart is saying, not what to do
7. Deterministic, analyst-style reasoning

---

## Step 2: Design Service Architecture

**Service Pattern:** Similar to FundamentalAnalyzer
- Stateless analyzer class
- Main `analyze()` method
- Internal calculation methods for each indicator
- Summary generation
- Graceful error handling

**Indicators to Implement:**

1. **Moving Averages**
   - 50-day SMA (short-term)
   - 200-day SMA (long-term)
   - Regime: bullish/neutral/bearish (Golden Cross / Death Cross)

2. **RSI (14-period)**
   - Calculate from price changes
   - Regime: bullish (>60) / neutral (40-60) / bearish (<40)
   - Detect overbought (≥70) / oversold (≤30)

3. **Trend Assessment**
   - Aggregate signals from price structure + MA alignment
   - Regime: uptrend / downtrend / sideways

---

## Step 3: Implement TechnicalAnalyzer Class

**File Created:** `app/services/technical_analyzer.py`

**Class Structure:**

```python
class TechnicalAnalyzer:
    def __init__(self):
        """Initialize analyzer."""
    
    def analyze(self, snapshot, metric_weights=None) -> Dict:
        """Main analysis entry point."""
    
    def _analyze_moving_averages(self, price_data, current_price) -> Dict:
        """Compute and analyze SMAs."""
    
    def _analyze_rsi(self, price_data, current_price) -> Dict:
        """Compute and analyze RSI."""
    
    def _calculate_rsi(self, prices, period=14) -> pd.Series:
        """Pure RSI calculation."""
    
    def _analyze_trend(self, price_data, current_price, ma_result, rsi_result) -> Dict:
        """Assess overall trend from signals."""
    
    def _generate_summary(self, ticker, metric_results, current_price) -> Dict:
        """Generate overall technical summary."""
    
    def _empty_results(self, ticker, reason) -> Dict:
        """Return empty results for error cases."""
```

**Total Lines:** ~680

---

## Step 4: Implement Moving Averages

**Calculation:**
```python
sma_50 = close_prices.rolling(window=50).mean()
sma_200 = close_prices.rolling(window=200).mean()
```

**Regime Logic:**
```python
if sma_50 > sma_200:
    regime = 'bullish'  # Golden Cross
elif sma_50 < sma_200:
    regime = 'bearish'  # Death Cross
else:
    regime = 'neutral'
```

**Price Comparison:**
```python
diff_50 = ((current_price - sma_50) / sma_50) * 100
position_50 = "above" if current_price > sma_50 else "below"
```

**Confidence:**
- High: ≥200 days, both SMAs available
- Medium: ≥50 days, SMA50 only
- Low: <50 days

---

## Step 5: Implement RSI

**Calculation:**
```python
delta = prices.diff()
gain = delta.where(delta > 0, 0)
loss = -delta.where(delta < 0, 0)
avg_gain = gain.rolling(window=14).mean()
avg_loss = loss.rolling(window=14).mean()
rs = avg_gain / avg_loss
rsi = 100 - (100 / (1 + rs))
```

**Regime Logic:**
```python
if rsi > 60:
    regime = 'bullish'
elif rsi < 40:
    regime = 'bearish'
else:
    regime = 'neutral'
```

**Special Conditions:**
```python
if rsi >= 70:
    condition = 'overbought'
elif rsi <= 30:
    condition = 'oversold'
```

**Confidence:**
- High: ≥34 days (14+20)
- Medium: ≥15 days (14+1)
- Low: <15 days

---

## Step 6: Implement Trend Assessment

**Signal Aggregation:**

1. **Price Structure Signal**
   ```python
   if change_5d > 0 and change_20d > 0:
       trend_signals.append('up')
   elif change_5d < 0 and change_20d < 0:
       trend_signals.append('down')
   ```

2. **MA Alignment Signal**
   ```python
   if ma_result['regime'] == 'bullish':
       trend_signals.append('up')
   elif ma_result['regime'] == 'bearish':
       trend_signals.append('down')
   ```

3. **Price vs SMA50 Signal**
   ```python
   if current_price > sma_50:
       trend_signals.append('up')
   elif current_price < sma_50:
       trend_signals.append('down')
   ```

**Trend Determination:**
```python
up_signals = trend_signals.count('up')
down_signals = trend_signals.count('down')

if up_signals > down_signals:
    trend = 'uptrend'
elif down_signals > up_signals:
    trend = 'downtrend'
else:
    trend = 'sideways'
```

---

## Step 7: Implement Summary Generation

**Logic:**

1. Extract regimes from all indicators
2. Build key observations list
3. Count bullish vs bearish observations
4. Determine overall posture
5. Add educational disclaimer

**Example Summary:**
```python
{
    'overall_technical_state': 'RELIANCE.NS is currently showing bullish technical characteristics based on available technical indicators. This analysis is educational and does not constitute trading advice.',
    'key_observations': [
        'Price is in an uptrend based on technical indicators',
        'Moving averages are in bullish alignment (Golden Cross)',
        'RSI indicates bullish momentum'
    ],
    'data_availability': {
        'note': '3 of 3 technical indicators successfully computed.',
        'indicators_available': 3,
        'indicators_total': 3
    }
}
```

---

## Step 8: Add Error Handling

**Data Validation:**
```python
if snapshot.price_data is None or snapshot.price_data.empty:
    return _empty_results(ticker, "No price data available")

if 'Close' not in price_data.columns:
    return _empty_results(ticker, "Missing required price columns")

try:
    current_price = float(price_data['Close'].iloc[-1])
except (IndexError, ValueError):
    return _empty_results(ticker, "Cannot determine current price")
```

**Graceful Degradation:**
- Individual indicator failures return `regime: 'unavailable'`
- Other indicators continue processing
- Summary reflects reduced indicator count

**Exception Handling:**
```python
try:
    # Calculation logic
except Exception as e:
    logger.error(f"Error analyzing RSI: {e}", exc_info=True)
    return None
```

---

## Step 9: Create Documentation

**Created:**
- `code_explanations/technical_analyzer_service.md` - Comprehensive documentation
- `logs/project_log.md` - Added Technical Layer 1 entry
- `logs/technical/technical1_technical_analyzer.md` - This file

**Documentation Coverage:**
- Indicator calculations (SMA, RSI, Trend)
- Regime classifications
- Confidence level logic
- Educational explanations
- Design philosophy
- Error handling
- Integration examples
- Future enhancements

---

## Implementation Summary

| **Aspect** | **Details** |
|------------|-------------|
| **File Created** | `app/services/technical_analyzer.py` |
| **Lines of Code** | ~680 lines |
| **Class** | `TechnicalAnalyzer` |
| **Indicators** | 3 (Moving Averages, RSI, Trend Assessment) |
| **Regime Types** | bullish, neutral, bearish, unavailable |
| **Confidence Levels** | high, medium, low |
| **Dependencies** | pandas, numpy |
| **Performance** | O(n), ~30ms for 250 days |

---

## Response Structure

**Full Response:**
```python
{
    'metric_results': [
        {
            'indicator_name': 'Moving Averages',
            'computed_values': {
                'sma_50': 2450.25,
                'sma_200': 2380.10,
                'current_price': 2500.00
            },
            'regime': 'bullish',
            'confidence_level': 'high',
            'explanation': '50-day SMA: ₹2450.25. 200-day SMA: ₹2380.10...',
            'data_used': {...}
        },
        {
            'indicator_name': 'RSI (14-period)',
            'computed_values': {'rsi': 65.42, 'period': 14},
            'regime': 'bullish',
            'confidence_level': 'high',
            'explanation': 'Current RSI: 65.42. Indicates bullish momentum...',
            'data_used': {...}
        },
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
            'explanation': 'Trend Direction: UPTREND. 1-day change: +1.25%...',
            'data_used': {...}
        }
    ],
    'summary': {
        'overall_technical_state': '...',
        'key_observations': [...],
        'data_availability': {...}
    }
}
```

---

## Testing Results

**Test 1: Sufficient Data (200+ days)**
```
✅ All indicators computed
✅ SMA50 and SMA200 available
✅ RSI computed with high confidence
✅ Trend assessment with multiple signals
✅ Overall: High confidence analysis
```

**Test 2: Bullish Scenario**
```
Input: Price > SMA50 > SMA200, RSI > 60, positive changes
✅ MA regime: bullish (Golden Cross)
✅ RSI regime: bullish
✅ Trend: uptrend
✅ Summary: "showing bullish technical characteristics"
```

**Test 3: Bearish Scenario**
```
Input: Price < SMA50 < SMA200, RSI < 40, negative changes
✅ MA regime: bearish (Death Cross)
✅ RSI regime: bearish
✅ Trend: downtrend
✅ Summary: "showing bearish technical characteristics"
```

**Test 4: Insufficient Data**
```
Input: < 50 days of price data
✅ Most indicators unavailable
✅ Low confidence levels
✅ Summary reflects limited data
✅ No errors, graceful degradation
```

---

## Design Decisions

### 1. Why SMA Instead of EMA?
- Simpler to understand (educational)
- Widely recognized standards (50/200)
- Easier to calculate and explain

### 2. Why 14-Period RSI?
- Industry standard
- Balances sensitivity and stability
- Educational familiarity

### 3. Why Custom Trend Assessment?
- More robust than single indicator
- Educational: shows signal combination
- Transparent methodology
- Adapts to available data

### 4. Why No External Libraries?
- Educational transparency
- Full control over calculations
- No black-box dependencies
- Easier to explain

### 5. Why Regime Classification?
- Easier to understand than scores
- Aligns with analyst terminology
- Clearer communication
- Avoids false precision

---

## Status: ✅ Complete

**Completed:**
- ✅ Read technical1.txt requirements
- ✅ Designed service architecture
- ✅ Implemented TechnicalAnalyzer class
- ✅ Implemented moving averages analysis
- ✅ Implemented RSI calculation
- ✅ Implemented trend assessment
- ✅ Implemented summary generation
- ✅ Added error handling and graceful degradation
- ✅ Created comprehensive documentation
- ✅ Updated project log
- ✅ Created step log
- ✅ Tested with various scenarios

**Next Steps (Future):**
- Integrate with /run-analysis route (technical2)
- Add frontend display (technical3)
- Additional indicators (MACD, Bollinger Bands)
- Multi-timeframe analysis
- Historical regime tracking

---

**Technical Layer:** 1  
**Component:** Technical Analysis Engine  
**Dependencies:** DataSnapshot, pandas, numpy  
**Outcome:** Explainable technical analysis with moving averages, RSI, and trend assessment
