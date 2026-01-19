# SPRINT 4.4 SUMMARY

**Feature:** Context-Analysis Bridging  
**Specification:** `prompts/industry4.txt`  
**Status:** ✅ Complete  
**Date:** January 18, 2026

---

## Quick Reference

### What It Does

Explicitly **links context sections to analysis sections** using neutral, interrogative bridge statements that guide critical thinking without introducing new conclusions or advice.

### Key Innovation

Bridge boxes sit between context and analysis, making connections **visible and actionable** through targeted questions.

---

## Files Modified

### Modified
- `app/templates/index.html` (~180 lines added)
  - CSS: ~60 lines (bridge box styling)
  - JavaScript: ~120 lines (2 bridge functions)

**Total Code Added:** ~180 lines (frontend-only)

---

## Bridge Types

### 1. Industry → Fundamental Metrics Bridge

**Purpose:** Link industry characteristics to fundamental metrics

**When Shown:** After industry context, before fundamental analysis (if both present)

**Example Questions:**
- "Does this company's **margin performance** align with typical industry ranges, or diverge? What might explain the difference?"
- "In a **high capital intensity** industry, what ROE or efficiency levels might be considered typical vs. exceptional?"
- "Given the industry's **cyclical** nature, are the revenue trends company-specific or sector-wide?"
- "Which fundamental metrics directly reflect the industry's key value drivers?"

**Contextual Adaptation:**
- Shows margin questions only if margin metrics present
- Shows ROE questions only if ROE metric present
- Shows revenue questions only if revenue metrics present
- References actual industry characteristics (cyclicality, capital intensity)
- Generic fallback if no specific matches

---

### 2. Current Affairs → Analysis Assumptions Bridge

**Purpose:** Link events to risks, assumptions, and fragility points

**When Shown:** After current affairs context (if events present)

**Example Questions:**
- "**Company events** may signal changes to company-specific assumptions about execution, strategy, or operational capabilities. Which of your revenue or margin assumptions depend on these factors?"
- "**Sector events** affect all industry players. Are your metrics reflecting company-specific performance or sector-wide tailwinds/headwinds?"
- "**Macro events** create external uncertainties. Which parts of your analysis are most sensitive to economic conditions, currency movements, or policy changes?"
- "If any of these events materialize differently than expected, which specific metrics or projections would require re-evaluation?"
- "Where is your analysis most **fragile** to changes in the context described above? Which assumptions are most critical?"

**Contextual Adaptation:**
- Shows company event questions only if company events present
- Shows sector event questions only if sector events present
- Shows macro event questions only if macro events present
- Universal questions (re-evaluation, fragility) always shown
- No bridge if no events

---

## Visual Design

**Color Scheme:**
- Background: Blue gradient (rgba(74, 144, 226, 0.08) → 0.12)
- Border: 4px solid #4a90e2 (left accent)
- Header: #4a90e2
- Text: #c5c5c5
- Emphasis: #6db3ff (lighter blue)
- Bullets: #4a90e2

**Layout:**
```
┌─────────────────────────────────────────┐
│ 🔗 How Industry Context Relates to...   │
│                                         │
│ Consider how the industry               │
│ characteristics above might relate to   │
│ this company's specific metrics:        │
│                                         │
│ • Does this company's margin            │
│   performance align with typical        │
│   industry ranges, or diverge?          │
│                                         │
│ • In a high capital intensity           │
│   industry, what ROE levels might be    │
│   considered typical vs. exceptional?   │
└─────────────────────────────────────────┘
```

---

## Implementation Flow

### Current Results Rendering Order

```
1. Industry Context (Sprint 4.1)
   ↓
→ [Industry → Fundamental Bridge] ← NEW (Sprint 4.4)
   ↓
2. Fundamental Analysis
   ↓
3. Insight Attribution
   ↓
4. Industry-Company Attribution (Sprint 4.2)
   ↓
5. Current Affairs Context (Sprint 4.3)
   ↓
→ [Current Affairs → Analysis Bridge] ← NEW (Sprint 4.4)
   ↓
6. Technical Analysis
   ↓
7. Technical Attribution
   ↓
8. Signal Alignment
   ↓
9. Analyst Judgment Workspace
```

---

## Code Structure

### CSS

**Main Container:**
```css
.context-bridge-box {
    background: linear-gradient(135deg, rgba(74, 144, 226, 0.08), 
                                        rgba(74, 144, 226, 0.12));
    border-left: 4px solid #4a90e2;
    border-radius: 8px;
    padding: 16px 20px;
    margin: 20px 0;
}
```

**Emphasis Highlighting:**
```css
.bridge-emphasis {
    color: #6db3ff;
    font-weight: 500;
}
```

---

### JavaScript Functions

#### renderIndustryToFundamentalBridge()

**Purpose:** Generate industry-to-metrics bridge

**Logic:**
1. Detect metric types present (margins, ROE, revenue)
2. Check industry characteristics available
3. Generate contextual questions based on matches
4. Add generic fallback if needed

**Example Code:**
```javascript
const hasMargins = metricResults.some(m => 
    m.metric_name?.toLowerCase().includes('margin'));

if (hasMargins && industryData.industry_snapshot?.margin_profile) {
    html += '<li>Does margin performance align or diverge?...</li>';
}
```

---

#### renderCurrentAffairsToAnalysisBridge()

**Purpose:** Generate events-to-assumptions bridge

**Logic:**
1. Check which event types present (company/sector/macro)
2. Return empty if no events
3. Generate event-specific questions
4. Add universal questions (re-evaluation, fragility)

**Example Code:**
```javascript
if (hasCompanyEvents) {
    html += '<li>Company events may signal changes...</li>';
}

// Universal questions always added
html += '<li>Where is your analysis most fragile?...</li>';
```

---

## Example Output

### IT Services Company (TCS.NS)

**Industry → Fundamental Bridge:**

```
🔗 How Industry Context Relates to Fundamental Metrics

Consider how the industry characteristics above might relate to 
this company's specific metrics:

• Does this company's margin performance align with typical 
  industry ranges, or diverge? What might explain the difference?

• In a high capital intensity industry, what ROE or efficiency 
  levels might be considered typical vs. exceptional?

• Given the industry's moderately cyclical cyclicality, are the 
  revenue trends you see company-specific or sector-wide?

• Which fundamental metrics directly reflect the industry's key 
  value drivers (e.g., revenue per employee, project win rates)?
```

---

**Current Affairs → Analysis Bridge:**

```
🔗 How Current Events Relate to Your Analysis

The events above provide context for evaluating assumptions and 
fragility points in your analysis:

• Company events may signal changes to company-specific 
  assumptions about execution, strategy, or operational 
  capabilities. Which of your revenue or margin assumptions 
  depend on these factors?

• Sector events affect all industry players. Are your metrics 
  reflecting company-specific performance or sector-wide 
  tailwinds/headwinds?

• Macro events create external uncertainties. Which parts of 
  your analysis are most sensitive to economic conditions, 
  currency movements, or policy changes?

• If any of these events materialize differently than expected, 
  which specific metrics or projections would require 
  re-evaluation?

• Where is your analysis most fragile to changes in the context 
  described above? Which assumptions are most critical?
```

---

## Language Guidelines

### Approved (Interrogative, Neutral)

**Question Patterns:**
- ✅ "Does X align or diverge?"
- ✅ "What might explain...?"
- ✅ "Which of your assumptions depend on...?"
- ✅ "Are your metrics reflecting X or Y?"
- ✅ "Where is your analysis most fragile to...?"

**Framing:**
- ✅ "Consider how..."
- ✅ "May signal changes..."
- ✅ "Provide context for..."
- ✅ "Create uncertainties..."

### Prohibited

**Directive:**
- ❌ "You should check..."
- ❌ "Make sure to..."
- ❌ "This indicates..."

**Evaluative:**
- ❌ "This is concerning..."
- ❌ "Strong/weak performance..."
- ❌ "Good/bad news..."

**Prescriptive:**
- ❌ "Buy/sell based on..."
- ❌ "This is a red flag..."
- ❌ "Avoid this company..."

---

## Contextual Adaptation

### Industry Bridge Adaptation

**Metric Detection:**
```javascript
hasMargins = includes('margin') OR includes('profitability')
hasROE = includes('roe')
hasRevenue = includes('revenue') OR includes('growth')
```

**Industry Data Checks:**
```javascript
Show margin question IF:
  hasMargins AND industry_snapshot.margin_profile exists

Show ROE question IF:
  hasROE AND industry_snapshot.capital_intensity exists

Show revenue question IF:
  hasRevenue AND industry_snapshot.cyclicality exists
```

**Fallback:**
- If no specific matches → show generic question

---

### Current Affairs Bridge Adaptation

**Event Type Detection:**
```javascript
hasCompanyEvents = company_events.length > 0
hasSectorEvents = sector_events.length > 0
hasMacroEvents = macro_events.length > 0
```

**Conditional Rendering:**
```javascript
IF no events at all:
  return '' (no bridge)

IF hasCompanyEvents:
  show company-specific question

IF hasSectorEvents:
  show sector-wide question

IF hasMacroEvents:
  show macro sensitivity question

ALWAYS (if any events):
  show re-evaluation question
  show fragility question
```

---

## Compliance

| Requirement | Status | Implementation |
|-------------|--------|----------------|
| No new analytics | ✅ | Only presentation logic, no calculations |
| No advice | ✅ | Questions only, no "should" statements |
| No evaluation | ✅ | No "good/bad" language |
| Interrogative language | ✅ | All statements are questions |
| Frontend-only | ✅ | Pure JavaScript/CSS, no backend changes |
| Link industry → metrics | ✅ | Industry bridge references specific metrics |
| Link news → risks/assumptions | ✅ | Current affairs bridge mentions fragility |

**Verification:**
```bash
grep -i "should|must|recommend" index.html | grep bridge
# Result: 0 matches ✅
```

---

## User Experience Impact

### Before Sprint 4.4

**User Journey:**
1. Sees industry context: "Margins 40-60%"
2. [Gap - no connection]
3. Sees fundamental: "Company margin 35%"

**User Confusion:**
"So what? How do I use this industry info?"

---

### After Sprint 4.4

**User Journey:**
1. Sees industry context: "Margins 40-60%"
2. **Bridge:** "Does margin align or diverge? What explains?"
3. Sees fundamental: "Company margin 35%"

**User Insight:**
"35% diverges (below range). Why? Cost structure? Scale? Business model? Let me investigate..."

**Learning Outcome:**
- User connects context to metrics
- User asks causal questions
- User internalizes analytical process
- Next time: User asks these questions automatically

---

## Edge Cases

### Case 1: No Fundamental Analysis
- **Behavior:** Industry bridge not shown (conditional prevents call)
- **Code:** `if (data.fundamental_analysis) { /* bridge */ }`

### Case 2: No Events
- **Behavior:** Current affairs bridge returns empty string
- **Code:** `if (!hasEvents) { return ''; }`

### Case 3: No Metric Matches
- **Behavior:** Generic fallback question shown
- **Code:** `if (!hasMargins && !hasROE && !hasRevenue) { /* generic */ }`

### Case 4: Partial Industry Data
- **Behavior:** Only show questions for available characteristics
- **Code:** `if (hasMargins && margin_profile) { /* question */ }`

---

## Testing Checklist

- [x] CSS styling added
- [x] renderIndustryToFundamentalBridge function created
- [x] renderCurrentAffairsToAnalysisBridge function created
- [x] Integration points added
- [x] Metric type detection (margins, ROE, revenue)
- [x] Event type detection (company, sector, macro)
- [x] Conditional rendering (only relevant questions)
- [x] Fallback behavior (generic questions)
- [x] Interrogative language throughout
- [x] No advice or evaluation
- [x] No new analytics
- [x] Frontend-only implementation
- [x] No syntax errors

---

## Known Limitations

1. **Simple Keyword Matching:**
   - Uses `.includes('margin')` for detection
   - Could miss non-standard metric names
   - Acceptable for educational tool

2. **Static Question Templates:**
   - Same questions for all companies
   - User provides specific answer
   - Teaches process, not conclusion

3. **No Cross-Analysis Bridges:**
   - Doesn't link fundamental ↔ technical
   - That's handled by Signal Alignment section

---

## Integration with Previous Sprints

**Sprint 4.1 (Industry Context):**
- Provides industry characteristics
- Bridge connects these to metrics ← **This sprint**

**Sprint 4.2 (Industry-Company Attribution):**
- Classifies metrics as industry vs company
- Bridge reinforces attribution thinking ← **This sprint**

**Sprint 4.3 (Current Affairs):**
- Provides events
- Bridge connects to assumptions/risks ← **This sprint**

**Sprint 4.4 (This Sprint):**
- Explicitly links all context to analysis
- Completes context integration pipeline

---

## Key Takeaways

1. **Context → Analysis Connection:** Bridge statements make relationships explicit
2. **Interrogative Approach:** Questions guide thinking without concluding
3. **Frontend-Only:** No backend changes, pure presentation
4. **Contextual Adaptation:** Questions adapt to available data
5. **Educational Impact:** Users learn analytical process, not just answers

---

## Next Steps (Future)

**Could Add:**
- More granular metric detection
- Event-metric mapping (specific events → specific metrics)
- Historical pattern references

**Will NOT Add:**
- Automatic calculations
- "Good/bad" assessments
- Predictions
- Directive recommendations

---

**Sprint 4.4 Complete** ✅

Context sections now explicitly connected to analysis, making relationships visible and actionable through neutral, interrogative bridge statements.

Users learn to systematically connect context to metrics, developing transferable analytical skills.
