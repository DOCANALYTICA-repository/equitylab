# Fundamental Analyzer Service Documentation

## Overview
The Fundamental Analyzer Service is the third build component of EquityLab, providing explainable fundamental analysis of normalized stock data. It acts as a "junior equity analyst" - explaining its reasoning rather than just producing numbers.

## File Location
`app/services/fundamental_analyzer.py`

## Core Philosophy
**Educational, Not Prescriptive**: This service explains what the numbers mean and identifies trends, but deliberately avoids:
- Buy/sell recommendations
- Price predictions
- Investment advice

## Architecture

### Class: `FundamentalAnalyzer`

A service class that:
1. Accepts normalized stock data (DataSnapshot)
2. Accepts user-defined metric weights (0-100 scale)
3. Computes requested fundamental metrics
4. Analyzes trends (improving/declining/stable)
5. Returns structured, explainable results

### Primary Method: `analyze(snapshot, metric_weights)`

**Input:**
- `snapshot` (DataSnapshot): Normalized stock data from DataNormalizer
- `metric_weights` (Dict[str, float]): User preferences for metrics
  - `'roe'`: Weight for Return on Equity (0-100)
  - `'revenue_growth'`: Weight for Revenue Growth (0-100)
  - `'debt_equity'`: Weight for Debt-to-Equity Ratio (0-100)

**Output:**
```python
{
    'ticker': str,
    'company_name': str,
    'metric_results': [
        {
            'metric_name': str,
            'computed_value': float,
            'unit': str,
            'trend_direction': 'improving' | 'declining' | 'stable' | 'unavailable',
            'trend_explanation': str,
            'weight_applied': float,
            'confidence_level': 'high' | 'medium' | 'low',
            'explanation': str,
            'data_used': dict
        },
        ...
    ],
    'summary': {
        'overall_fundamental_quality': str,
        'key_strengths': List[str],
        'key_risks': List[str],
        'data_availability': dict
    }
}
```

## Fundamental Metrics

### 1. Return on Equity (ROE)

**Formula:** `ROE = (Net Income / Shareholders' Equity) × 100`

**Purpose:** Measures how efficiently a company uses shareholder capital to generate profits.

**Data Sources:**
- Net Income: From income statement
- Shareholders' Equity: From balance sheet

**Quality Thresholds:**
- Excellent: ROE > 20%
- Good: ROE 15-20%
- Moderate: ROE 10-15%
- Weak: ROE 0-10%
- Negative: ROE < 0%

**Trend Detection:**
- Improving: Current ROE > Previous ROE × 1.05 (5% increase)
- Declining: Current ROE < Previous ROE × 0.95 (5% decrease)
- Stable: Within 5% range

**Explanation Logic:**
- Assesses ROE quality based on threshold
- Explains profitability relative to equity
- Highlights trend implications for capital efficiency
- Formats numbers in INR (₹) with appropriate units (T/B/M)

### 2. Revenue Growth

**Formula:** `Growth Rate = ((Current Revenue - Previous Revenue) / Previous Revenue) × 100`

**Purpose:** Measures top-line business expansion over time.

**Data Sources:**
- Total Revenue: From income statement (multiple periods)

**Calculation Method:**
1. Calculate period-over-period growth rates
2. Compute average growth across all periods
3. Compare latest growth to average to identify trend

**Quality Thresholds:**
- Strong: Growth > 15%
- Healthy: Growth 8-15%
- Moderate: Growth 3-8%
- Slow: Growth 0-3%
- Negative: Growth < 0%

**Trend Detection:**
- Improving: Latest growth > Average growth
- Declining: Latest growth < Average growth × 0.8
- Stable: Within range

**Explanation Logic:**
- Describes growth quality
- Provides context on revenue expansion
- Compares latest period to previous
- Notes acceleration or deceleration

### 3. Debt-to-Equity Ratio

**Formula:** `D/E Ratio = Total Debt / Shareholders' Equity`

**Purpose:** Measures financial leverage and capital structure risk.

**Data Sources:**
- Total Debt: From balance sheet
- Shareholders' Equity: From balance sheet

**Quality Thresholds:**
- Conservative: D/E < 0.3
- Moderate: D/E 0.3-0.7
- Elevated: D/E 0.7-1.5
- High: D/E > 1.5

**Trend Detection:**
- Improving: D/E decreasing by >10% (lower leverage is better)
- Declining: D/E increasing by >10% (higher leverage is worse)
- Stable: Within 10% range

**Note:** For this metric, "declining" trend means the company is taking on more debt (which is a risk), while "improving" means reducing leverage.

**Explanation Logic:**
- Assesses leverage quality
- Explains financial stability implications
- Highlights risk from high leverage
- Notes changes in capital structure

## Confidence Levels

Confidence in metric calculations depends on data availability:

- **High Confidence:** 4+ periods of data available
- **Medium Confidence:** 2-3 periods of data available
- **Low Confidence:** Only 1 period available or metric unavailable

More periods allow for robust trend analysis and reduce impact of one-time events.

## Data Handling

### Metric Extraction

The `_extract_metric()` helper tries multiple possible names for each financial metric:

**Net Income:**
- "Net Income"
- "Net Income Common Stockholders"

**Shareholders' Equity:**
- "Stockholders Equity"
- "Total Stockholder Equity"
- "Total Equity"

**Total Debt:**
- "Total Debt"
- "Long Term Debt"
- "Net Debt"

**Total Revenue:**
- "Total Revenue"
- "Revenue"

This flexible approach accounts for variations in yfinance data structure.

### Missing Data Handling

When a metric cannot be calculated:
1. Returns structured "unavailable" result
2. Provides clear reason (e.g., "Financial statements not available")
3. Sets trend_direction to 'unavailable'
4. Sets confidence_level to 'low'
5. Includes explanation of why calculation failed

This graceful degradation ensures the service always returns valid results.

## Summary Generation

The `_generate_summary()` method creates an overall assessment by:

1. **Counting Available Metrics:** Separates successfully calculated from unavailable metrics

2. **Identifying Strengths:** Recognizes positive signals:
   - Improving trends
   - ROE > 15%
   - Revenue growth > 10%
   - D/E < 0.5

3. **Identifying Risks:** Flags concerning patterns:
   - Declining trends
   - ROE < 10%
   - Revenue growth < 3%
   - D/E > 1.5

4. **Overall Quality Assessment:** Synthesizes metric trends into narrative

5. **Data Availability Note:** Informs user of calculation success rate

## Example Usage

```python
from app.services.data_fetcher import fetch_stock_data
from app.services.data_normalizer import normalize_stock_data
from app.services.fundamental_analyzer import analyze_fundamentals

# Fetch and normalize data
raw_data = fetch_stock_data("RELIANCE.NS")
snapshot = normalize_stock_data(raw_data)

# Define user preferences (0-100 weights)
weights = {
    'roe': 80,
    'revenue_growth': 70,
    'debt_equity': 60
}

# Perform analysis
results = analyze_fundamentals(snapshot, weights)

# Access results
for metric in results['metric_results']:
    print(f"\n{metric['metric_name']}")
    print(f"Value: {metric['computed_value']}{metric['unit']}")
    print(f"Trend: {metric['trend_direction']}")
    print(f"Explanation: {metric['explanation']}")

print(f"\n{results['summary']['overall_fundamental_quality']}")
print(f"Strengths: {results['summary']['key_strengths']}")
print(f"Risks: {results['summary']['key_risks']}")
```

## Dependencies

- **pandas:** Data manipulation and Series operations
- **logging:** Service activity tracking
- **DataSnapshot:** From data_normalizer service

## Logging

The service logs:
- INFO: Service initialization, analysis start/completion, metric calculations
- WARNING: Missing metrics in financial statements
- ERROR: Calculation errors with stack traces
- DEBUG: Metric extraction details

## Design Decisions

### 1. Why Separate Metric Analysis?
Each metric (`_analyze_roe`, `_analyze_revenue_growth`, `_analyze_debt_equity`) is independent:
- Failure of one doesn't break others
- Easy to add new metrics
- Clear separation of concerns

### 2. Why Trend Analysis?
Trends provide context:
- A single ROE of 18% is good
- An ROE improving from 12% to 18% tells a better story
- Declining metrics warrant attention even if absolute values are acceptable

### 3. Why No Recommendations?
This is an educational tool:
- Explains fundamentals to help users learn
- Avoids liability of investment advice
- Encourages informed decision-making

### 4. Why Confidence Levels?
Transparency about data quality:
- Users should know if analysis is based on 1 period vs 4+ periods
- Prevents overconfidence in limited data
- Encourages seeking additional information

### 5. Why Human-Readable Explanations?
Educational mission:
- Not just "ROE = 18.5%"
- But "ROE of 18.5% is excellent. The company generates strong returns..."
- Helps users understand what numbers mean

## Error Handling

The service uses defensive programming:

1. **None Checks:** Validates financial statements exist
2. **Missing Metric Handling:** Tries multiple names for each metric
3. **Zero Division Protection:** Checks denominators before division
4. **NaN Detection:** Uses `pd.isna()` to catch missing values
5. **Exception Catching:** try-except blocks with error logging
6. **Graceful Degradation:** Returns unavailable results instead of crashing

## Integration Points

### Input (from DataNormalizer):
- Receives `DataSnapshot` with normalized financial statements
- Expects pandas DataFrames with financial metrics as index

### Output (to Flask Routes):
- Returns structured dict ready for JSON serialization
- Can be directly passed to frontend

### Future Integration:
- Will be called from `/run-analysis` route
- Combined with other analyzers (technical, sentiment, etc.)
- Results aggregated into overall equity report

## Testing Recommendations

1. **Happy Path:** Test with complete financial data (RELIANCE.NS, TCS.NS)
2. **Missing Data:** Test with stocks lacking financial statements
3. **Single Period:** Test with minimal historical data
4. **Edge Cases:** Test with zero equity, negative income, etc.
5. **Trend Detection:** Verify improving/declining/stable classifications
6. **Explanation Quality:** Review human-readable text for clarity

## Future Enhancements

Potential improvements for later builds:
1. Additional metrics (P/E ratio, EPS growth, FCF, ROIC)
2. Industry benchmark comparisons
3. Multi-year trend visualization data
4. Sector-specific metric weighting suggestions
5. Historical metric tracking over time

---

**Build:** 3  
**Component:** Fundamental Analysis Engine  
**Created:** 2024  
**Dependencies:** DataSnapshot (build2), pandas, logging
