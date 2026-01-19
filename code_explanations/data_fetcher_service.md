# Data Fetcher Service Explanation

## Overview
The Data Fetcher Service is a pure data ingestion layer for EquityLab that retrieves raw stock data for Indian equities using Yahoo Finance (yfinance). It performs no calculations or analysis - only data retrieval.

## File Location
`/app/services/data_fetcher.py`

## Purpose
Provide a clean, reusable interface for fetching:
1. Historical price data (5 years, daily)
2. Basic company information
3. Financial statements (income statement, balance sheet, cash flow)

## Design Philosophy

**Pure Data Layer:**
- No calculations or analysis
- No data transformations beyond what yfinance provides
- Returns raw data in standard formats (dictionaries, pandas DataFrames)
- All business logic happens elsewhere

**Clean Architecture:**
- Single responsibility: data retrieval only
- Clear separation from analysis layer
- Reusable across the application
- Well-documented and testable

## Core Components

### 1. DataFetcher Class

**Main service class with methods for data retrieval.**

#### Constructor: `__init__()`
```python
def __init__(self):
    logger.info("DataFetcher service initialized")
```
- Simple initialization
- Logs service startup

#### Main Method: `fetch_stock_data(ticker: str)`

**Purpose:** Fetch all data for a given ticker in one call.

**Parameters:**
- `ticker` (str): Stock ticker symbol (e.g., 'RELIANCE.NS', 'TCS.NS')

**Returns:** Dictionary with structure:
```python
{
    'ticker': str,              # The ticker symbol
    'company_info': dict,       # Company details
    'historical_data': DataFrame, # Price history (5 years)
    'income_statement': DataFrame, # Income statement
    'balance_sheet': DataFrame,  # Balance sheet
    'cash_flow': DataFrame,     # Cash flow statement
    'status': str,              # 'success' or 'error'
    'message': str              # Status message
}
```

**Error Handling:**
- Gracefully handles invalid tickers
- Returns error status instead of crashing
- Logs all errors and warnings
- Returns None for unavailable data sections

**Logging:**
- Logs fetch start
- Logs each data component retrieved
- Logs success/failure
- Uses Python's logging module

### 2. Private Helper Methods

#### `_fetch_company_info(stock, ticker)`

**Retrieves basic company information.**

**Data Extracted:**
- Company name (long and short)
- Sector
- Industry
- Market capitalization
- Currency
- Exchange
- Website
- Business description

**Returns:** Dictionary or None if unavailable

**Example Output:**
```python
{
    'name': 'Reliance Industries Limited',
    'sector': 'Energy',
    'industry': 'Oil & Gas Refining & Marketing',
    'market_cap': 1500000000000,
    'currency': 'INR',
    'exchange': 'NSE',
    'website': 'http://www.ril.com',
    'description': 'Reliance Industries Limited...'
}
```

#### `_fetch_historical_data(stock, ticker)`

**Retrieves historical price data for the last 5 years.**

**Date Range Calculation:**
```python
end_date = datetime.now()
start_date = end_date - timedelta(days=5*365)
```

**Data Retrieved:**
- Open, High, Low, Close prices
- Volume
- Dividends
- Stock splits
- Daily interval
- 5-year timeframe

**Returns:** pandas DataFrame or None

**DataFrame Structure:**
```
Date (index) | Open | High | Low | Close | Volume | Dividends | Stock Splits
```

**Logging:**
- Logs number of days retrieved
- Warns if no data available

#### `_fetch_income_statement(stock, ticker)`

**Retrieves income statement data.**

**Data Source:** `stock.financials` from yfinance

**Typical Rows (varies by company):**
- Total Revenue
- Cost of Revenue
- Gross Profit
- Operating Expense
- Operating Income
- Net Income
- EBITDA
- And more...

**Returns:** pandas DataFrame or None

**DataFrame Structure:**
- Rows: Financial metrics
- Columns: Reporting periods (quarters/years)
- Values: Numeric amounts in company currency

#### `_fetch_balance_sheet(stock, ticker)`

**Retrieves balance sheet data.**

**Data Source:** `stock.balance_sheet` from yfinance

**Typical Rows:**
- Total Assets
- Current Assets
- Total Liabilities
- Current Liabilities
- Stockholders Equity
- Cash and equivalents
- And more...

**Returns:** pandas DataFrame or None

#### `_fetch_cash_flow(stock, ticker)`

**Retrieves cash flow statement data.**

**Data Source:** `stock.cashflow` from yfinance

**Typical Rows:**
- Operating Cash Flow
- Investing Cash Flow
- Financing Cash Flow
- Free Cash Flow
- Capital Expenditures
- And more...

**Returns:** pandas DataFrame or None

### 3. Convenience Function

#### `fetch_stock_data(ticker: str)`

**Module-level function for quick access without instantiating the class.**

```python
result = fetch_stock_data("RELIANCE.NS")
```

Internally creates a DataFetcher instance and calls `fetch_stock_data()`.

## Usage Examples

### Example 1: Basic Usage
```python
from app.services.data_fetcher import fetch_stock_data

# Fetch data for Reliance
result = fetch_stock_data("RELIANCE.NS")

if result['status'] == 'success':
    print(f"Company: {result['company_info']['name']}")
    print(f"Historical records: {len(result['historical_data'])}")
else:
    print(f"Error: {result['message']}")
```

### Example 2: Using the Class
```python
from app.services.data_fetcher import DataFetcher

fetcher = DataFetcher()
result = fetcher.fetch_stock_data("TCS.NS")

# Access historical data
if result['historical_data'] is not None:
    latest_close = result['historical_data']['Close'].iloc[-1]
    print(f"Latest closing price: {latest_close}")
```

### Example 3: Accessing Financial Statements
```python
result = fetch_stock_data("INFY.NS")

# Income statement
if result['income_statement'] is not None:
    print("Income Statement:")
    print(result['income_statement'])

# Balance sheet
if result['balance_sheet'] is not None:
    print("\nBalance Sheet:")
    print(result['balance_sheet'])

# Cash flow
if result['cash_flow'] is not None:
    print("\nCash Flow:")
    print(result['cash_flow'])
```

### Example 4: Error Handling
```python
result = fetch_stock_data("INVALID.NS")

if result['status'] == 'error':
    print(f"Failed to fetch data: {result['message']}")
    # All data fields will be None
    assert result['historical_data'] is None
```

## Logging System

### Configuration
Uses Python's standard logging module.

### Log Levels Used:
- **INFO**: Normal operations (fetch start, success)
- **WARNING**: Missing data, partial failures
- **ERROR**: Complete failures, exceptions

### Log Messages:
```
INFO - DataFetcher service initialized
INFO - Starting data fetch for ticker: RELIANCE.NS
INFO - Fetching company information for RELIANCE.NS
INFO - Successfully fetched company info for RELIANCE.NS
INFO - Fetching historical price data for RELIANCE.NS
INFO - Successfully fetched 1258 days of historical data for RELIANCE.NS
INFO - Fetching financial statements for RELIANCE.NS
INFO - Successfully fetched income statement for RELIANCE.NS
INFO - Successfully fetched balance sheet for RELIANCE.NS
INFO - Successfully fetched cash flow statement for RELIANCE.NS
INFO - Successfully fetched all data for RELIANCE.NS
```

### Example Setup in Application:
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```

## Dependencies

### Required Packages:
```
yfinance>=0.2.0    # Yahoo Finance API wrapper
pandas>=1.3.0      # Data manipulation
```

### Installation:
```bash
pip install yfinance pandas
```

## Indian Stock Ticker Format

**NSE (National Stock Exchange):**
- Format: `SYMBOL.NS`
- Examples: RELIANCE.NS, TCS.NS, INFY.NS, HDFC.NS

**BSE (Bombay Stock Exchange):**
- Format: `SYMBOL.BO`
- Examples: RELIANCE.BO, TCS.BO, INFY.BO

**Recommendation:** Use .NS (NSE) for consistency as it's more liquid.

## Error Handling Strategy

### Graceful Degradation:
- Service doesn't crash on errors
- Returns structured error responses
- Individual data sections can fail independently
- Main result always returned with status

### Validation:
- Checks if DataFrames are empty
- Verifies data availability before processing
- Logs warnings for missing data

### Exception Handling:
```python
try:
    # Fetch operation
except Exception as e:
    logger.error(f"Error: {str(e)}")
    return None
```

## Data Return Types

### Company Info: `Dict[str, Any]`
Python dictionary with string keys and mixed-type values.

### Historical Data: `pd.DataFrame`
Pandas DataFrame with DatetimeIndex and numeric columns.

### Financial Statements: `pd.DataFrame`
Pandas DataFrames with metric names as index and dates as columns.

## Testing

### Manual Test (Included in File):
```bash
cd /Users/Shiva_1/Desktop/EquityLab
python -m app.services.data_fetcher
```

**Expected Output:**
```
Testing DataFetcher with RELIANCE.NS...
INFO - Starting data fetch for ticker: RELIANCE.NS
...
Status: success
Message: Successfully fetched data for RELIANCE.NS

Company: Reliance Industries Limited
Sector: Energy
Industry: Oil & Gas Refining & Marketing

Historical Data: 1258 records
Date range: 2021-01-14 to 2026-01-14
```

### Test Different Tickers:
```python
# Valid Indian stocks
result1 = fetch_stock_data("TCS.NS")
result2 = fetch_stock_data("INFY.NS")
result3 = fetch_stock_data("HDFC.NS")

# Invalid ticker
result4 = fetch_stock_data("INVALID.NS")
assert result4['status'] == 'error'
```

## Performance Considerations

### Network Dependent:
- Fetching is I/O bound (network requests)
- Speed depends on Yahoo Finance API response time
- Typically 2-5 seconds per ticker

### Data Volume:
- 5 years daily data ≈ 1,200-1,300 rows
- Financial statements: Usually 4-8 periods
- Reasonable memory usage (< 10MB per ticker)

### Caching:
- Not implemented in this version
- Consider adding caching layer for production
- yfinance has some built-in caching

## Integration with EquityLab

### Current Use:
This service will be called from:
1. Flask routes (when user submits analysis request)
2. Analysis services (to get data for calculations)
3. Batch processing jobs (future)

### Future Enhancements:
- Add caching mechanism
- Support for multiple tickers at once
- Real-time price updates
- Additional data sources
- Retry logic for failed requests
- Rate limiting compliance

## Limitations

### Yahoo Finance Limitations:
- Data accuracy depends on Yahoo Finance
- Some Indian stocks may have incomplete data
- Financial statements may not be available for all companies
- Historical data limited to what Yahoo provides

### Not Included:
- No data validation or cleaning
- No duplicate removal
- No missing data interpolation
- No currency conversion
- No data normalization

**Philosophy:** Keep this layer pure and simple. Handle all data processing in separate analysis services.

## Best Practices Applied

1. **Single Responsibility:** Only fetches data, nothing else
2. **Clear Logging:** Every operation logged
3. **Error Handling:** Graceful failures, no crashes
4. **Type Hints:** Clear function signatures
5. **Documentation:** Comprehensive docstrings
6. **Separation of Concerns:** Private methods for each data type
7. **Testability:** Easy to test with mock data
8. **Reusability:** Can be imported anywhere in the app

---

This service provides a solid foundation for EquityLab's data needs, keeping data retrieval cleanly separated from business logic and analysis.
