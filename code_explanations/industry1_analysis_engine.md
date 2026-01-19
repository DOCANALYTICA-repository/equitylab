# Industry Analysis Engine - Technical Documentation

**Module:** `app/services/industry_analyzer.py`  
**Purpose:** Provide educational industry context for stock analysis  
**Sprint:** 4.1 (industry1.txt)

---

## Architecture Overview

The Industry Analysis Engine adds a contextual layer to stock analysis by providing:
1. Industry classification (sector + sub-sector)
2. Educational snapshots of industry characteristics
3. Company-to-industry metric comparisons (ranges, not rankings)
4. Reflective prompts to guide industry-aware thinking

**Design Philosophy:** Educational, not evaluative. Teach users about industry norms, don't tell them what to do.

---

## Module Structure

```
app/services/industry_analyzer.py
├── INDUSTRY_DATABASE (dict)
│   └── {ticker: IndustryProfile}
├── IndustryAnalyzer (class)
│   ├── analyze()
│   ├── _create_industry_snapshot()
│   ├── _create_company_context()
│   ├── _generate_range_observation()
│   └── _generate_inference_prompts()
└── analyze_industry() (function)
```

---

## Data Model

### Industry Profile Structure

```python
INDUSTRY_DATABASE = {
    'TCS.NS': {
        'sector': 'Information Technology',
        'sub_sector': 'IT Services',
        'cyclicality': {
            'nature': 'Moderately Cyclical',
            'explanation': 'IT services demand typically follows corporate spending cycles...'
        },
        'margin_profile': {
            'typical_gross_margin_range': '25-35%',
            'typical_operating_margin_range': '15-25%',
            'context': 'Labor costs form 50-60% of revenue...'
        },
        'capital_intensity': {
            'level': 'Low',
            'explanation': 'Asset-light business model - primary assets are people and IP'
        },
        'working_capital': {
            'nature': 'Low'
        },
        'key_value_drivers': [
            'Employee utilization rates',
            'Client concentration',
            'Contract renewals',
            'Offshore mix'
        ]
    },
    # ... more stocks
}
```

---

## Class: IndustryAnalyzer

### Method: analyze()

**Signature:**
```python
def analyze(self, ticker: str, snapshot: DataSnapshot) -> dict
```

**Purpose:** Main entry point for industry analysis

**Parameters:**
- `ticker` (str): Stock ticker symbol (e.g., 'TCS.NS')
- `snapshot` (DataSnapshot): Normalized company data from data_normalizer

**Returns:** Dictionary with structure:
```python
{
    'ticker': str,
    'sector': str,
    'sub_sector': str,
    'industry_snapshot': dict,
    'company_context': dict,
    'inference_prompts': list[str]
}
```

**Logic Flow:**
1. Lookup ticker in INDUSTRY_DATABASE
2. If not found, return "unknown industry" message
3. Create industry snapshot (characteristics)
4. Create company context (metric comparisons)
5. Generate inference prompts
6. Return complete analysis

**Edge Cases:**
- Unknown ticker: Returns graceful message, not error
- Missing snapshot metrics: Skips comparison, still provides snapshot

---

### Method: _create_industry_snapshot()

**Signature:**
```python
def _create_industry_snapshot(self, profile: dict) -> dict
```

**Purpose:** Format industry characteristics for educational display

**Returns:**
```python
{
    'cyclicality': {
        'nature': str,           # e.g., 'Defensive', 'Cyclical'
        'explanation': str
    },
    'margin_profile': {
        'typical_gross_margin_range': str,
        'typical_operating_margin_range': str,
        'context': str
    },
    'capital_intensity': {
        'level': str,            # e.g., 'Low', 'Moderate', 'High'
        'explanation': str
    },
    'working_capital': {
        'nature': str
    },
    'key_value_drivers': list[str]
}
```

**Design Note:** All text is educational and descriptive. No evaluative language.

---

### Method: _create_company_context()

**Signature:**
```python
def _create_company_context(self, snapshot: DataSnapshot, profile: dict) -> dict
```

**Purpose:** Compare company metrics to industry ranges (NOT ranks)

**Returns:**
```python
{
    'note': str,  # Educational disclaimer
    'metrics': [
        {
            'metric_name': str,
            'company_value': str,
            'industry_typical_range': str,
            'observation': str  # "Within/Above/Below typical range"
        }
    ]
}
```

**Metrics Compared:**
- Gross Profit Margin
- Operating Margin
- Net Profit Margin
- ROE (Return on Equity)
- ROA (Return on Assets)
- Debt-to-Equity Ratio

**Critical Design Choice:** Uses `_generate_range_observation()` to ensure neutral language

---

### Method: _generate_range_observation()

**Signature:**
```python
def _generate_range_observation(self, value, range_str: str, metric_type: str) -> str
```

**Purpose:** Generate neutral observation about where a metric sits relative to industry range

**Parameters:**
- `value`: Metric value (can be None, float, or percentage string)
- `range_str`: Industry range (e.g., "40-60%", "1.5-2.5")
- `metric_type`: 'percentage' or 'ratio'

**Logic:**
1. Handle None values → "Data not available"
2. Parse range string (e.g., "40-60%" → min=40, max=60)
3. Convert value to numeric
4. Compare: value < min → "Below", value > max → "Above", else → "Within"
5. Return observation with range context

**Output Examples:**
- ✅ "Within typical industry range (40-60%)"
- ✅ "Above typical industry range (40-60%)"
- ✅ "Below typical industry range (40-60%)"

**Forbidden Outputs:**
- ❌ "Better than industry"
- ❌ "Underperforming peers"
- ❌ "Strong compared to sector"

**Why This Matters:** Maintains educational tone without evaluation

---

### Method: _generate_inference_prompts()

**Signature:**
```python
def _generate_inference_prompts(self, profile: dict) -> list[str]
```

**Purpose:** Create reflective questions to guide industry-aware thinking

**Returns:** List of 2-4 questions (always questions, never answers)

**Prompt Categories:**

1. **Cyclicality-Based:**
   - Highly Cyclical: "Given this industry's cyclical nature, where might we be in the current economic cycle?"
   - Defensive: "How might this defensive industry behave differently than cyclical sectors in changing economic conditions?"

2. **Capital Intensity-Based:**
   - High/Very High: "What implications does high capital intensity have for return ratios and cash generation?"

3. **Sector-Specific:**
   - Technology: "How do employee costs and utilization rates impact profitability in this industry?"
   - Consumer Staples: "How might raw material price changes and pricing power interact in this consumer-facing industry?"
   - Financials: "What role do asset quality and interest rate cycles play in banking profitability?"

4. **Universal:**
   - Always included: "How does understanding industry norms help interpret this company's specific metrics?"

**Design Rule:** ALL prompts must be questions. NO answers, NO suggestions.

---

## Function: analyze_industry()

**Signature:**
```python
def analyze_industry(ticker: str, snapshot: DataSnapshot) -> dict
```

**Purpose:** Convenience wrapper for IndustryAnalyzer.analyze()

**Usage in app/__init__.py:**
```python
from app.services.industry_analyzer import analyze_industry

# After snapshot creation:
industry_context = analyze_industry(stock_ticker, snapshot)
response_data['industry_context'] = industry_context
```

---

## Industry Database Reference

### Supported Stocks (10)

| Ticker | Sector | Sub-Sector | Cyclicality | Capital Intensity |
|--------|--------|------------|-------------|-------------------|
| TCS.NS | Information Technology | IT Services | Moderately Cyclical | Low |
| INFY.NS | Information Technology | IT Services | Moderately Cyclical | Low |
| ITC.NS | Consumer Staples | Diversified FMCG | Defensive | Moderate |
| HINDUNILVR.NS | Consumer Staples | Personal Care & FMCG | Defensive | Moderate |
| HDFCBANK.NS | Financials | Private Sector Bank | Cyclical | High |
| ICICIBANK.NS | Financials | Private Sector Bank | Cyclical | High |
| MARUTI.NS | Consumer Discretionary | Automobile Manufacturer | Highly Cyclical | Very High |
| SUNPHARMA.NS | Healthcare | Pharmaceuticals | Defensive | Moderate |
| BHARTIARTL.NS | Telecommunications | Telecom Services | Moderately Cyclical | Very High |
| RELIANCE.NS | Energy & Diversified | Integrated Energy & Retail | Moderately Cyclical | Very High |

---

## Cyclicality Taxonomy

**Defensive:**
- Industries with stable demand across economic cycles
- Examples: FMCG, Pharma
- Characteristics: Essential goods/services, low income elasticity

**Moderately Cyclical:**
- Some sensitivity to economic cycles but not extreme
- Examples: IT Services, Telecom
- Characteristics: Follow corporate spending or subscription models

**Cyclical:**
- Demand tied to economic growth
- Examples: Banking
- Characteristics: Credit cycles, procyclical activity

**Highly Cyclical:**
- Extreme sensitivity to economic conditions
- Examples: Automobiles
- Characteristics: Big-ticket discretionary purchases

---

## Capital Intensity Levels

**Low:**
- Asset-light business models
- Examples: IT Services
- Characteristics: People and IP are primary assets

**Moderate:**
- Some manufacturing/distribution infrastructure needed
- Examples: FMCG, Pharma
- Characteristics: Factories and distribution networks

**High:**
- Significant capital requirements
- Examples: Banking (regulatory capital)
- Characteristics: Capital adequacy requirements

**Very High:**
- Massive infrastructure investments
- Examples: Telecom, Auto, Energy
- Characteristics: Network infrastructure, manufacturing plants

---

## Margin Profiles by Industry

**IT Services:**
- Gross: 25-35%
- Operating: 15-25%
- Driver: Labor costs 50-60% of revenue

**Consumer Staples (FMCG):**
- Gross: 40-60%
- Operating: 18-35%
- Driver: Raw material costs, brand premiums

**Banking:**
- Net Interest Margin: 3-4% (not gross/operating)
- ROA: 1.5-2.5%
- Driver: Interest rate spreads

**Auto:**
- Gross: 15-25%
- Operating: 5-10%
- Driver: High fixed costs, material costs

**Pharma:**
- Gross: 60-75%
- Operating: 15-25%
- Driver: R&D expenses, patent protection

**Telecom:**
- EBITDA: 30-45%
- Operating: 10-20%
- Driver: High depreciation/amortization

---

## Integration Points

### Backend (app/__init__.py)

**Import:**
```python
from app.services.industry_analyzer import analyze_industry
```

**Call Location:** After snapshot normalization, before fundamental analysis
```python
snapshot = normalize_data(stock_data)
industry_context = analyze_industry(stock_ticker, snapshot)
response_data['industry_context'] = industry_context
```

**Why This Order:** Industry context should be seen FIRST to set the frame for interpreting metrics

---

### Frontend (app/templates/index.html)

**Rendering Function:**
```javascript
function renderIndustryContext(industryData) {
    if (!industryData || industryData.sector === 'Unknown') {
        return '';
    }
    
    // Build HTML sections:
    // 1. Industry header
    // 2. Industry snapshot
    // 3. Company context (metric comparisons)
    // 4. Inference prompts
    
    return html;
}
```

**Call Location:** First section in `renderResults()`, before fundamental analysis
```javascript
function renderResults(data) {
    let html = '<div class="results-header">...</div>';
    
    // Industry context FIRST
    if (data.industry_context) {
        html += renderIndustryContext(data.industry_context);
    }
    
    // Then fundamental analysis
    // Then technical analysis
}
```

---

## Visual Design

**Color Scheme:**
- Primary: Teal (#17a2b8)
- Rationale: Distinct from fundamental (purple) and technical (charts)

**Section Layout:**
```
┌─────────────────────────────────────┐
│ 🏭 Industry Context                 │
│ Sector • Sub-sector                 │
├─────────────────────────────────────┤
│ Typical Industry Characteristics    │
│ ┌─────────────────────────────────┐ │
│ │ Cyclicality: Defensive          │ │
│ │ Explanation...                  │ │
│ │                                 │ │
│ │ Typical Margin Profile:         │ │
│ │ • Gross: 40-60%                 │ │
│ │ • Operating: 20-35%             │ │
│ │                                 │ │
│ │ Capital Intensity: Moderate     │ │
│ │ Explanation...                  │ │
│ └─────────────────────────────────┘ │
├─────────────────────────────────────┤
│ 📊 This Company vs. Industry Norms  │
│ ┌─────────────────────────────────┐ │
│ │ Gross Profit Margin             │ │
│ │ Company: 52.3% | Range: 40-60%  │ │
│ │ Within typical industry range   │ │
│ └─────────────────────────────────┘ │
├─────────────────────────────────────┤
│ 🤔 Industry Context Prompts         │
│ ? How might this defensive industry │
│   behave differently...?           │
│ ? How does understanding industry   │
│   norms help...?                   │
└─────────────────────────────────────┘
```

---

## Code Examples

### Adding a New Industry

```python
INDUSTRY_DATABASE['TATASTEEL.NS'] = {
    'sector': 'Materials',
    'sub_sector': 'Steel Manufacturing',
    'cyclicality': {
        'nature': 'Highly Cyclical',
        'explanation': 'Steel demand highly sensitive to infrastructure and construction activity'
    },
    'margin_profile': {
        'typical_gross_margin_range': '10-20%',
        'typical_operating_margin_range': '5-15%',
        'context': 'Commodity pricing and raw material costs drive variability'
    },
    'capital_intensity': {
        'level': 'Very High',
        'explanation': 'Steel plants require massive capital investment in furnaces and processing equipment'
    },
    'working_capital': {
        'nature': 'High'
    },
    'key_value_drivers': [
        'Steel prices (global commodity)',
        'Input costs (iron ore, coal)',
        'Capacity utilization',
        'Energy costs'
    ]
}
```

---

## Testing

### Unit Test Example (Conceptual)

```python
def test_industry_analyzer():
    analyzer = IndustryAnalyzer()
    snapshot = DataSnapshot(...)  # Mock snapshot
    
    result = analyzer.analyze('TCS.NS', snapshot)
    
    # Assertions
    assert result['sector'] == 'Information Technology'
    assert result['sub_sector'] == 'IT Services'
    assert 'cyclicality' in result['industry_snapshot']
    assert len(result['inference_prompts']) > 0
    
    # Language safety
    result_str = str(result)
    assert 'buy' not in result_str.lower()
    assert 'sell' not in result_str.lower()
    assert 'better' not in result_str.lower()
    assert 'worse' not in result_str.lower()
```

### Manual Test

```bash
# Start Flask app
python run.py

# Analyze ITC.NS
# Navigate to http://localhost:5000
# Enter: ITC.NS
# Verify:
# - Industry Context section appears FIRST
# - Shows "Consumer Staples" sector
# - Shows "Defensive" cyclicality
# - Displays margin comparisons
# - Shows inference prompts as questions
```

---

## Common Issues & Solutions

**Issue 1: Unknown Industry**
- **Symptom:** "Industry data not available"
- **Cause:** Ticker not in INDUSTRY_DATABASE
- **Solution:** Add ticker to database OR display graceful message (already implemented)

**Issue 2: Missing Metrics**
- **Symptom:** "Data not available for comparison"
- **Cause:** Snapshot missing gross_profit_margin, operating_margin, etc.
- **Solution:** Code handles None values gracefully, skips comparison

**Issue 3: Range Parsing Errors**
- **Symptom:** Observation says "Data not available" when it exists
- **Cause:** Range format doesn't match "X-Y%" or "X-Y" pattern
- **Solution:** Ensure ranges in database follow format exactly

---

## Extension Points

### Adding More Metrics

To compare additional metrics:

1. Add to `_create_company_context()`:
```python
if snapshot.current_ratio:
    metrics.append({
        'metric_name': 'Current Ratio',
        'company_value': f"{snapshot.current_ratio:.2f}",
        'industry_typical_range': profile['liquidity']['typical_current_ratio_range'],
        'observation': self._generate_range_observation(
            snapshot.current_ratio,
            profile['liquidity']['typical_current_ratio_range'],
            'ratio'
        )
    })
```

2. Add to industry profiles:
```python
'liquidity': {
    'typical_current_ratio_range': '1.2-2.0'
}
```

### Adding More Prompts

Add to `_generate_inference_prompts()`:
```python
if profile.get('regulatory_intensity') == 'High':
    prompts.append(
        "How might regulatory changes impact this industry's cost structure and competitive dynamics?"
    )
```

---

## Language Guidelines

### Approved Patterns

**Descriptive:**
- "Typical range for this industry is..."
- "Commonly observed characteristics include..."
- "This industry generally experiences..."

**Comparative (Neutral):**
- "Within typical industry range"
- "Above typical industry range"
- "Below typical industry range"

**Educational:**
- "Understanding industry norms helps interpret..."
- "These characteristics are typical because..."

### Prohibited Patterns

**Evaluative:**
- ❌ "Better than industry average"
- ❌ "Underperforming peers"
- ❌ "Superior margins"
- ❌ "Weak compared to sector"

**Prescriptive:**
- ❌ "You should buy stocks in this industry"
- ❌ "This company is a good investment"
- ❌ "Avoid this sector"

**Authority:**
- ❌ "We recommend..."
- ❌ "Our analysis shows this is best..."
- ❌ "This is the right choice"

---

## Performance Considerations

**Speed:**
- Dictionary lookup: O(1)
- No API calls
- No database queries
- Runs in < 1ms typically

**Memory:**
- Industry database: ~10KB
- Minimal overhead

**Scalability:**
- Can support 100+ stocks easily
- Database could move to JSON file if needed
- No performance concerns

---

## Maintenance

**Adding Industries:**
1. Research typical characteristics
2. Avoid evaluative language
3. Use ranges (not absolutes)
4. Test with actual stock data

**Updating Ranges:**
- Review annually
- Use multiple sources
- Document rationale in `context` field

**Quality Checks:**
- Grep for prohibited terms: `grep -i "buy|sell|hold|better|worse" industry_analyzer.py`
- Review all text for evaluative language
- Ensure prompts are questions

---

## References

- **Specification:** `prompts/industry1.txt`
- **Implementation Log:** `logs/industry/industry1_implementation_log.md`
- **Data Normalizer:** `app/services/data_normalizer.py` (DataSnapshot structure)

---

## Summary

The Industry Analysis Engine provides educational context without evaluation. It helps users understand what's "normal" for an industry before interpreting company-specific metrics.

**Key Principles:**
1. Educational, not evaluative
2. Ranges, not ranks
3. Questions, not answers
4. Context, not recommendations

**Impact:** Companies are no longer analyzed in isolation - industry norms provide the frame for understanding metrics.

**Status:** ✅ Production-ready, Sprint 4.1 complete
