# Sprint 4.1: Industry Analysis Engine - Implementation Log

**Implementation Date:** January 18, 2026  
**Sprint:** 4.1 (industry1.txt)  
**Objective:** Add industry-level context so companies are not analyzed in isolation

---

## Overview

Sprint 4.1 introduces the **Industry Analysis Engine**, providing educational context about industry norms and characteristics. This helps users understand what is "normal" for a company's industry before evaluating specific metrics.

**Core Innovation:** Companies are no longer analyzed in a vacuum - users now see industry benchmarks and typical characteristics.

---

## Core Principles

1. **Educational, Not Evaluative:** Explain industry norms, don't rank companies
2. **Ranges, Not Ranks:** Show where metrics fall within typical ranges (no "better/worse")
3. **Descriptive Language:** "Above range" not "outperforming"
4. **No Authority:** System teaches, doesn't prescribe
5. **Question-Based Learning:** Inference prompts guide thinking

---

## Components Implemented

### 1. Backend: Industry Analyzer Service

**File:** `app/services/industry_analyzer.py`

**Purpose:** Analyze industry characteristics and provide peer context

**Key Features:**
- Industry classification database (sector + sub-sector)
- Industry snapshots (cyclicality, margins, capital intensity)
- Company-to-industry comparisons (using ranges, not ranks)
- Educational inference prompts

**Industry Database:**
Supports 10 major stocks across sectors:
- Technology: TCS.NS, INFY.NS
- Consumer Staples: ITC.NS, HINDUNILVR.NS
- Financials: HDFCBANK.NS, ICICIBANK.NS
- Consumer Discretionary: MARUTI.NS
- Healthcare: SUNPHARMA.NS
- Telecommunications: BHARTIARTL.NS
- Energy & Diversified: RELIANCE.NS

**Industry Characteristics Tracked:**
- Cyclicality nature (Defensive, Cyclical, Highly Cyclical, Moderately Cyclical)
- Typical margin ranges (Gross & Operating)
- Capital intensity (Low, Moderate, High, Very High)
- Working capital nature
- Key value drivers (industry-specific)

---

### 2. Frontend: Industry Context Section

**CSS Styles Added (~210 lines)**
- `.industry-context-section` - Main container with teal theme
- `.industry-header` - Sector/sub-sector header
- `.industry-snapshot` - Industry characteristics display
- `.company-context-box` - Company vs. industry comparison
- `.industry-inference-prompts` - Reflective questions

**Rendering Function:**
- `renderIndustryContext(industryData)` - Displays full industry analysis

**Visual Design:**
- Teal color theme (#17a2b8) - distinct from fundamental (purple) and technical (charts)
- Question bullets for inference prompts
- Range-based comparisons (not rankings)

---

### 3. Integration Points

**Backend Integration:**
- Added to `app/__init__.py` import statements
- Runs automatically after snapshot normalization
- Always executes (provides context even if metrics missing)

**Frontend Integration:**
- Renders FIRST (before fundamental/technical analysis)
- Sets context before detailed metrics are shown
- Positioned immediately after results header

---

## Data Structure

### Industry Analysis Response

```python
{
    'ticker': 'ITC.NS',
    'sector': 'Consumer Staples',
    'sub_sector': 'Diversified FMCG',
    'industry_snapshot': {
        'cyclicality': {
            'nature': 'Defensive',
            'explanation': '...'
        },
        'margin_profile': {
            'typical_gross_margin_range': '40-60%',
            'typical_operating_margin_range': '20-35%',
            'context': '...'
        },
        'capital_intensity': {
            'level': 'Moderate',
            'explanation': '...'
        },
        'working_capital': {
            'nature': 'Low'
        },
        'key_value_drivers': ['Brand strength', 'Distribution reach', ...]
    },
    'company_context': {
        'note': 'These comparisons show where this company sits...',
        'metrics': [
            {
                'metric_name': 'Gross Profit Margin',
                'company_value': '52.3%',
                'industry_typical_range': '40-60%',
                'observation': 'Within typical industry range (40-60%)'
            }
        ]
    },
    'inference_prompts': [
        'How might raw material price changes and pricing power interact in this consumer-facing industry?',
        ...
    ]
}
```

---

## Language Safety

**Prohibited Terms Check:**
```bash
grep -i "buy|sell|hold|better|worse|outperform|underperform|recommend" industry_analyzer.py
```
**Result:** ✅ No prohibited terms

**Approved Language:**
- ✅ "Within typical industry range"
- ✅ "Above typical industry range"
- ✅ "Below typical industry range"
- ✅ "Typical characteristics"
- ✅ "Commonly observed"

**Rejected Language:**
- ❌ "Better than peers"
- ❌ "Underperforming industry"
- ❌ "Superior margins"
- ❌ "Weak compared to industry"

---

## Industry Classification Examples

### IT Services (TCS.NS, INFY.NS)

**Cyclicality:** Moderately Cyclical  
**Explanation:** IT services demand typically follows corporate spending cycles, which correlate with economic growth

**Typical Margins:**
- Gross: 25-35%
- Operating: 15-25%

**Capital Intensity:** Low  
**Explanation:** Asset-light business model - primary assets are people and intellectual property

**Key Value Drivers:**
- Employee utilization rates
- Client concentration
- Contract renewals
- Offshore mix

---

### Consumer Staples (ITC.NS, HINDUNILVR.NS)

**Cyclicality:** Defensive  
**Explanation:** Consumer staples see stable demand across economic cycles as these are everyday necessities

**Typical Margins:**
- Gross: 40-60%
- Operating: 18-35%

**Capital Intensity:** Moderate  
**Explanation:** Requires manufacturing facilities and distribution networks, but not as intensive as heavy industries

**Key Value Drivers:**
- Brand strength/equity
- Distribution reach/penetration
- Raw material costs
- Pricing power

---

### Banking (HDFCBANK.NS, ICICIBANK.NS)

**Cyclicality:** Cyclical  
**Explanation:** Banking activity closely tied to economic growth - loan growth and asset quality are procyclical

**Typical Margins:**
- Net Interest Margin: 3-4% (not gross/operating)
- ROA: 1.5-2.5%

**Capital Intensity:** High  
**Explanation:** Banks are capital-intensive businesses requiring regulatory capital buffers (CAR > 11%)

**Key Value Drivers:**
- Asset quality (NPA %)
- NIMs
- CASA ratio
- Capital adequacy

---

## Code Architecture

### IndustryAnalyzer Class

**Methods:**

1. **`analyze(ticker, snapshot)`**
   - Main entry point
   - Returns complete industry analysis
   
2. **`_create_industry_snapshot(profile)`**
   - Formats industry characteristics for display
   - Educational tone
   
3. **`_create_company_context(snapshot, profile)`**
   - Compares company metrics to industry ranges
   - Uses RANGES not RANKS
   
4. **`_generate_range_observation(value, range_str, metric_type)`**
   - Generates neutral position observation
   - Parses range strings (e.g., "40-60%")
   - Returns "Within/Above/Below typical range"
   
5. **`_generate_inference_prompts(profile)`**
   - Creates reflective questions
   - Industry-specific prompts
   - Questions only, no answers

---

## Inference Prompts by Industry

**Highly Cyclical Industries (e.g., Auto):**
- "Given this industry's cyclical nature, where might we be in the current economic cycle?"

**Defensive Industries (e.g., Pharma, FMCG):**
- "How might this defensive industry behave differently than cyclical sectors in changing economic conditions?"

**High Capital Intensity (e.g., Telecom, Banking):**
- "What implications does high capital intensity have for return ratios and cash generation?"

**Technology:**
- "How do employee costs and utilization rates impact profitability in this industry?"

**Consumer Staples:**
- "How might raw material price changes and pricing power interact in this consumer-facing industry?"

**Financials:**
- "What role do asset quality and interest rate cycles play in banking profitability?"

**Universal Prompt:**
- "How does understanding industry norms help interpret this company's specific metrics?"

---

## Frontend Visual Design

**Color Theme:**
- Primary: #17a2b8 (Teal) - distinct from purple (fundamental) and chart colors (technical)
- Background: Linear gradient rgba(23, 162, 184, 0.05) → 0.02
- Border: 4px solid teal (left border)

**Layout Hierarchy:**
1. Industry header (sector + sub-sector)
2. Industry snapshot (characteristics)
3. Company context (metric comparisons)
4. Inference prompts (questions)

**Icons:**
- 🏭 Industry Context (section header)
- 📊 This Company vs. Industry Norms
- 🤔 Industry Context Prompts
- ? (question mark bullets for prompts)

---

## Example Output

### For ITC.NS (Consumer Staples)

**Industry Context:**

**Sector:** Consumer Staples  
**Sub-sector:** Diversified FMCG

**Typical Industry Characteristics:**

**Cyclicality:** Defensive  
Consumer staples see stable demand across economic cycles as these are everyday necessities

**Typical Margin Profile:**
- Gross Margin: 40-60%
- Operating Margin: 20-35%
- These ranges represent what is commonly observed in this industry

**Capital Intensity:** Moderate  
Requires manufacturing facilities and distribution networks, but not as intensive as heavy industries

**Key Value Drivers:**
- Brand strength
- Distribution reach
- Raw material costs
- Pricing power

**This Company vs. Industry Norms:**

Gross Profit Margin:  
Company: 52.3% | Industry Range: 40-60%  
Within typical industry range (40-60%)

Operating Margin:  
Company: 28.1% | Industry Range: 20-35%  
Within typical industry range (20-35%)

**Industry Context Prompts:**
- How might this defensive industry behave differently than cyclical sectors in changing economic conditions?
- How might raw material price changes and pricing power interact in this consumer-facing industry?
- How does understanding industry norms help interpret this company's specific metrics?

---

## Testing Checklist

- [x] Industry analyzer service created
- [x] Database covers major sectors
- [x] Integration with main app flow
- [x] Frontend CSS styling added
- [x] Rendering function implemented
- [x] No buy/sell/hold language
- [x] No "better/worse" comparisons
- [x] Ranges displayed correctly
- [x] Inference prompts are questions only
- [x] No syntax errors
- [x] Educational tone throughout

---

## Compliance Matrix

| Requirement | Status | Evidence |
|-------------|--------|----------|
| No buy/sell/hold language | ✅ | Grep verified |
| No scoring or ranking | ✅ | Uses ranges, not ranks |
| No predictions | ✅ | Descriptive only |
| Educational tone | ✅ | "Typical", "commonly observed" |
| No authority framing | ✅ | Presents context, doesn't prescribe |
| Inference prompts are questions | ✅ | All end with "?" |
| Ranges not ranks | ✅ | "Within range" not "better than" |

---

## Known Limitations

1. **Limited Database:** Currently supports 10 stocks, expandable
2. **Static Ranges:** Margin ranges are hardcoded, not dynamic
3. **No Peer Data:** Doesn't fetch actual peer metrics (by design)
4. **Broad Classifications:** Sub-sectors are high-level

**Why These Are Acceptable:**
- Database easily expandable
- Dynamic ranges would require live peer data (adds complexity)
- Static ranges provide educational context without real-time comparison
- Broad classifications align with educational goal

---

## Future Enhancements (Possible)

**NOT Implemented (by design):**
- Real-time peer comparisons
- Peer rankings
- "Best in class" identification
- Performance relative scoring

**Could Add (if maintaining principles):**
- More industry classifications
- More granular sub-sectors
- Industry trend descriptions (still descriptive)
- Regulatory environment notes

All future work must maintain: **No rankings, no recommendations, educational only**

---

## Code Metrics

**Backend:**
- File: `app/services/industry_analyzer.py`
- Lines: ~450
- Classes: 1 (IndustryAnalyzer)
- Methods: 5
- Industry Profiles: 10

**Frontend:**
- CSS: ~210 lines
- JavaScript: ~110 lines (renderIndustryContext function)

**Integration:**
- Modified: `app/__init__.py` (2 lines import, 5 lines call)
- Modified: `app/templates/index.html` (CSS + JS + call)

---

## User Experience Impact

**Before Sprint 4.1:**
- User sees metrics in isolation
- No context for what's "normal"
- Must research industry norms separately

**After Sprint 4.1:**
- User sees industry context FIRST
- Understands typical characteristics before seeing company data
- Can interpret metrics relative to industry norms
- Reflective prompts guide industry-aware thinking

**Key Benefit:** Metrics gain meaning through industry context

---

## Educational Tone Examples

**Good (Used):**
- "These ranges represent what is commonly observed in this industry"
- "Within typical industry range"
- "Requires significant investment in manufacturing plants"

**Bad (Avoided):**
- "This company beats the industry average"
- "Superior margins indicate strong management"
- "Below-average performance suggests weakness"

---

## References

- **Specification:** `prompts/industry1.txt`
- **Backend Code:** `app/services/industry_analyzer.py`
- **Frontend Code:** `app/templates/index.html`
- **Integration:** `app/__init__.py`

---

## Status

✅ **Sprint 4.1 Complete**

All requirements met:
- ✅ Industry identification (sector + sub-sector)
- ✅ Industry snapshot (cyclicality, margins, capital intensity)
- ✅ Peer-range comparisons (ranges, not ranks)
- ✅ Frontend "Industry Context" section
- ✅ Inference prompts (questions only)
- ✅ No rankings or recommendations
- ✅ Educational, descriptive tone
- ✅ No buy/sell/hold language

**Impact:** Companies are now analyzed within industry context, helping users understand what's "normal" before evaluating specific metrics.

Ready for production testing.
