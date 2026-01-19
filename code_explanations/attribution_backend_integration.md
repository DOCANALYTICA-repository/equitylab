# Attribution Backend Integration Documentation

## Overview
This document explains the integration of the Insight Attribution Engine into the `/run-analysis` Flask route, enabling the backend to automatically generate attribution insights for every fundamental analysis request.

## File Location
`app/__init__.py` - `/run-analysis` route

## Integration Purpose
Extend the analysis pipeline to include a reasoning layer that explains WHY the fundamental analysis reached its conclusions. This transforms EquityLab from a simple calculator into an educational platform that teaches analytical thinking.

## Updated Pipeline

### Before (Build 4)
```
User Request
    ↓
[1/3] fetch_stock_data()
    ↓
[2/3] normalize_stock_data()
    ↓
[3/3] analyze_fundamentals()
    ↓
Response with fundamental_analysis
```

### After (Reasoning Layer 2)
```
User Request
    ↓
[1/4] fetch_stock_data()
    ↓
[2/4] normalize_stock_data()
    ↓
[3/4] analyze_fundamentals()
    ↓
[4/4] attribute_fundamental_insights()  ← NEW
    ↓
Response with fundamental_analysis + insight_attribution
```

## Implementation Details

### Import Addition

```python
from app.services.insight_attributor import attribute_fundamental_insights
```

**Purpose**: Import the attribution service convenience function.

### Step Numbering Update

All existing steps updated from `/3` to `/4` to reflect the new 4-step pipeline:
- `[1/3]` → `[1/4]` Fetching stock data
- `[2/3]` → `[2/4]` Normalizing stock data
- `[3/3]` → `[3/4]` Running fundamental analysis

**Purpose**: Maintain accurate progress tracking in logs.

### Step 4: Attribution Generation

```python
logger.info(f"[4/4] Generating insight attribution...")
# Step 4: Attribute insights
attribution = attribute_fundamental_insights(fundamental_results)

# Add attribution to response
response_data['insight_attribution'] = {
    'primary_drivers': attribution.get('primary_drivers', []),
    'secondary_contributors': attribution.get('secondary_contributors', []),
    'drag_factors': attribution.get('drag_factors', []),
    'attribution_summary': attribution.get('attribution_summary', '')
}
```

**What Happens:**
1. Logs start of attribution generation
2. Calls `attribute_fundamental_insights()` with complete fundamental_results
3. Extracts key attribution components
4. Adds new `insight_attribution` key to response

**Input to Attribution:**
```python
fundamental_results = {
    'ticker': 'RELIANCE.NS',
    'company_name': 'Reliance Industries Limited',
    'metric_results': [
        {
            'metric_name': 'Return on Equity (ROE)',
            'computed_value': 18.5,
            'unit': '%',
            'trend_direction': 'improving',
            'weight_applied': 80,
            'confidence_level': 'high',
            'explanation': '...'
        },
        # ... more metrics
    ],
    'summary': {
        'overall_fundamental_quality': '...',
        'key_strengths': [...],
        'key_risks': [...]
    }
}
```

**Output from Attribution:**
```python
attribution = {
    'ticker': 'RELIANCE.NS',
    'company_name': 'Reliance Industries Limited',
    'driver_breakdown': [
        # Full ranked list with impact scores
    ],
    'primary_drivers': [
        {
            'metric_name': 'Return on Equity (ROE)',
            'impact_score': 96.0,
            'computed_value': 18.5,
            'unit': '%',
            'trend_direction': 'improving',
            'confidence_level': 'high',
            'metric_strength': 'positive',
            'weight_applied': 80,
            'reasoning': 'ROE has a positive impact (score: 96.0)...',
            'classification': 'primary'
        }
    ],
    'secondary_contributors': [...],
    'drag_factors': [...],
    'attribution_summary': 'Analysis of Reliance Industries Limited...'
}
```

## Response Structure

### Complete Response JSON

```json
{
  "status": "success",
  "ticker": "RELIANCE.NS",
  "analysis_timestamp": "2026-01-16T10:30:45.123456Z",
  
  "fundamental_analysis": {
    "metric_results": [
      {
        "metric_name": "Return on Equity (ROE)",
        "computed_value": 18.5,
        "unit": "%",
        "trend_direction": "improving",
        "trend_explanation": "ROE improved from 16.2% to 18.5%",
        "weight_applied": 80,
        "confidence_level": "high",
        "explanation": "ROE of 18.5% is considered excellent...",
        "data_used": {...}
      }
    ],
    "summary": {
      "overall_fundamental_quality": "Reliance demonstrates improving...",
      "key_strengths": ["ROE showing positive trend", "..."],
      "key_risks": [],
      "data_availability": {...}
    }
  },
  
  "insight_attribution": {
    "primary_drivers": [
      {
        "metric_name": "Return on Equity (ROE)",
        "impact_score": 96.0,
        "computed_value": 18.5,
        "unit": "%",
        "trend_direction": "improving",
        "confidence_level": "high",
        "metric_strength": "positive",
        "weight_applied": 80,
        "reasoning": "Return on Equity (ROE) has a positive impact (score: 96.0). User assigned high priority (weight: 80). Metric shows strong performance. Improving trend amplifies positive impact.",
        "classification": "primary"
      }
    ],
    "secondary_contributors": [],
    "drag_factors": [],
    "attribution_summary": "Analysis of Reliance Industries Limited reveals strong fundamental characteristics driven primarily by Return on Equity (ROE). The ROE metric carries the highest impact (score: 96.0) due to its positive performance and improving trend."
  }
}
```

### New Keys Added

**Root Level:**
- `insight_attribution` (object): Attribution analysis results

**Inside insight_attribution:**
- `primary_drivers` (array): High positive impact metrics (score ≥ 60)
- `secondary_contributors` (array): Moderate impact metrics (30 ≤ score < 60)
- `drag_factors` (array): Negative impact metrics (score ≤ -30)
- `attribution_summary` (string): Analyst-style paragraph explaining overall drivers

### Existing Keys (Unchanged)

- `status`
- `ticker`
- `analysis_timestamp`
- `fundamental_analysis`
  - `metric_results`
  - `summary`

**Constraint Satisfied**: Existing response structure is preserved; attribution is purely additive.

## Logging Output

### Before Integration
```
============================================================
Stock Analysis Request
============================================================
Ticker: RELIANCE.NS
Analysis Types: ['fundamental']
Metric Weights: {'roe': 80.0, 'revenue_growth': 70.0, 'debt_equity': 60.0}
[1/3] Fetching stock data for RELIANCE.NS...
[2/3] Normalizing stock data...
[3/3] Running fundamental analysis...
Analysis completed successfully for RELIANCE.NS
============================================================
```

### After Integration
```
============================================================
Stock Analysis Request
============================================================
Ticker: RELIANCE.NS
Analysis Types: ['fundamental']
Metric Weights: {'roe': 80.0, 'revenue_growth': 70.0, 'debt_equity': 60.0}
[1/4] Fetching stock data for RELIANCE.NS...
[2/4] Normalizing stock data...
[3/4] Running fundamental analysis...
[4/4] Generating insight attribution...         ← NEW
Analysis completed successfully for RELIANCE.NS
============================================================
```

**Changes:**
- Step counters updated to `/4`
- New log line for attribution generation

## Performance Impact

### Additional Processing Time
- **Attribution computation**: < 5ms (pure Python, O(n) where n = number of metrics)
- **No external calls**: No API requests, database queries, or network I/O
- **Minimal memory**: Reuses existing fundamental_results data

### Total Pipeline Timing
- Fetch data: 2-5 seconds (Yahoo Finance API)
- Normalize: < 100ms
- Analyze: < 100ms
- **Attribute: < 5ms** ← NEW
- **Total: ~2-5 seconds** (dominated by data fetch, attribution negligible)

### Response Size Impact
- Additional JSON: ~1-3 KB per response (attribution fields)
- Acceptable for web responses
- Could be optimized if needed (exclude driver_breakdown from response)

## Error Handling

### Attribution Failure

The attribution step is wrapped by the route's existing try-except:

```python
try:
    # ... existing steps ...
    attribution = attribute_fundamental_insights(fundamental_results)
    # ... add to response ...
except Exception as e:
    logger.error(f"Error during analysis: {str(e)}", exc_info=True)
    return jsonify({
        'status': 'error',
        'message': f'Analysis error: {str(e)}',
        'data': None
    }), 500
```

**Behavior:**
- If attribution fails, entire request returns 500 error
- Error logged with full stack trace
- User sees generic "Analysis error" message

### Empty/Missing Metrics

If fundamental analysis returns no metrics:

```python
attribution = {
    'primary_drivers': [],
    'secondary_contributors': [],
    'drag_factors': [],
    'attribution_summary': 'Insufficient data available to attribute insights...'
}
```

Response includes empty arrays and explanatory summary.

## Testing

### Manual Testing

**Test 1: Successful Analysis with Attribution**
```bash
# Request
POST /run-analysis
stock_ticker=RELIANCE.NS
analysis_types=fundamental
weight_roe=80
weight_revenue_growth=70
weight_debt_equity=60

# Expected
200 OK
{
  "fundamental_analysis": {...},
  "insight_attribution": {
    "primary_drivers": [1-3 items],
    "attribution_summary": "Analysis of Reliance..."
  }
}
```

**Test 2: Multiple Metrics with Mixed Impact**
```bash
# Scenario: Stock with strong ROE, weak debt-to-equity
# Expected
primary_drivers: [ROE]
drag_factors: [Debt-to-Equity]
attribution_summary: mentions both drivers and drags
```

**Test 3: Low Weight Metrics**
```bash
# All weights set to < 30
# Expected
primary_drivers: []
secondary_contributors: []
attribution_summary: mentions insufficient prioritization
```

### Integration Testing

```python
def test_attribution_in_response():
    with app.test_client() as client:
        response = client.post('/run-analysis', data={
            'stock_ticker': 'RELIANCE.NS',
            'analysis_types': ['fundamental'],
            'weight_roe': '80',
            'weight_revenue_growth': '70',
            'weight_debt_equity': '60'
        })
        
        assert response.status_code == 200
        data = response.get_json()
        
        # Check fundamental analysis exists
        assert 'fundamental_analysis' in data
        
        # Check attribution exists
        assert 'insight_attribution' in data
        assert 'primary_drivers' in data['insight_attribution']
        assert 'attribution_summary' in data['insight_attribution']
        
        # Check attribution has content
        attribution = data['insight_attribution']
        assert isinstance(attribution['primary_drivers'], list)
        assert isinstance(attribution['attribution_summary'], str)
        assert len(attribution['attribution_summary']) > 0
```

## Design Decisions

### 1. Why After Fundamental Analysis?

**Reasoning:** Attribution analyzes fundamental results, so it must come after:
```
analyze_fundamentals() → fundamental_results → attribute_insights(fundamental_results)
```

### 2. Why Extract Specific Keys Only?

The response includes:
```python
{
    'primary_drivers': attribution.get('primary_drivers', []),
    'secondary_contributors': attribution.get('secondary_contributors', []),
    'drag_factors': attribution.get('drag_factors', []),
    'attribution_summary': attribution.get('attribution_summary', '')
}
```

**Excluded:**
- `driver_breakdown`: Full ranked list (redundant with other keys)
- `ticker`: Already in root response
- `company_name`: Already in root response

**Reasoning:** Keep response lean; frontend only needs actionable classifications.

### 3. Why Separate Key (insight_attribution)?

**Alternative:** Could nest under `fundamental_analysis.attribution`

**Decision:** Separate root-level key because:
- Attribution is a distinct reasoning layer, not part of calculation
- Easier for frontend to consume
- Could add other reasoning types later (technical_attribution, etc.)
- Clear separation of concerns

### 4. Why Not Optional?

**Alternative:** Make attribution optional via query parameter

**Decision:** Always include because:
- Minimal performance cost (< 5ms)
- Core educational feature
- Consistent response structure
- Simpler frontend logic

### 5. Why Log Before and After?

```python
logger.info(f"[4/4] Generating insight attribution...")
attribution = attribute_fundamental_insights(...)
# (no log after, relies on final "Analysis completed" log)
```

**Reasoning:**
- Progress indicator before long operations
- Final log covers entire request completion
- Keeps logs concise

## Future Enhancements

### Planned Features

1. **Conditional Attribution**
   ```python
   if request.args.get('include_attribution', 'true') == 'true':
       # Generate attribution
   ```

2. **Attribution Depth Control**
   ```python
   depth = request.args.get('attribution_depth', 'full')
   # 'summary', 'drivers', 'full'
   ```

3. **Performance Optimization**
   - Cache attribution for same ticker + weights
   - Lazy evaluation (compute on demand)

4. **Enhanced Logging**
   ```python
   logger.info(f"Attribution: {len(primary_drivers)} drivers, "
              f"{len(drag_factors)} drags")
   ```

5. **Error Recovery**
   - If attribution fails, return fundamental analysis without attribution
   - Include warning in response

## Backward Compatibility

### Existing Clients

Clients that only read `fundamental_analysis` key will continue to work:

```javascript
// Old code (still works)
const metrics = response.fundamental_analysis.metric_results;

// New code (enhanced)
const attribution = response.insight_attribution.attribution_summary;
```

**No breaking changes**: New key is additive only.

### API Versioning (Future)

If response structure changes significantly:

```python
@app.route('/api/v2/run-analysis', methods=['POST'])
def run_analysis_v2():
    # New version with different structure
```

Current route becomes v1, new features in v2.

## Security Considerations

### Input Validation

Attribution uses existing fundamental_results (already validated):
- No new user input
- No injection risks
- Same data quality guarantees

### Output Sanitization

Attribution generates text strings:
- All text from internal logic (no external sources)
- No XSS risk (frontend must still escape HTML)
- No sensitive data exposure

## Monitoring and Debugging

### Key Metrics to Track

1. **Attribution generation time**: Should stay < 10ms
2. **Attribution failure rate**: Should be 0% (if fundamentals succeed)
3. **Empty attribution rate**: Track how often no drivers are identified

### Debugging Tips

**Issue: Attribution not in response**
- Check logs for "[4/4] Generating insight attribution..."
- Verify fundamental analysis succeeded
- Check for exceptions in logs

**Issue: Empty primary_drivers**
- All weights too low (< 30)
- All metrics have neutral strength
- Low confidence reducing impact scores

**Issue: Unexpected classification**
- Review impact score calculation in logs
- Check metric strength thresholds
- Verify trend modifiers applied correctly

## Example Request/Response

### Full Example

**Request:**
```http
POST /run-analysis HTTP/1.1
Content-Type: application/x-www-form-urlencoded

stock_ticker=RELIANCE.NS&
analysis_types=fundamental&
weight_roe=80&
weight_revenue_growth=70&
weight_debt_equity=60
```

**Response:**
```json
{
  "status": "success",
  "ticker": "RELIANCE.NS",
  "analysis_timestamp": "2026-01-16T10:30:45.123456Z",
  "fundamental_analysis": {
    "metric_results": [/* 3 metrics */],
    "summary": {/* strengths, risks, quality */}
  },
  "insight_attribution": {
    "primary_drivers": [
      {
        "metric_name": "Return on Equity (ROE)",
        "impact_score": 96.0,
        "reasoning": "ROE has a positive impact (score: 96.0). User assigned high priority (weight: 80). Metric shows strong performance. Improving trend amplifies positive impact."
      }
    ],
    "secondary_contributors": [
      {
        "metric_name": "Revenue Growth",
        "impact_score": 58.8,
        "reasoning": "Revenue Growth has a positive impact (score: 58.8)..."
      }
    ],
    "drag_factors": [],
    "attribution_summary": "Analysis of Reliance Industries Limited reveals strong fundamental characteristics driven primarily by Return on Equity (ROE) and Revenue Growth. The ROE metric carries the highest impact (score: 96.0) due to its positive performance and improving trend."
  }
}
```

---

**Reasoning Layer:** 2  
**Component:** Attribution Backend Integration  
**Created:** 16 January 2026  
**Dependencies:** InsightAttributor, FundamentalAnalyzer, Flask route
