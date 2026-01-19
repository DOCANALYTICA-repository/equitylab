# Data Normalizer & Snapshot Service Explanation

## Overview
The Data Normalizer Service transforms raw stock data from the DataFetcher into clean, standardized snapshots ready for analysis. It serves as the "source of truth" layer, ensuring all downstream analysis works with consistent, predictable data structures.

## File Location
`/app/services/data_normalizer.py`

## Purpose
1. **Normalize** raw data from Yahoo Finance into standard formats
2. **Create snapshots** representing a point-in-time view of stock data
3. **Ensure consistency** for reliable analysis and explainability

## Design Philosophy

**Source of Truth Layer:**
- All analysis depends on normalized data
- Enables explainability by providing clean, traceable data
- Deterministic behavior (same input = same output)
- No analysis or scoring logic

**Clean Architecture:**
- Single responsibility: data normalization only
- Clear separation from fetching and analysis
- Immutable snapshots
- Comprehensive logging

## Core Components

### 1. DataSnapshot Class

**Immutable snapshot of normalized stock data.**

#### Attributes:
```python
ticker: str                           # Stock ticker symbol
fetch_timestamp: datetime             # When data was fetched
price_data: Optional[pd.DataFrame]    # Normalized price history
income_statement: Optional[pd.DataFrame]  # Normalized income statement
balance_sheet: Optional[pd.DataFrame]     # Normalized balance sheet
cash_flow: Optional[pd.DataFrame]         # Normalized cash flow
metadata: Dict[str, Any]              # Additional metadata
```

#### Purpose:
- Encapsulates all normalized data for a stock
- Immutable (created once, not modified)
- Represents complete state at fetch time
- Used as input for all analysis services

#### Methods:

**`to_dict()`**
Converts snapshot to dictionary representation for serialization.

```python
snapshot_dict = snapshot.to_dict()
# Returns:
{
    'ticker': 'RELIANCE.NS',
    'fetch_timestamp': '2026-01-15T10:30:00',
    'has_price_data': True,
    'has_income_statement': True,
    'has_balance_sheet': True,
    'has_cash_flow': True,
    'metadata': {...}
}
```

**`__repr__()`**
String representation for debugging.

```python
print(snapshot)
# Output: DataSnapshot(ticker=RELIANCE.NS, timestamp=2026-01-15 10:30:00)
```

### 2. DataNormalizer Class

**Service class for normalizing raw stock data.**

#### Main Method: `normalize(raw_data: Dict[str, Any])`

**Purpose:** Transform raw DataFetcher output into normalized DataSnapshot.

**Input:** Raw data dictionary from DataFetcher:
```python
{
    'ticker': 'RELIANCE.NS',
    'company_info': {...},
    'historical_data': DataFrame,
    'income_statement': DataFrame,
    'balance_sheet': DataFrame,
    'cash_flow': DataFrame,
    'status': 'success',
    'message': '...'
}
```

**Output:** DataSnapshot object with normalized data

**Process:**
1. Validates input data
2. Normalizes price data
3. Normalizes each financial statement
4. Extracts metadata
5. Creates immutable snapshot
6. Logs each step

**Error Handling:**
- Raises ValueError for invalid input
- Returns None for individual missing components
- Logs warnings for partial data
- Never crashes the application

### 3. Normalization Methods

#### `_normalize_price_data(raw_price_data)`

**Normalizes historical price data.**

**Steps:**
1. **Ensure datetime index**
   - Converts index to pandas DatetimeIndex
   - Handles various date formats

2. **Standardize column names**
   - Converts to lowercase: Open → open, Close → close
   - Consistent naming across all stocks

3. **Sort chronologically**
   - Oldest date first, newest last
   - Ensures temporal ordering

4. **Ensure numeric types**
   - Converts columns: open, high, low, close, volume
   - Uses `pd.to_numeric()` with error coercion
   - Invalid values become NaN

**Input Example:**
```
Date (index) | Open    | High    | Low     | Close   | Volume
2024-01-01   | 2500.50 | 2550.00 | 2480.00 | 2530.00 | 1500000
```

**Output Example:**
```
Date (index) | open    | high    | low     | close   | volume
2024-01-01   | 2500.50 | 2550.00 | 2480.00 | 2530.00 | 1500000
```

**Logging:**
```
INFO - Normalized 1258 price records from 2021-01-15 to 2026-01-15
```

#### `_normalize_financial_statement(raw_statement, statement_type)`

**Normalizes financial statement data.**

**Steps:**
1. **Column datetime conversion**
   - Converts column headers to datetime
   - Handles various date formats from yfinance

2. **Chronological sorting**
   - Sorts columns by date (oldest to newest)
   - Ensures temporal consistency

3. **Ensure numeric types**
   - Converts all values to numeric
   - Coerces errors to NaN
   - Preserves original metric names

4. **Explicit missing value handling**
   - Keeps NaN values (no imputation)
   - Logs count of missing values
   - Transparent data quality

**Format:**
```
Metric (index)         | 2023-03-31   | 2023-06-30   | 2023-09-30
Total Revenue          | 150000000000 | 155000000000 | 160000000000
Gross Profit           | 45000000000  | 47000000000  | NaN
Net Income             | 20000000000  | 21000000000  | 22000000000
```

**Statement Types:**
- `income_statement`: Revenue, profits, expenses
- `balance_sheet`: Assets, liabilities, equity
- `cash_flow`: Operating, investing, financing cash flows

**Logging:**
```
INFO - Normalized income_statement: 35 metrics across 4 periods
INFO - income_statement has 12 missing values (kept as NaN)
```

#### `_extract_metadata(raw_data)`

**Extracts metadata from raw data.**

**Metadata Extracted:**
```python
{
    'company_name': 'Reliance Industries Limited',
    'sector': 'Energy',
    'industry': 'Oil & Gas Refining & Marketing',
    'currency': 'INR',
    'exchange': 'NSE',
    'market_cap': 1500000000000,
    'fetch_status': 'success',
    'fetch_message': 'Successfully fetched data'
}
```

**Purpose:**
- Provides context for analysis
- Enables currency-aware calculations
- Supports sector/industry comparisons
- Tracks data quality

### 4. Convenience Function

#### `normalize_stock_data(raw_data)`

**Module-level function for quick normalization.**

```python
from app.services.data_normalizer import normalize_stock_data

snapshot = normalize_stock_data(raw_data)
```

Internally creates DataNormalizer instance and calls `normalize()`.

## Usage Examples

### Example 1: Full Pipeline
```python
from app.services.data_fetcher import fetch_stock_data
from app.services.data_normalizer import normalize_stock_data

# Fetch raw data
raw_data = fetch_stock_data("RELIANCE.NS")

# Normalize it
snapshot = normalize_stock_data(raw_data)

# Use the snapshot
print(f"Ticker: {snapshot.ticker}")
print(f"Fetched at: {snapshot.fetch_timestamp}")
print(f"Company: {snapshot.metadata['company_name']}")
print(f"Price records: {len(snapshot.price_data)}")
```

### Example 2: Accessing Normalized Data
```python
# Price data
if snapshot.price_data is not None:
    latest_price = snapshot.price_data['close'].iloc[-1]
    price_range = snapshot.price_data['close'].describe()
    print(f"Latest close: {latest_price}")
    print(f"Price stats:\n{price_range}")

# Financial data
if snapshot.income_statement is not None:
    # Get latest revenue
    revenue_row = snapshot.income_statement.loc['Total Revenue']
    latest_revenue = revenue_row.iloc[-1]
    print(f"Latest revenue: {latest_revenue}")
```

### Example 3: Using the Class Directly
```python
from app.services.data_normalizer import DataNormalizer

normalizer = DataNormalizer()

# Normalize multiple stocks
tickers = ['RELIANCE.NS', 'TCS.NS', 'INFY.NS']
snapshots = []

for ticker in tickers:
    raw_data = fetch_stock_data(ticker)
    snapshot = normalizer.normalize(raw_data)
    snapshots.append(snapshot)

# Process snapshots
for snap in snapshots:
    print(f"{snap.ticker}: {snap.metadata['company_name']}")
```

### Example 4: Error Handling
```python
try:
    snapshot = normalize_stock_data(raw_data)
    
    if snapshot.price_data is None:
        print("Warning: No price data available")
    
    if snapshot.income_statement is None:
        print("Warning: No income statement available")
        
except ValueError as e:
    print(f"Normalization failed: {str(e)}")
```

## Normalization Standards

### Price Data Standards:
- **Index**: DatetimeIndex, sorted ascending
- **Columns**: lowercase (open, high, low, close, volume)
- **Types**: Numeric (float64 for prices, int64 for volume)
- **Missing**: NaN for invalid/missing values

### Financial Statement Standards:
- **Index**: Metric names (as provided by yfinance)
- **Columns**: DatetimeIndex (reporting periods), sorted ascending
- **Types**: Numeric (float64)
- **Missing**: NaN (kept explicit, not imputed)
- **Format**: Wide format (metrics as rows, dates as columns)

### Metadata Standards:
- **company_name**: String
- **sector**: String
- **industry**: String
- **currency**: String (3-letter code)
- **exchange**: String
- **market_cap**: Numeric or None
- **fetch_status**: 'success' or 'error'
- **fetch_message**: String

## Logging System

### Log Levels:
- **INFO**: Normal operations, successful normalization
- **WARNING**: Missing data, partial failures
- **ERROR**: Normalization failures

### Log Messages:
```
INFO - DataNormalizer service initialized
INFO - Starting normalization for ticker: RELIANCE.NS
INFO - Normalizing price data for RELIANCE.NS
INFO - Normalized 1258 price records from 2021-01-15 to 2026-01-15
INFO - Normalizing income statement for RELIANCE.NS
INFO - Normalized income_statement: 35 metrics across 4 periods
INFO - income_statement has 12 missing values (kept as NaN)
INFO - Normalizing balance sheet for RELIANCE.NS
INFO - Normalized balance_sheet: 42 metrics across 4 periods
INFO - Normalizing cash flow for RELIANCE.NS
INFO - Normalized cash_flow: 28 metrics across 4 periods
INFO - Extracted metadata: Reliance Industries Limited (INR)
INFO - DataSnapshot created for RELIANCE.NS at 2026-01-15 10:30:00
INFO - Successfully normalized data for RELIANCE.NS
```

## Data Quality Handling

### Missing Data:
- **Strategy**: Keep as NaN (no imputation)
- **Rationale**: Explainability requires knowing what's missing
- **Logging**: Count and log missing values
- **Analysis**: Downstream services decide how to handle

### Invalid Data:
- **Numeric conversion**: Coerce errors to NaN
- **Date conversion**: Best-effort parsing, log failures
- **Column names**: Standardize to lowercase, log changes

### Partial Data:
- **Scenario**: Some financial statements missing
- **Handling**: Set to None in snapshot
- **Impact**: Analysis services check for None before using

## Deterministic Behavior

**Same Input → Same Output:**
- No random operations
- No time-dependent logic (except fetch_timestamp)
- Consistent sorting and ordering
- Predictable type conversions

**Benefits:**
- Reproducible analysis
- Easier debugging
- Reliable testing
- Explainable results

## Integration with EquityLab

### Data Flow:
```
DataFetcher → Raw Data → DataNormalizer → Snapshot → Analysis Services
```

### Current Use:
1. Fetch data with DataFetcher
2. Normalize with DataNormalizer
3. Pass snapshot to analysis services
4. Analysis services use clean, consistent data

### Future Use:
- Snapshot storage/caching
- Snapshot comparison (time series analysis)
- Batch normalization for multiple stocks
- Data quality reporting

## Performance Considerations

### Speed:
- Fast (mostly pandas operations)
- < 1 second for typical stock
- CPU-bound (no I/O)

### Memory:
- Copies DataFrames (doesn't modify originals)
- Reasonable memory usage (< 20MB per snapshot)
- Garbage collection handles cleanup

### Optimization:
- Could add in-place normalization option
- Could cache normalized data
- Could parallelize for batch operations

## Testing

### Manual Test:
```bash
python -m app.services.data_normalizer
```

Displays example integration code.

### Unit Test Ideas:
```python
# Test price data normalization
def test_price_normalization():
    raw_prices = create_test_dataframe()
    normalized = normalizer._normalize_price_data(raw_prices)
    assert isinstance(normalized.index, pd.DatetimeIndex)
    assert all(col.islower() for col in normalized.columns)

# Test metadata extraction
def test_metadata_extraction():
    raw_data = create_test_raw_data()
    metadata = normalizer._extract_metadata(raw_data)
    assert 'company_name' in metadata
    assert 'currency' in metadata
```

## Best Practices Applied

1. **Immutability**: DataSnapshot is immutable
2. **Single Responsibility**: Only normalizes data
3. **Clear Logging**: Every operation logged
4. **Type Hints**: Full type annotations
5. **Documentation**: Comprehensive docstrings
6. **Error Handling**: Graceful degradation
7. **Explicitness**: Missing values kept as NaN
8. **Determinism**: Predictable behavior
9. **Separation**: Independent from fetching and analysis

## Limitations

### Not Included:
- ❌ Data imputation (missing values kept as NaN)
- ❌ Outlier detection
- ❌ Data validation beyond basic checks
- ❌ Currency conversion
- ❌ Unit normalization
- ❌ Caching

**Philosophy:** Keep normalization simple and transparent. Complex operations belong in analysis services.

## Future Enhancements

**Potential additions:**
- Snapshot serialization (save/load)
- Data quality scoring
- Schema validation
- Custom normalization rules
- Versioning for snapshots
- Diff between snapshots

---

This service provides the critical "source of truth" layer for EquityLab, ensuring all analysis works with clean, consistent, and explainable data.
