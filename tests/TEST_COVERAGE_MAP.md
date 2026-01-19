# EquityLab Test Suite - Coverage Map

**Test Framework:** pytest  
**Created:** January 18, 2026  
**Purpose:** Comprehensive test coverage for all EquityLab components

---

## Phase 1: Test Coverage Strategy

### Major Feature Units

1. **Fundamental Analysis**
   - Service: `fundamental_analyzer.py`
   - Functions: `analyze()`, metric calculations (ROE, revenue growth, debt/equity)
   - Inputs: DataSnapshot, metric weights
   - Outputs: Dict with metric_results, summary, explanations
   - Failure modes: Missing data, invalid weights, calculation errors
   - Boundaries: Zero/negative values, extreme weights

2. **Technical Analysis**
   - Service: `technical_analyzer.py`
   - Functions: `analyze()`, RSI, moving averages, trend analysis
   - Inputs: DataSnapshot, metric weights
   - Outputs: Dict with metric_results, summary, regime assessment
   - Failure modes: Insufficient price data, missing timestamps
   - Boundaries: < 14 days data, flat prices, extreme volatility

3. **Signal Alignment**
   - Service: `signal_aligner.py`
   - Functions: `align_signals()`, stance determination, confidence evaluation
   - Inputs: Fundamental + technical analysis results + attributions
   - Outputs: Dict with stances, classification, dominant/conflicting signals
   - Failure modes: Missing required fields, empty results
   - Boundaries: Neutral stances, low confidence

4. **Industry Context**
   - Service: `industry_analyzer.py`
   - Functions: `analyze()`, industry snapshot, company context, inference prompts
   - Inputs: Ticker, DataSnapshot
   - Outputs: Dict with sector, snapshot, company_context, prompts
   - Failure modes: Unknown ticker, missing industry data
   - Boundaries: Unlisted companies

5. **Industry vs Company Attribution**
   - Service: `industry_company_attributor.py`
   - Functions: `classify_attribution()`, metric classification
   - Inputs: Fundamental results, industry context, DataSnapshot
   - Outputs: Dict with classified metrics (industry-aligned vs company-specific)
   - Failure modes: Mismatched metrics, missing industry ranges
   - Boundaries: Edge cases at industry boundaries

6. **Current Affairs Context**
   - Service: `current_affairs_context.py`
   - Functions: `get_current_affairs_context()`
   - Inputs: Ticker, sector
   - Outputs: Dict with company_events, sector_events, macro_events
   - Failure modes: No events found, API failures
   - Boundaries: Multiple concurrent events

7. **Insight Attribution**
   - Service: `insight_attributor.py`
   - Functions: Attribution for fundamental and technical metrics
   - Inputs: Metric results, domain (fundamental/technical)
   - Outputs: Dict with primary_drivers, secondary_contributors, drag_factors
   - Failure modes: Empty metric results
   - Boundaries: All neutral metrics

8. **GenAI Teaching Rewriter (Phase 5)**
   - Service: `teaching_rewriter.py`
   - Functions: `rewrite()`, `_validate_output()`
   - Inputs: Text, mode, enabled flag
   - Outputs: Rewritten or original text
   - Failure modes: API errors, guardrail violations
   - Boundaries: Empty text, prohibited phrases, predictions
   - **Critical:** Must test all guardrails

9. **Analyst Judgment Workspace (Sprint 3.0-3.2)**
   - Frontend: `index.html` render functions
   - Functions: `renderAnalystJudgmentWorkspace()`, drift check, assumptions, fragility
   - Inputs: Analysis data
   - Outputs: HTML with judgment framing, prompts, user input areas
   - Failure modes: Missing data sections
   - Boundaries: No analysis available

10. **User Flow & Cohesion (Phase 6)**
    - Frontend: `index.html` render functions
    - Functions: Journey indicator, section roles, transitions, system transparency
    - Inputs: Analysis data
    - Outputs: HTML with guidance elements
    - Failure modes: None (static presentation)
    - Boundaries: Partial analysis sections

11. **Context-Analysis Bridging (Sprint 4.4)**
    - Frontend: `index.html` bridge functions
    - Functions: `renderIndustryToFundamentalBridge()`, `renderCurrentAffairsToAnalysisBridge()`
    - Inputs: Context data + analysis data
    - Outputs: HTML with interrogative questions
    - Failure modes: Missing context or analysis
    - Boundaries: No matching characteristics

---

## Test Types by Component

### Backend Unit Tests (pytest)

**File:** `tests/test_services.py`

Tests:
- Fundamental analyzer with valid/invalid data
- Technical analyzer with sufficient/insufficient price data
- Signal aligner with various stance combinations
- Industry analyzer with known/unknown tickers
- Industry-company attributor with matching/mismatched data
- Current affairs context with available/unavailable events
- Insight attributor with various metric configurations

**File:** `tests/test_teaching_rewriter.py`

Tests:
- Rewriter disabled (returns original)
- Rewriter enabled with valid text
- Prohibited phrase detection (buy, sell, hold, etc.)
- Predictive language detection (will, going to, etc.)
- Authoritative tone detection (you should, we recommend, etc.)
- Empty response fallback
- API exception handling
- Invalid mode handling
- All four rewrite modes

**File:** `tests/test_data_handling.py`

Tests:
- Data fetcher error handling
- Data normalizer with valid/invalid data
- Missing fields handling
- Edge cases (zero prices, negative values)

---

### Frontend Unit Tests (Jest/Mocha - JavaScript)

**File:** `tests/frontend/test_render_functions.js`

Tests:
- renderResults() with complete data
- renderResults() with partial data
- renderIndustryContext() returns valid HTML
- renderFundamentalAnalysis() returns valid HTML
- renderTechnicalAnalysis() returns valid HTML
- renderSignalAlignment() returns valid HTML
- renderAnalystJudgmentWorkspace() returns valid HTML
- renderIndustryToFundamentalBridge() returns valid HTML
- renderCurrentAffairsToAnalysisBridge() returns valid HTML
- No section renders when data missing
- Journey indicator renders
- Section roles render
- Transitions render
- System transparency renders

**File:** `tests/frontend/test_no_prohibited_language.js`

Tests:
- Scan all rendered HTML for prohibited phrases
- No "buy", "sell", "hold" anywhere
- No "should", "must", "recommend"
- No predictions ("will likely", "going to")
- No evaluative language in judgment workspace

---

### Integration Tests

**File:** `tests/test_integration.py`

Tests:
- Full pipeline: Fetch → Normalize → Analyze (Fundamental + Technical) → Align
- Missing technical data scenario
- Missing fundamental data scenario
- Industry + Company + News → Combined rendering
- Signal alignment with strong agreement
- Signal alignment with strong conflict
- GenAI enabled vs disabled (same analytical meaning)
- Judgment workspace with all sections
- Judgment workspace with only fundamental
- Judgment workspace with only technical

---

### End-to-End Tests

**File:** `tests/test_e2e.py` (Selenium/Playwright)

Tests:
- **Happy Path:**
  - User inputs stock ticker
  - Selects all analysis types
  - Clicks "Run Analysis"
  - Full results render without errors
  - All sections present and visible
  - Journey indicator visible
  - Can scroll through all sections
  
- **Partial Data Path:**
  - User inputs stock with limited data
  - Some sections missing gracefully
  - Judgment workspace still usable
  - No JavaScript errors
  
- **GenAI Failure:**
  - Simulate GenAI API unavailable
  - UI renders deterministically
  - No error messages to user
  - Explanations show (original text)
  
- **Cognitive Safety:**
  - Search all visible text for prohibited language
  - Verify no buy/sell/hold
  - Verify no predictions
  - Verify no advice framing
  
- **UX Flow:**
  - Journey indicator visible at top
  - Section roles visible after headings
  - Transitions visible between sections
  - System transparency in judgment workspace
  - Sections in correct order

---

## Test Execution Order

1. **Unit tests (backend)** - Fast, isolated
2. **Unit tests (frontend)** - Fast, isolated
3. **Integration tests** - Medium speed, combined
4. **E2E tests** - Slow, full system

---

## Success Criteria

✅ All unit tests pass (100% coverage of critical paths)  
✅ All integration tests pass  
✅ All E2E tests pass  
✅ No skipped or xfailed tests  
✅ No warnings masking failures  
✅ Test output is clean  
✅ No prohibited language detected  
✅ All guardrails validated  
✅ System is production-safe  

---

## Test Data Strategy

**Mock Data:**
- Valid DataSnapshot with complete data
- Partial DataSnapshot (missing technical)
- Invalid DataSnapshot (malformed data)
- Empty DataSnapshot

**Test Tickers:**
- RELIANCE.NS (known, complete data)
- UNKNOWN.NS (unknown, should degrade gracefully)

**Test Scenarios:**
- All metrics positive
- All metrics negative
- Mixed metrics
- Neutral metrics
- Extreme values

---

## Guardrail Validation (Critical for Phase 5)

**Prohibited Phrases to Test:**
- buy, sell, hold
- recommend, should, must, expect
- will likely, target, advice, suggest
- definitely, certainly, experts say
- outperform, underperform, strong buy, rating

**Predictive Patterns to Test:**
- will rise, will fall, going to
- predict, forecast, likely to
- should rise, should fall

**Authoritative Patterns to Test:**
- you should, you must, we recommend
- the best, the worst, clearly superior
- obviously, undoubtedly

**Test Approach:**
- Feed rewriter text with violations
- Verify validation fails
- Verify original text returned
- Verify no violations in output

---

## Coverage Map Complete ✅

Ready to proceed to Phase 2: Unit Test Implementation
