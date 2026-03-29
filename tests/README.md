# Running EquityLab Integration Tests

## Prerequisites

1. **Flask server must be running:**
   ```bash
   cd /Users/Shiva_1/Desktop/EquityLab
   python3 run.py
   ```
   
   Verify server is running at: http://127.0.0.1:5000

2. **Required Python packages:**
   ```bash
   pip3 install requests
   ```

## Running the Test Suite

### Option 1: Full Test Suite

In a **separate terminal** (while server is running):

```bash
cd /Users/Shiva_1/Desktop/EquityLab
python3 tests/test_run_analysis.py
```

This will:
- Run all 7 test cases
- Print results to console
- Save detailed report to `logs/tests/integration_test_report.md`
- Exit with code 0 (pass) or 1 (fail)

### Option 2: Individual Test Scenarios

You can also test manually using curl or browser:

**Test 1: Fundamental Only**
```bash
curl -X POST http://127.0.0.1:5000/run-analysis \
  -d "stock_ticker=RELIANCE.NS" \
  -d "analysis_types=fundamental" \
  -d "weight_roe=80"
```

**Test 2: Technical Only**
```bash
curl -X POST http://127.0.0.1:5000/run-analysis \
  -d "stock_ticker=RELIANCE.NS" \
  -d "analysis_types=technical" \
  -d "weight_rsi=70"
```

**Test 3: Combined Analysis**
```bash
curl -X POST http://127.0.0.1:5000/run-analysis \
  -d "stock_ticker=RELIANCE.NS" \
  -d "analysis_types=fundamental" \
  -d "analysis_types=technical" \
  -d "weight_roe=80" \
  -d "weight_rsi=70"
```

## Test Cases Covered

| # | Test Case | What It Validates |
|---|-----------|-------------------|
| 1 | Fundamental Only | Response contains only fundamental data, no technical/alignment |
| 2 | Technical Only | Response contains only technical data, no fundamental/alignment |
| 3 | Combined Analysis | Response contains all sections including signal_alignment |
| 4 | Invalid Ticker | Returns 404 with user-friendly error message |
| 5 | Insufficient Data | Graceful handling of edge cases (recent IPO) |
| 6 | Signal Structure | Validates alignment_classification and signal lists |
| 7 | JSON Schema | Validates response structure matches frontend expectations |

## Expected Results

When all tests pass, you'll see output like:

```
============================================================
Test Summary: 35/35 passed (100.0%)
============================================================

✓ Test report saved to: logs/tests/integration_test_report.md
```

## Troubleshooting

### Connection Refused Error
```
ConnectionError: [Errno 61] Connection refused
```
**Solution:** Start the Flask server first (`python3 run.py`)

### Import Error: requests module not found
```
ModuleNotFoundError: No module named 'requests'
```
**Solution:** Install requests (`pip3 install requests`)

### Tests Fail with Valid Server
- Check server logs for errors
- Verify stock ticker is valid (use .NS suffix for NSE)
- Ensure internet connection (Yahoo Finance API required)
- Check logs in `logs/tests/integration_test_report.md`

## Test Output Files

After running tests:
- **Console Output:** Pass/fail status for each test
- **Test Report:** `logs/tests/integration_test_report.md`
  - Detailed summary
  - List of failures (if any)
  - Test coverage matrix
  - Recommendations

## Manual Verification

For signal alignment specifically:

1. Run both analyses in browser: http://127.0.0.1:5000
2. Select "Fundamental Analysis" AND "Technical Analysis"
3. Enter ticker: RELIANCE.NS
4. Check response includes "Analyst Judgement: Signal Alignment" section
5. Verify classification badge appears (aligned_bullish, conflicted, etc.)
6. Confirm dominant/conflicting signals lists are present

## CI/CD Integration

To integrate with continuous integration:

```bash
#!/bin/bash
# Start server in background
python3 run.py &
SERVER_PID=$!

# Wait for server to start
sleep 5

# Run tests
python3 tests/test_run_analysis.py
TEST_RESULT=$?

# Kill server
kill $SERVER_PID

# Exit with test result
exit $TEST_RESULT
```

---

## UI/UX Testing (NEW)

**See full documentation:** [UI_UX_TESTING_GUIDE.md](UI_UX_TESTING_GUIDE.md)

### Quick Start

**1. Install test dependencies:**
```bash
pip3 install -r tests/test_requirements.txt
```

**2. Run automated UI/UX tests:**
```bash
# Ensure Flask server is running first
python3 tests/test_ui_ux.py
```

**3. Run manual testing checklist:**
```bash
python3 tests/test_ui_ux_manual.py
```

### What's Tested

- ✅ **Onboarding & User Guidance** (13 tests)
  - First-time user modal, help icons, keyboard shortcuts
  
- ✅ **Form Validation & Input** (15 tests)
  - Real-time validation, autocomplete, recent searches
  
- ✅ **Interactivity** (12 tests)
  - Tooltips, copy-to-clipboard, collapsible sections
  
- ✅ **Accessibility** (16 tests)
  - ARIA labels, keyboard navigation, screen readers, WCAG 2.1
  
- ✅ **Mobile Responsiveness** (14 tests)
  - Touch controls, swipe gestures, responsive layout
  
- ✅ **Progressive Disclosure** (13 tests)
  - Quick summaries, collapsible content, information hierarchy

**Total: 96 comprehensive UI/UX tests**

---

**Note:** Tests require real API calls to Yahoo Finance, so results may vary based on:
- Internet connectivity
- API availability
- Stock data freshness
- Market hours

For offline testing, consider mocking the data_fetcher service.

