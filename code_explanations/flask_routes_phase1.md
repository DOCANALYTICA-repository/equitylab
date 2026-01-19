# Flask Routes - Phase 1 Explanation

## Overview
This implementation adds core routing functionality to EquityLab, enabling users to submit stock analysis requests through a web interface. No actual analysis logic is implemented yet - this phase focuses on data collection and validation.

## Routes Implemented

### 1. Homepage Route (`/`)
**Method:** GET  
**Function:** `index()`

**Purpose:**
- Renders the main application interface
- Displays the stock analysis form to users

**Implementation:**
```python
@app.route('/')
def index():
    return render_template('index.html')
```

**Behavior:**
- Serves the `index.html` template containing the analysis form
- No authentication required (public access)

---

### 2. Analysis Route (`/run-analysis`)
**Method:** POST  
**Function:** `run_analysis()`

**Purpose:**
- Receives and processes stock analysis form submissions
- Extracts user inputs including ticker, analysis types, metrics, and weights
- Logs all received data for debugging and development
- Returns a JSON response confirming receipt

**Form Data Extraction:**

1. **Stock Ticker** (`stock_ticker`)
   - Single text input
   - Automatically converted to uppercase
   - Example: "reliance" → "RELIANCE"

2. **Analysis Types** (`analysis_types`)
   - Multiple checkbox selection
   - Options: fundamental, technical, industry
   - Returns as list: `['fundamental', 'technical']`

3. **Selected Metrics** (`metrics`)
   - Multiple checkbox selection
   - Options: pe_ratio, roe, debt_equity, rsi, moving_avg
   - Returns as list: `['pe_ratio', 'roe', 'rsi']`

4. **Metric Weights** (`weight_{metric_name}`)
   - Number input for each metric (0-10, step 0.1)
   - Parsed into dictionary with error handling
   - Example: `{'pe_ratio': 1.5, 'roe': 2.0, 'rsi': 1.0}`

**Response Format:**
```json
{
    "status": "success",
    "message": "Analysis request received",
    "data": {
        "stock_ticker": "RELIANCE",
        "analysis_types": ["fundamental", "technical"],
        "selected_metrics": ["pe_ratio", "roe"],
        "metric_weights": {"pe_ratio": 1.5, "roe": 2.0}
    }
}
```

---

## Template: index.html

### Features

**1. Form Structure:**
- Clean, professional UI with gradient background
- Responsive design (works on mobile and desktop)
- Organized sections for different input types

**2. Input Fields:**

- **Stock Ticker Input:**
  - Text input with placeholder examples
  - Required field validation
  - Auto-converts to uppercase on backend

- **Analysis Types (Checkboxes):**
  - Fundamental Analysis
  - Technical Analysis
  - Industry Comparison
  - All checked by default

- **Metrics with Weights:**
  - Each metric has:
    - Checkbox for selection
    - Number input for weight (0-10, default 1.0)
  - Metrics included:
    - P/E Ratio
    - ROE (Return on Equity)
    - Debt-to-Equity Ratio
    - RSI (Relative Strength Index)
    - Moving Average

**3. AJAX Submission:**
- Form submits via JavaScript fetch API
- Prevents page reload for better UX
- Displays JSON response in formatted view
- Smooth scroll to results
- Error handling for network issues

**4. Styling:**
- Modern gradient design (purple theme)
- Hover effects on buttons
- Focus states for inputs
- Responsive layout
- Professional typography

---

## Logging

### Implementation
```python
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
```

### Console Output Format
```
============================================================
Stock Analysis Request Received
============================================================
Stock Ticker: RELIANCE
Analysis Types: fundamental, technical, industry
Selected Metrics: pe_ratio, roe, debt_equity, rsi, moving_avg
Metric Weights: {'pe_ratio': 1.5, 'roe': 2.0, 'debt_equity': 1.0, 'rsi': 1.0, 'moving_avg': 1.0}
============================================================
```

**Purpose:**
- Development debugging
- Request tracking
- Data validation verification
- Future audit trail foundation

---

## Best Practices Applied

1. **Clean Code Structure:**
   - Separate concerns (routing, templating, logic)
   - Descriptive function and variable names
   - Comprehensive docstrings

2. **Error Handling:**
   - Try-except for weight parsing
   - Default values for missing data
   - Form validation on frontend

3. **User Experience:**
   - Immediate visual feedback
   - No page reloads (AJAX)
   - Clear, intuitive interface
   - Responsive design

4. **Scalability:**
   - Easy to add new metrics
   - Modular form structure
   - JSON API ready for frontend framework integration

---

## Next Steps (Not Implemented)

This phase intentionally excludes:
- ❌ Actual financial data fetching
- ❌ Analysis calculations
- ❌ Database storage
- ❌ User authentication
- ❌ Result visualization

These will be added in future phases as the application develops.

---

## Testing the Implementation

**To test:**
1. Run the Flask app: `python run.py`
2. Open browser: `http://127.0.0.1:5000/`
3. Fill in the form:
   - Enter a stock ticker (e.g., "RELIANCE")
   - Select analysis types
   - Choose metrics and adjust weights
4. Click "Run Analysis"
5. View the JSON response on the page
6. Check terminal for logged output

**Expected Behavior:**
- Form submits without page reload
- Response appears below form
- Terminal shows formatted log output
- All form data correctly captured and returned
