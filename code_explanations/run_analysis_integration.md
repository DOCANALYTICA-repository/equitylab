# /run-analysis Route Integration Documentation

## Overview
This document explains the updated `/run-analysis` POST route that integrates the complete fundamental analysis pipeline into the EquityLab Flask application.

## File Location
`app/__init__.py` - `/run-analysis` route handler

## Integration Purpose
Transform the Flask application from a simple form handler into a fully functional stock analysis platform by connecting:
1. Data Fetcher Service → Raw stock data
2. Data Normalizer Service → Clean snapshots
3. Fundamental Analyzer Service → Explainable results

## Route Details

### Endpoint
`POST /run-analysis`

### Request Format
HTML form submission with:
- `stock_ticker` (text): Stock symbol (e.g., "RELIANCE.NS")
- `analysis_types[]` (checkboxes): Analysis types to run (e.g., "fundamental")
- `weight_roe` (range): ROE weight (0-100)
- `weight_revenue_growth` (range): Revenue Growth weight (0-100)
- `weight_debt_equity` (range): Debt-to-Equity weight (0-100)

### Response Format
JSON response:
```json
{
    "status": "success" | "error",
    "ticker": "RELIANCE.NS",
    "analysis_timestamp": "2026-01-15T10:30:45.123456Z",
    "fundamental_analysis": {
        "metric_results": [
            {
                "metric_name": "Return on Equity (ROE)",
                "computed_value": 18.5,
                "unit": "%",
                "trend_direction": "improving",
                "trend_explanation": "...",
                "weight_applied": 80.0,
                "confidence_level": "high",
                "explanation": "...",
                "data_used": {...}
            }
        ],
        "summary": {
            "overall_fundamental_quality": "...",
            "key_strengths": [...],
            "key_risks": [...],
            "data_availability": {...}
        }
    },
    "message": "..." // Only on errors
}
```

## Implementation Flow

### Phase 1: Input Extraction & Validation

```python
# Extract and validate ticker
stock_ticker = request.form.get('stock_ticker', '').strip().upper()

if not stock_ticker:
    return jsonify({
        'status': 'error',
        'message': 'Stock ticker is required',
        'data': None
    }), 400
```

**Key Points:**
- Ticker is stripped of whitespace and uppercased
- Empty ticker returns 400 Bad Request
- Provides clear error message to user

### Phase 2: Metric Weight Extraction

```python
metric_weights = {}
weight_mapping = {
    'pe_ratio': 'pe_ratio',
    'roe': 'roe',
    'debt_equity': 'debt_equity',
    'rsi': 'rsi',
    'moving_average': 'moving_average'
}

for form_key, service_key in weight_mapping.items():
    weight_key = f'weight_{form_key}'
    weight_value = request.form.get(weight_key, '0')
    try:
        metric_weights[service_key] = float(weight_value)
    except ValueError:
        metric_weights[service_key] = 0.0
```

**Key Points:**
- Maps form field names to service parameter names
- Defaults to 0 if weight not provided
- Handles invalid numeric values gracefully
- Includes revenue_growth as a special case

### Phase 3: Three-Step Analysis Pipeline

#### Step 1: Fetch Stock Data

```python
logger.info(f"[1/3] Fetching stock data for {stock_ticker}...")
raw_data = fetch_stock_data(stock_ticker)

if not raw_data or raw_data.get('status') == 'error':
    logger.error(f"Failed to fetch data for {stock_ticker}")
    return jsonify({
        'status': 'error',
        'message': f'Unable to fetch data for ticker {stock_ticker}. Please verify the ticker symbol.',
        'data': None
    }), 404
```

**What Happens:**
- Calls `fetch_stock_data()` from DataFetcher service
- Retrieves historical price data, company info, financial statements from Yahoo Finance
- Returns 404 if ticker is invalid or data unavailable
- Logs progress for debugging

**Error Handling:**
- Invalid ticker → 404 with helpful message
- Network issues → Caught by service, logged
- Timeout → Service handles retry logic

#### Step 2: Normalize Data

```python
logger.info(f"[2/3] Normalizing stock data...")
snapshot = normalize_stock_data(raw_data)

if not snapshot:
    logger.error(f"Failed to normalize data for {stock_ticker}")
    return jsonify({
        'status': 'error',
        'message': 'Data normalization failed',
        'data': None
    }), 500
```

**What Happens:**
- Calls `normalize_stock_data()` from DataNormalizer service
- Transforms raw yfinance data into clean DataSnapshot object
- Standardizes price data, financial statements, metadata
- Returns 500 if normalization fails

**Error Handling:**
- Malformed data → 500 error
- Missing required fields → Service handles gracefully
- Logs normalization issues

#### Step 3: Run Fundamental Analysis

```python
logger.info(f"[3/3] Running fundamental analysis...")
fundamental_results = analyze_fundamentals(snapshot, metric_weights)

if not fundamental_results:
    logger.error(f"Fundamental analysis failed for {stock_ticker}")
    return jsonify({
        'status': 'error',
        'message': 'Fundamental analysis failed',
        'data': None
    }), 500
```

**What Happens:**
- Calls `analyze_fundamentals()` from FundamentalAnalyzer service
- Computes ROE, Revenue Growth, Debt-to-Equity based on weights
- Generates trend analysis and explanations
- Returns structured results with metric_results and summary

**Error Handling:**
- Analysis calculation error → 500 error
- Missing financial data → Service returns "unavailable" results
- Logs analysis progress and errors

### Phase 4: Response Construction

```python
analysis_timestamp = datetime.utcnow().isoformat() + 'Z'
response_data = {
    'status': 'success',
    'ticker': stock_ticker,
    'analysis_timestamp': analysis_timestamp,
    'fundamental_analysis': {
        'metric_results': fundamental_results.get('metric_results', []),
        'summary': fundamental_results.get('summary', {})
    }
}

return jsonify(response_data)
```

**Key Points:**
- Timestamp in ISO 8601 format with 'Z' (UTC)
- Extracts metric_results and summary from analyzer output
- Clean JSON structure for frontend consumption
- 200 OK status code for successful analysis

## Error Handling Strategy

### 1. Input Validation Errors (400)
- Missing ticker
- Invalid form data format

### 2. Data Not Found Errors (404)
- Invalid stock ticker
- No data available for ticker
- Ticker not in Yahoo Finance database

### 3. Server/Analysis Errors (500)
- Normalization failure
- Analysis computation errors
- Unexpected exceptions

### 4. Exception Handling

```python
except Exception as e:
    logger.error(f"Error during analysis: {str(e)}", exc_info=True)
    return jsonify({
        'status': 'error',
        'message': f'Analysis error: {str(e)}',
        'data': None
    }), 500
```

**What Happens:**
- Catches any unexpected exceptions
- Logs full stack trace with `exc_info=True`
- Returns generic error message to user
- Prevents application crash

## Logging Strategy

The route logs each major step:

```python
logger.info("=" * 60)
logger.info("Stock Analysis Request")
logger.info("=" * 60)
logger.info(f"Ticker: {stock_ticker}")
logger.info(f"Analysis Types: {analysis_types}")
logger.info(f"Metric Weights: {metric_weights}")

logger.info(f"[1/3] Fetching stock data for {stock_ticker}...")
logger.info(f"[2/3] Normalizing stock data...")
logger.info(f"[3/3] Running fundamental analysis...")

logger.info(f"Analysis completed successfully for {stock_ticker}")
logger.info("=" * 60)
```

**Benefits:**
- Visual separators for request boundaries
- Progress tracking ([1/3], [2/3], [3/3])
- Input parameter logging for debugging
- Success/failure logging
- Easy to trace request flow in logs

## Service Integration

### Import Statements

```python
from app.services.data_fetcher import fetch_stock_data
from app.services.data_normalizer import normalize_stock_data
from app.services.fundamental_analyzer import analyze_fundamentals
```

### Data Flow

```
User Form Input
    ↓
[/run-analysis Route]
    ↓
fetch_stock_data(ticker) → raw_data (dict)
    ↓
normalize_stock_data(raw_data) → snapshot (DataSnapshot)
    ↓
analyze_fundamentals(snapshot, weights) → results (dict)
    ↓
JSON Response to Frontend
```

## Frontend Integration

The existing JavaScript in `index.html` handles the response:

```javascript
fetch('/run-analysis', {
    method: 'POST',
    body: formData
})
.then(response => response.json())
.then(data => {
    // Display results
    document.getElementById('results').innerHTML = 
        '<pre>' + JSON.stringify(data, null, 2) + '</pre>';
})
```

**Current Behavior:**
- Displays raw JSON in formatted pre block
- Shows all metric results, explanations, summary

**Future Enhancement:**
- Render results in formatted HTML cards
- Display trend indicators visually
- Show metric charts/graphs
- Format currency values

## Analysis Type Handling

### Current Implementation
Only processes `'fundamental'` analysis:

```python
if 'fundamental' in analysis_types:
    # Run fundamental analysis pipeline
    ...
else:
    logger.warning("No analysis types selected")
    response_data['message'] = 'No analysis types selected'
```

### Future Expansion
Placeholder for other analysis types:

```python
if 'fundamental' in analysis_types:
    # Fundamental analysis
    response_data['fundamental_analysis'] = {...}

if 'technical' in analysis_types:
    # Technical analysis (future build)
    response_data['technical_analysis'] = {...}

if 'industry' in analysis_types:
    # Industry comparison (future build)
    response_data['industry_analysis'] = {...}
```

## Weight Mapping Logic

Maps HTML form fields to service parameters:

```python
weight_mapping = {
    'pe_ratio': 'pe_ratio',        # Future metric
    'roe': 'roe',                  # Active (ROE)
    'debt_equity': 'debt_equity',  # Active (D/E)
    'rsi': 'rsi',                  # Future (technical)
    'moving_average': 'moving_average'  # Future (technical)
}
```

**Currently Active:**
- `roe` → Return on Equity
- `revenue_growth` → Revenue Growth (added separately)
- `debt_equity` → Debt-to-Equity Ratio

**Future Metrics:**
- `pe_ratio` → Price-to-Earnings
- `rsi` → Relative Strength Index (technical)
- `moving_average` → Moving Average (technical)

## Performance Considerations

### Current Approach
- Synchronous processing (waits for each step)
- No caching (fetches fresh data each time)
- Single-threaded execution

### Timing Expectations
- Data fetch: 2-5 seconds
- Normalization: < 0.1 seconds
- Analysis: < 0.1 seconds
- **Total: ~2-5 seconds per request**

### Future Optimizations
1. **Caching**: Cache snapshots for 15-30 minutes
2. **Async Processing**: Use Celery for background jobs
3. **Rate Limiting**: Prevent API abuse
4. **Database**: Store analysis history
5. **Batch Processing**: Analyze multiple stocks at once

## Testing Recommendations

### Manual Testing

**Test 1: Valid Indian Stock**
```bash
# Form submission
Ticker: RELIANCE.NS
Analysis: fundamental (checked)
Weights: roe=80, revenue_growth=70, debt_equity=60

# Expected: 200 OK with full analysis results
```

**Test 2: Invalid Ticker**
```bash
# Form submission
Ticker: INVALID123
Analysis: fundamental (checked)

# Expected: 404 with error message
```

**Test 3: Empty Ticker**
```bash
# Form submission
Ticker: (empty)
Analysis: fundamental (checked)

# Expected: 400 Bad Request
```

**Test 4: No Analysis Type**
```bash
# Form submission
Ticker: TCS.NS
Analysis: (none checked)

# Expected: 200 OK with warning message
```

**Test 5: Zero Weights**
```bash
# Form submission
Ticker: INFY.NS
Analysis: fundamental (checked)
Weights: all set to 0

# Expected: 200 OK but no metrics calculated
```

### Integration Testing

```python
def test_run_analysis_valid_ticker():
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
        assert data['status'] == 'success'
        assert 'fundamental_analysis' in data
```

## Security Considerations

### Current Implementation
- Input validation (ticker not empty)
- Error message sanitization (no stack traces to user)
- Upper case normalization (prevents case tricks)

### Future Enhancements
1. **Rate Limiting**: Prevent API abuse
2. **Input Sanitization**: Prevent injection attacks
3. **CSRF Protection**: Flask-WTF tokens
4. **Authentication**: User login for premium features
5. **API Keys**: Secure access to services

## Debugging Tips

### Enable Debug Logging
```python
logging.basicConfig(level=logging.DEBUG)
```

### Check Logs
Look for these patterns:
- `Stock Analysis Request` - Request started
- `[1/3] Fetching...` - Data fetch phase
- `[2/3] Normalizing...` - Normalization phase
- `[3/3] Running fundamental...` - Analysis phase
- `Analysis completed successfully` - Success
- `Error during analysis` - Failure

### Common Issues

**Issue 1: "Unable to fetch data"**
- Check ticker symbol (must end with .NS for NSE)
- Verify internet connection
- Check Yahoo Finance availability

**Issue 2: "Data normalization failed"**
- Check raw_data structure
- Verify financial statements exist
- Review normalization logs

**Issue 3: "Fundamental analysis failed"**
- Check snapshot validity
- Verify metric weights are numeric
- Review analyzer logs

## Example Request/Response

### Request
```http
POST /run-analysis HTTP/1.1
Content-Type: application/x-www-form-urlencoded

stock_ticker=RELIANCE.NS&
analysis_types=fundamental&
weight_roe=80&
weight_revenue_growth=70&
weight_debt_equity=60
```

### Response
```json
{
  "status": "success",
  "ticker": "RELIANCE.NS",
  "analysis_timestamp": "2026-01-15T10:30:45.123456Z",
  "fundamental_analysis": {
    "metric_results": [
      {
        "metric_name": "Return on Equity (ROE)",
        "computed_value": 18.5,
        "unit": "%",
        "trend_direction": "improving",
        "trend_explanation": "ROE improved from 16.2% to 18.5%",
        "weight_applied": 80.0,
        "confidence_level": "high",
        "explanation": "ROE of 18.5% is considered excellent. The company generates strong returns on shareholder investments. This was calculated using Net Income of ₹52.3B divided by Shareholders' Equity of ₹282.7B. The positive trend suggests improving efficiency in using shareholder capital.",
        "data_used": {
          "net_income": 52300000000,
          "shareholders_equity": 282700000000,
          "periods_analyzed": 4
        }
      }
    ],
    "summary": {
      "overall_fundamental_quality": "Reliance Industries Limited demonstrates improving fundamental characteristics based on available metrics.",
      "key_strengths": [
        "Return on Equity (ROE) showing positive trend",
        "Strong return on equity indicating efficient capital use"
      ],
      "key_risks": [],
      "data_availability": {
        "metrics_analyzed": 3,
        "metrics_unavailable": 0,
        "note": "All requested metrics were successfully calculated."
      }
    }
  }
}
```

---

**Build:** 4  
**Component:** Route Integration (Fundamental Analysis)  
**Created:** 15 January 2026  
**Dependencies:** DataFetcher, DataNormalizer, FundamentalAnalyzer
