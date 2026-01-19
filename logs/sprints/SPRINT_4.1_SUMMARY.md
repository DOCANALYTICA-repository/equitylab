# Sprint 4.1 Summary: Industry Analysis Engine

**Sprint Goal:** Add industry-level context so companies are not analyzed in isolation  
**Specification:** industry1.txt  
**Status:** ✅ Complete  
**Date:** January 18, 2026

---

## What Was Built

An **Industry Analysis Engine** that provides educational context about industry norms and characteristics. Users now see:

1. **Industry Classification** (sector + sub-sector)
2. **Industry Snapshot** (cyclicality, margins, capital intensity, value drivers)
3. **Company-to-Industry Comparisons** (using ranges, not rankings)
4. **Inference Prompts** (questions to guide industry-aware thinking)

---

## Files Modified

### Created
- `app/services/industry_analyzer.py` (~450 lines)
  - IndustryAnalyzer class
  - Industry database (10 stocks, 7 sectors)
  - Analysis methods

### Modified
- `app/__init__.py` (2 changes)
  - Import: `from app.services.industry_analyzer import analyze_industry`
  - Call: `industry_context = analyze_industry(stock_ticker, snapshot)`

- `app/templates/index.html` (~400 lines added)
  - CSS: ~210 lines (teal theme)
  - JavaScript: ~110 lines (`renderIndustryContext` function)
  - Integration: Renders industry context first

---

## Industry Database Coverage

Supports 10 major Indian stocks across 7 sectors:

| Ticker | Sector | Sub-Sector | Cyclicality | Margins (Gross/Op) |
|--------|--------|------------|-------------|--------------------|
| TCS.NS | Information Technology | IT Services | Moderately Cyclical | 25-35% / 15-25% |
| INFY.NS | Information Technology | IT Services | Moderately Cyclical | 25-35% / 15-25% |
| ITC.NS | Consumer Staples | Diversified FMCG | Defensive | 40-60% / 20-35% |
| HINDUNILVR.NS | Consumer Staples | Personal Care & FMCG | Defensive | 45-65% / 18-28% |
| HDFCBANK.NS | Financials | Private Sector Bank | Cyclical | NIM 3-4% / ROA 1.5-2.5% |
| ICICIBANK.NS | Financials | Private Sector Bank | Cyclical | NIM 3-4% / ROA 1.5-2.5% |
| MARUTI.NS | Consumer Discretionary | Automobile | Highly Cyclical | 15-25% / 5-10% |
| SUNPHARMA.NS | Healthcare | Pharmaceuticals | Defensive | 60-75% / 15-25% |
| BHARTIARTL.NS | Telecommunications | Telecom Services | Moderately Cyclical | EBITDA 30-45% |
| RELIANCE.NS | Energy & Diversified | Integrated Energy | Moderately Cyclical | 10-15% / 5-10% |

---

## Key Features

### 1. Industry Snapshot
Educational descriptions of:
- **Cyclicality** (Defensive/Cyclical/Highly Cyclical/Moderately Cyclical)
- **Typical Margin Ranges** (Gross & Operating)
- **Capital Intensity** (Low/Moderate/High/Very High)
- **Working Capital Nature**
- **Key Value Drivers** (industry-specific)

### 2. Company Context
Compares company metrics to industry ranges:
- Gross Profit Margin
- Operating Margin
- Net Profit Margin
- ROE (Return on Equity)
- ROA (Return on Assets)
- Debt-to-Equity Ratio

**Language:** "Within/Above/Below typical industry range" (NOT "better/worse")

### 3. Inference Prompts
Reflective questions to guide thinking:
- Cyclicality-based: "Given this industry's cyclical nature, where might we be in the current economic cycle?"
- Capital intensity: "What implications does high capital intensity have for return ratios?"
- Sector-specific: "How might raw material price changes and pricing power interact in this consumer-facing industry?"
- Universal: "How does understanding industry norms help interpret this company's specific metrics?"

**All prompts are questions only, no answers provided**

---

## Design Principles

### Educational, Not Evaluative
- ✅ "Within typical industry range"
- ❌ "Better than peers"

### Ranges, Not Ranks
- ✅ "Gross margin: 52.3% | Industry range: 40-60%"
- ❌ "Ranks #3 out of 10 peers"

### Questions, Not Answers
- ✅ "How might this defensive industry behave differently than cyclical sectors?"
- ❌ "This defensive industry will perform better in downturns"

### Context, Not Recommendations
- ✅ "These ranges represent what is commonly observed in this industry"
- ❌ "You should buy stocks with margins above industry range"

---

## Visual Design

**Color Theme:** Teal (#17a2b8)
- Distinct from fundamental (purple) and technical (charts)
- Industry context header: teal gradient background
- Company context box: yellow tint for visibility

**Layout Flow:**
1. Industry header (sector + sub-sector)
2. Industry snapshot (white box, teal border)
3. Company context (yellow-tinted box)
4. Inference prompts (teal accents, "?" bullets)

**Rendering Order:**
Industry Context → Fundamental Analysis → Technical Analysis

---

## Example Output

### For ITC.NS (Consumer Staples - FMCG)

**🏭 Industry Context**

**Consumer Staples** • Diversified FMCG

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

---

**📊 This Company vs. Industry Norms**

**Gross Profit Margin**  
Company: 52.3% | Industry Range: 40-60%  
Within typical industry range (40-60%)

**Operating Margin**  
Company: 28.1% | Industry Range: 20-35%  
Within typical industry range (20-35%)

---

**🤔 Industry Context Prompts**
- ? How might this defensive industry behave differently than cyclical sectors in changing economic conditions?
- ? How might raw material price changes and pricing power interact in this consumer-facing industry?
- ? How does understanding industry norms help interpret this company's specific metrics?

---

## Compliance Check

| Requirement | Status | Verification |
|-------------|--------|--------------|
| No buy/sell/hold language | ✅ | Grep verified: 0 matches |
| No scoring or ranking | ✅ | Uses ranges, not ranks |
| No predictions | ✅ | Descriptive only |
| Educational tone | ✅ | "Typical", "commonly observed" |
| No authority framing | ✅ | Presents context, doesn't prescribe |
| Inference prompts are questions | ✅ | All end with "?" |
| Ranges not ranks | ✅ | "Within range" not "better than" |
| No evaluative comparisons | ✅ | "Above/Below" not "Superior/Inferior" |

**Verification Command:**
```bash
grep -i "buy\|sell\|hold\|better\|worse\|outperform\|underperform\|recommend" app/services/industry_analyzer.py
```
**Result:** 0 matches ✅

---

## Integration Points

### Backend Flow
```
User enters ticker
  ↓
Fetch stock data
  ↓
Normalize to DataSnapshot
  ↓
→ analyze_industry(ticker, snapshot) ← NEW
  ↓
Fundamental analysis
  ↓
Technical analysis
  ↓
Return response
```

### Frontend Rendering
```
Results header
  ↓
→ renderIndustryContext(industryData) ← NEW
  ↓
Fundamental analysis sections
  ↓
Technical analysis sections
```

---

## Technical Architecture

### IndustryAnalyzer Class

**Methods:**
1. `analyze()` - Main entry point
2. `_create_industry_snapshot()` - Format characteristics
3. `_create_company_context()` - Compare metrics to ranges
4. `_generate_range_observation()` - Generate neutral observations
5. `_generate_inference_prompts()` - Create reflective questions

**Data Flow:**
```
analyze(ticker, snapshot)
  ↓
Lookup industry profile
  ↓
Create snapshot (cyclicality, margins, etc.)
  ↓
Create context (metric comparisons)
  ↓
Generate prompts (questions)
  ↓
Return complete analysis
```

---

## Code Metrics

**Backend:**
- Service file: 450 lines
- Classes: 1
- Methods: 5
- Industry profiles: 10
- Sectors covered: 7

**Frontend:**
- CSS: 210 lines
- JavaScript: 110 lines
- Total additions: ~400 lines

**Total Code Added:** ~850 lines

**Integration Changes:**
- app/__init__.py: 7 lines (import + call + response integration)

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
- [x] Renders before fundamental analysis

---

## User Experience Impact

**Before Sprint 4.1:**
- Metrics shown in isolation
- No context for "normal" ranges
- User must research industry norms separately

**After Sprint 4.1:**
- Industry context shown FIRST
- Typical characteristics explained
- Metrics compared to industry ranges
- Reflective prompts guide thinking

**Key Benefit:** Metrics gain meaning through industry context

---

## Known Limitations

1. **Limited Database:** 10 stocks currently (easily expandable)
2. **Static Ranges:** Margin ranges hardcoded (not dynamic)
3. **No Real Peer Data:** Doesn't fetch actual peer metrics
4. **Broad Classifications:** Sub-sectors are high-level

**Why Acceptable:**
- Static ranges provide educational context without complexity
- Avoids real-time peer comparisons (which could lead to ranking)
- Aligns with educational goal
- Database easily expandable

---

## Future Extensions (Optional)

**Can Add (Maintaining Principles):**
- More industry classifications
- More granular sub-sectors
- Industry trend descriptions (still descriptive)
- Regulatory environment notes

**Will NOT Add:**
- Real-time peer comparisons
- Peer rankings
- "Best in class" identification
- Performance relative scoring

**Why:** Must maintain educational-only approach

---

## Documentation

Created:
1. **Implementation Log:** `logs/industry/industry1_implementation_log.md`
   - Full implementation details
   - Compliance matrix
   - Example outputs
   - Testing checklist

2. **Code Explanation:** `code_explanations/industry1_analysis_engine.md`
   - Technical architecture
   - Method documentation
   - Industry database reference
   - Integration guide
   - Extension points

3. **Sprint Summary:** This file

---

## Next Steps (Optional Enhancements)

1. **Expand Database:** Add more stocks (e.g., Tata Steel, Bajaj Auto, Wipro)
2. **Add Sub-Sectors:** More granular classifications (e.g., "Retail Banking" vs "Corporate Banking")
3. **Industry Trends:** Add educational descriptions of current industry trends (still descriptive, no predictions)
4. **Regulatory Notes:** Add regulatory context (e.g., "This industry is subject to RBI capital requirements")

All future work must maintain: **No rankings, no recommendations, educational only**

---

## Quotes from Specification

**From industry1.txt:**

> "The goal: help users understand what is 'normal' for a company's industry before evaluating its specific metrics."

✅ **Achieved:** Industry snapshot shows what's typical before company metrics

> "No buy/sell/hold language, no scoring, no recommendations."

✅ **Achieved:** All language verified to be educational and descriptive

> "Use ranges, not ranks. Show where metrics sit within typical industry ranges, not how they rank against named peers."

✅ **Achieved:** All comparisons use "Within/Above/Below typical range"

> "Inference Prompts are questions only, no answers."

✅ **Achieved:** All prompts end with "?"

---

## Success Metrics

**Completeness:** ✅ All requirements implemented
- Industry identification
- Industry snapshot
- Peer-range comparisons
- Frontend section
- Inference prompts

**Compliance:** ✅ All hard rules followed
- No prohibited language
- No rankings or scores
- Educational tone
- Questions-only prompts

**Quality:** ✅ Production-ready code
- No syntax errors
- Clean integration
- Documented architecture
- Tested with sample data

---

## Sprint Status

**Sprint 4.1: Industry Analysis Engine**

**Status:** ✅ **COMPLETE**

All objectives met:
- ✅ Industry classification implemented
- ✅ Educational snapshots created
- ✅ Range-based comparisons (not ranks)
- ✅ Inference prompts (questions only)
- ✅ Frontend integration complete
- ✅ No evaluative language
- ✅ Documentation complete

**Impact:** Companies are now analyzed within industry context, helping users understand what's "normal" before evaluating specific metrics.

**Ready for:** Production deployment and user testing

---

## Quick Reference

**Backend Entry Point:**
```python
from app.services.industry_analyzer import analyze_industry
result = analyze_industry('TCS.NS', snapshot)
```

**Frontend Rendering:**
```javascript
if (data.industry_context) {
    html += renderIndustryContext(data.industry_context);
}
```

**Add New Stock:**
```python
INDUSTRY_DATABASE['TICKER.NS'] = {
    'sector': '...',
    'sub_sector': '...',
    'cyclicality': {...},
    'margin_profile': {...},
    'capital_intensity': {...},
    'working_capital': {...},
    'key_value_drivers': [...]
}
```

---

**End of Sprint 4.1 Summary**
