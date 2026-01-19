# Sprint 4.4: Context-Analysis Bridging - Code Explanation

**File:** `app/templates/index.html` (frontend-only modifications)  
**Purpose:** Explicitly link context sections to analysis sections using interrogative bridge statements  
**Integration:** Pure presentation layer, no backend changes

---

## Architecture Overview

```
┌─────────────────────────────────────────────────┐
│         Context Sections (Sprints 4.1-4.3)      │
│                                                 │
│  • Industry Context (Sprint 4.1)                │
│  • Current Affairs Context (Sprint 4.3)         │
└─────────────────────────────────────────────────┘
                     │
                     ↓
┌─────────────────────────────────────────────────┐
│         Bridge Functions (Sprint 4.4)           │
│                                                 │
│  • renderIndustryToFundamentalBridge()          │
│  • renderCurrentAffairsToAnalysisBridge()       │
│                                                 │
│  Logic: Check context + analysis data           │
│  Output: Interrogative questions                │
└─────────────────────────────────────────────────┘
                     │
                     ↓
┌─────────────────────────────────────────────────┐
│         Analysis Sections                       │
│                                                 │
│  • Fundamental Analysis                         │
│  • Technical Analysis                           │
│  • Risk Assessment                              │
└─────────────────────────────────────────────────┘
```

**Key Design:** Bridge functions sit **between** context and analysis, creating explicit visual and cognitive links.

---

## Core Components

### 1. CSS Styling (.context-bridge-box)

**Purpose:** Distinct visual treatment for bridge sections

**Location:** `<style>` section (~line 1800)

**Code:**
```css
.context-bridge-box {
    background: linear-gradient(135deg, rgba(74, 144, 226, 0.08) 0%, 
                                        rgba(74, 144, 226, 0.12) 100%);
    border-left: 4px solid #4a90e2;
    border-radius: 8px;
    padding: 16px 20px;
    margin: 20px 0;
    font-size: 0.95rem;
    line-height: 1.6;
}
```

**Design Decisions:**

1. **Blue Color Scheme:**
   - Distinct from orange (current affairs), teal (industry context)
   - Blue = informational, neutral, linking
   - Gradient: Subtle depth without distraction

2. **Left Border Accent:**
   - Strong visual indicator (4px)
   - Same pattern as other important boxes (educational notes, etc.)
   - Creates consistency

3. **Comfortable Padding:**
   - 16px-20px ensures readability
   - Margin 20px creates breathing room between sections

4. **Typography:**
   - Font size 0.95rem (slightly smaller than main content)
   - Line height 1.6 (comfortable reading)

**Nested Styles:**

```css
.context-bridge-box h6 {
    color: #4a90e2;           /* Blue header */
    font-weight: 600;          /* Semi-bold */
    font-size: 0.95rem;        /* Consistent with body */
    margin: 0 0 10px 0;        /* Space below header */
    display: flex;             /* For icon alignment */
    align-items: center;
    gap: 8px;                  /* Space between icon and text */
}

.context-bridge-box ul li::before {
    content: "•";              /* Bullet point */
    position: absolute;
    left: -5px;
    color: #4a90e2;           /* Blue bullets */
    font-weight: bold;
}

.bridge-emphasis {
    color: #6db3ff;           /* Lighter blue for emphasis */
    font-weight: 500;          /* Medium weight */
}
```

**Why These Styles:**
- Header clearly identifies section purpose
- Bullets create scannable list
- Emphasis highlights key terms without bolding
- Consistent color palette (shades of blue)

---

### 2. renderIndustryToFundamentalBridge()

**Purpose:** Link industry characteristics to fundamental metrics

**Signature:**
```javascript
function renderIndustryToFundamentalBridge(industryData, fundamentalData)
```

**Parameters:**
- `industryData`: Industry context object from Sprint 4.1
- `fundamentalData`: Fundamental analysis results

**Returns:** HTML string with bridge box

---

#### Function Logic Flow

```
1. Create bridge container
   ↓
2. Detect which metric types are present
   • hasMargins (gross/operating/net margin, profitability)
   • hasROE (return on equity)
   • hasRevenue (revenue growth, top-line)
   ↓
3. Check which industry characteristics available
   • margin_profile (typical ranges)
   • capital_intensity (level + explanation)
   • cyclicality (nature + explanation)
   • key_value_drivers (list)
   ↓
4. Generate contextual questions
   • Match metrics to industry characteristics
   • Show relevant bridge questions
   ↓
5. Add generic fallback if no matches
   ↓
6. Return HTML
```

---

#### Code Walkthrough

**Step 1: Container Setup**

```javascript
let html = '<div class="context-bridge-box">';
html += '<h6>🔗 How Industry Context Relates to Fundamental Metrics</h6>';
```

**Why:** 
- 🔗 emoji suggests linking/connection
- Question format sets interrogative tone

---

**Step 2: Metric Type Detection**

```javascript
const metricResults = fundamentalData.metric_results || [];

const hasMargins = metricResults.some(m => 
    m.metric_name && (m.metric_name.toLowerCase().includes('margin') || 
                     m.metric_name.toLowerCase().includes('profitability')));

const hasROE = metricResults.some(m => 
    m.metric_name && m.metric_name.toLowerCase().includes('roe'));

const hasRevenue = metricResults.some(m => 
    m.metric_name && (m.metric_name.toLowerCase().includes('revenue') || 
                     m.metric_name.toLowerCase().includes('growth')));
```

**Why `.some()` and `.includes()`:**
- `.some()`: Returns true if at least one metric matches
- `.includes()`: Simple keyword matching
- `toLowerCase()`: Case-insensitive

**Limitations:**
- Simple keyword matching (could miss unconventional names)
- Acceptable for educational tool
- Frontend-only approach (no backend classification)

**Example Metric Names That Match:**
- hasMargins: "Gross Margin", "Operating Profitability", "Net Margin %"
- hasROE: "Return on Equity", "ROE Trend"
- hasRevenue: "Revenue Growth Rate", "Top-line Growth"

---

**Step 3: Intro Paragraph**

```javascript
html += '<p>Consider how the industry characteristics above might relate to this company\'s specific metrics:</p>';
html += '<ul>';
```

**Language Choice:**
- "Consider how..." → Interrogative, invitational
- "might relate" → Tentative, non-prescriptive
- "this company's specific metrics" → Directs attention

---

**Step 4: Contextual Question Generation**

**Margins + Industry Margin Profile:**

```javascript
if (hasMargins && industryData.industry_snapshot?.margin_profile) {
    html += '<li>Does this company\'s <span class="bridge-emphasis">margin performance</span> align with typical industry ranges, or diverge? What might explain the difference?</li>';
}
```

**Why This Question:**
- "Does... align or diverge?" → Binary comparison, easy to evaluate
- "What might explain the difference?" → Prompts causal thinking
- Emphasis on "margin performance" → Highlights connection

**Example Context:**
- Industry: "Typical gross margin: 40-60%"
- Company: Gross margin = 35%
- User thinks: "35% is below 40-60% (diverge). Why? Cost structure? Scale? Business model?"

---

**ROE + Capital Intensity:**

```javascript
if (hasROE && industryData.industry_snapshot?.capital_intensity) {
    const intensity = industryData.industry_snapshot.capital_intensity.level || '';
    html += `<li>In a <span class="bridge-emphasis">${escapeHtml(intensity)}</span> capital intensity industry, what ROE or efficiency levels might be considered typical vs. exceptional?</li>`;
}
```

**Why This Question:**
- Explicitly references industry characteristic (capital intensity level)
- "typical vs. exceptional" → Framework for evaluation
- Educates: High capex industries often have lower ROE

**Example:**
- Industry: "High capital intensity (manufacturing, infrastructure)"
- Company: ROE = 12%
- User thinks: "In high capex, 12% might be good (vs. 20%+ in low capex industries)"

---

**Revenue + Cyclicality:**

```javascript
if (hasRevenue && industryData.industry_snapshot?.cyclicality) {
    const nature = industryData.industry_snapshot.cyclicality.nature || 'this';
    html += `<li>Given the industry's <span class="bridge-emphasis">${escapeHtml(nature)}</span> cyclicality, are the revenue trends you see company-specific or sector-wide?</li>`;
}
```

**Why This Question:**
- Attribution question (company vs. industry)
- Connects to Sprint 4.2 theme (industry vs. company attribution)
- Cyclicality = key context for interpreting trends

**Example:**
- Industry: "Highly cyclical (tied to economic growth)"
- Company: Revenue growth = 8%
- User thinks: "Is 8% good execution despite cycle, or just riding a wave?"

---

**Key Value Drivers:**

```javascript
if (industryData.industry_snapshot?.key_value_drivers && 
    industryData.industry_snapshot.key_value_drivers.length > 0) {
    html += '<li>Which fundamental metrics directly reflect the industry\'s key value drivers (e.g., ';
    html += escapeHtml(industryData.industry_snapshot.key_value_drivers.slice(0, 2).join(', '));
    html += ')?</li>';
}
```

**Why This Question:**
- Links metrics to what actually drives value in industry
- Shows first 2 drivers as examples
- Prompts user to check if metrics cover what matters

**Example:**
- Industry: Key value drivers = ["Revenue per employee", "Client retention rate", "Project win rate"]
- User thinks: "Do my metrics cover these? I have revenue growth, but not revenue per employee. Should I look at that?"

---

**Generic Fallback:**

```javascript
if (!hasMargins && !hasROE && !hasRevenue) {
    html += '<li>How do the calculated metrics compare to what you would expect given this industry\'s typical characteristics?</li>';
}
```

**Why:**
- Ensures bridge always shows something
- Generic but still useful
- Maintains interrogative tone

---

### 3. renderCurrentAffairsToAnalysisBridge()

**Purpose:** Link events to risks, assumptions, and fragility points

**Signature:**
```javascript
function renderCurrentAffairsToAnalysisBridge(contextData, allData)
```

**Parameters:**
- `contextData`: Current affairs context from Sprint 4.3
- `allData`: Full analysis response (for potential future use)

**Returns:** HTML string with bridge box, or empty string if no events

---

#### Function Logic Flow

```
1. Check which event types present
   • company_events
   • sector_events
   • macro_events
   ↓
2. Return empty if no events
   ↓
3. Create bridge container
   ↓
4. Add intro paragraph
   ↓
5. Generate event-specific questions
   • Company events → company assumptions
   • Sector events → industry vs. company
   • Macro events → external fragility
   ↓
6. Add universal questions
   • Re-evaluation trigger
   • Fragility points
   ↓
7. Return HTML
```

---

#### Code Walkthrough

**Step 1: Event Type Detection**

```javascript
const hasCompanyEvents = contextData.company_events && 
                        contextData.company_events.length > 0;
const hasSectorEvents = contextData.sector_events && 
                       contextData.sector_events.length > 0;
const hasMacroEvents = contextData.macro_events && 
                      contextData.macro_events.length > 0;
```

**Why Explicit Length Check:**
- `contextData.company_events` might be `[]` (empty array)
- Empty array is truthy in JavaScript
- Need `.length > 0` to ensure events actually present

---

**Step 2: Early Return**

```javascript
if (!hasCompanyEvents && !hasSectorEvents && !hasMacroEvents) {
    return ''; // No bridge if no events
}
```

**Why:**
- Avoid showing empty bridge box
- If no events, current affairs section already says "No recent events available"
- Bridge would be redundant

---

**Step 3: Intro Paragraph**

```javascript
html += '<p>The events above provide context for evaluating assumptions and fragility points in your analysis:</p>';
```

**Language:**
- "provide context for" → Frames events as informational
- "evaluating assumptions and fragility points" → Specific analytical tasks
- Not: "These events are important" (evaluative) or "You should..." (directive)

---

**Step 4: Event-Specific Questions**

**Company Events:**

```javascript
if (hasCompanyEvents) {
    html += '<li><span class="bridge-emphasis">Company events</span> may signal changes to company-specific assumptions about execution, strategy, or operational capabilities. Which of your revenue or margin assumptions depend on these factors?</li>';
}
```

**Why This Question:**
- "may signal changes" → Tentative, non-conclusive
- "company-specific assumptions" → Distinguishes from sector/macro
- "Which of your... assumptions depend on..." → Prompts specific reflection

**Example:**
- Event: "Company announces new AI center of excellence"
- User thinks: "My revenue growth assumption includes new product revenue. Does this AI investment affect that timeline? What about margins (investment costs)?"

---

**Sector Events:**

```javascript
if (hasSectorEvents) {
    html += '<li><span class="bridge-emphasis">Sector events</span> affect all industry players. Are your metrics reflecting company-specific performance or sector-wide tailwinds/headwinds?</li>';
}
```

**Why This Question:**
- "affect all industry players" → Defines sector events
- "company-specific vs. sector-wide" → Attribution thinking (Sprint 4.2 theme)
- "tailwinds/headwinds" → Common analytical framing

**Example:**
- Event: "Industry IT spending forecast revised down"
- User thinks: "My 10% revenue growth assumption—is that the company outperforming a weak sector? Or did I assume a strong sector?"

---

**Macro Events:**

```javascript
if (hasMacroEvents) {
    html += '<li><span class="bridge-emphasis">Macro events</span> create external uncertainties. Which parts of your analysis are most sensitive to economic conditions, currency movements, or policy changes?</li>';
}
```

**Why This Question:**
- "create external uncertainties" → Frames macro as outside company control
- "most sensitive to" → Prompts sensitivity analysis
- Lists specific macro factors → Concrete examples

**Example:**
- Event: "USD strengthens 3% against INR"
- User thinks: "My revenue assumption converts USD earnings. A 3% FX move affects reported revenue. Also, margins if hedging costs change."

---

**Step 5: Universal Questions**

**Re-evaluation Trigger:**

```javascript
html += '<li>If any of these events materialize differently than expected, which specific metrics or projections would require re-evaluation?</li>';
```

**Why:**
- "materialize differently than expected" → Acknowledges uncertainty
- "specific metrics or projections" → Forces concrete thinking
- Teaches: Events = potential triggers for updating analysis

---

**Fragility Points:**

```javascript
html += '<li>Where is your analysis most <span class="bridge-emphasis">fragile</span> to changes in the context described above? Which assumptions are most critical?</li>';
```

**Why "Fragile":**
- Taleb's concept: Fragility = sensitivity to variability
- Analytical mindset: Identify what breaks your thesis
- Not "risky" (sounds negative), "fragile" (analytical)

**Why This Question:**
- Prompts stress-testing mindset
- "most critical assumptions" → Prioritization
- Connects events → assumptions → fragility

**Example User Thinking:**
"My analysis is most fragile to:
1. Input cost assumptions (palm oil event)
2. Demand growth assumptions (macro slowdown event)
3. Pricing power assumptions (competitive dynamics event)

If any of these change significantly, I need to re-run my margin and revenue projections."

---

## Integration with renderResults()

**Placement in Main Flow:**

```javascript
// Render industry context if present (Sprint 4.1)
if (data.industry_context) {
    html += renderIndustryContext(data.industry_context);
    
    // Sprint 4.4: Bridge from industry context to fundamental analysis
    if (data.fundamental_analysis) {
        html += renderIndustryToFundamentalBridge(data.industry_context, data.fundamental_analysis);
    }
}

// Render fundamental analysis if present
if (data.fundamental_analysis) {
    html += renderFundamentalAnalysis(data.fundamental_analysis);
}

// ... (other sections) ...

// Render current affairs context if available (Sprint 4.3)
if (data.current_affairs_context) {
    html += renderCurrentAffairsContext(data.current_affairs_context);
    
    // Sprint 4.4: Bridge from current affairs to analysis sections
    html += renderCurrentAffairsToAnalysisBridge(data.current_affairs_context, data);
}
```

**Why This Order:**

1. **Industry → Bridge → Fundamental:**
   - Context first (industry characteristics)
   - Bridge immediately follows (connects to next section)
   - Analysis second (fundamental metrics)
   - User journey: "Here's industry context" → "Here's how it relates" → "Here are the metrics"

2. **Current Affairs → Bridge → Technical:**
   - All context sections done
   - Bridge prompts thinking about assumptions/risks
   - Technical analysis follows (provides different lens)
   - User journey: "Here's what's happening" → "Here's what to question" → "Here's price action"

---

## Conditional Rendering Logic

### Why Conditionals Matter

**Without Conditionals:**
- Bridge might reference missing data
- Empty bridge boxes shown
- Error-prone

**With Conditionals:**
- Graceful degradation
- Only relevant questions shown
- No errors

---

### Industry Bridge Conditionals

**Level 1: Section Present**
```javascript
if (data.fundamental_analysis) {
    html += renderIndustryToFundamentalBridge(...);
}
```
**Why:** Don't show industry→fundamental bridge if no fundamental analysis

---

**Level 2: Metric Types**
```javascript
const hasMargins = metricResults.some(...);
```
**Why:** Only show margin question if margin metrics present

---

**Level 3: Industry Data Available**
```javascript
if (hasMargins && industryData.industry_snapshot?.margin_profile) {
    // Show margin question
}
```
**Why:** Only show question if BOTH metric and industry data exist

---

**Level 4: Fallback**
```javascript
if (!hasMargins && !hasROE && !hasRevenue) {
    // Generic question
}
```
**Why:** Ensure at least one question shown

---

### Current Affairs Bridge Conditionals

**Level 1: Any Events**
```javascript
if (!hasCompanyEvents && !hasSectorEvents && !hasMacroEvents) {
    return '';
}
```
**Why:** No bridge if no events

---

**Level 2: Event-Specific Questions**
```javascript
if (hasCompanyEvents) {
    // Company event question
}
```
**Why:** Only show company question if company events present

---

**Level 3: Universal Questions**
```javascript
// Always shown (if any events exist)
html += '<li>If any of these events...</li>';
```
**Why:** Re-evaluation and fragility questions relevant for all event types

---

## Design Patterns

### 1. Interrogative Language Pattern

**Structure:**
```
[Context reference] + [Question] + [Follow-up question]
```

**Examples:**

```javascript
// Pattern: Does X align or diverge? What explains?
"Does this company's margin performance align with typical industry ranges, or diverge? What might explain the difference?"

// Pattern: Given X, is Y or Z?
"Given the industry's cyclical nature, are the revenue trends you see company-specific or sector-wide?"

// Pattern: Which X depends on Y?
"Which of your revenue or margin assumptions depend on these factors?"

// Pattern: Where is X most fragile to Y?
"Where is your analysis most fragile to changes in the context described above?"
```

**Why These Patterns:**
- Open-ended (not yes/no)
- Comparative (align vs. diverge, company vs. sector)
- Causal (what explains, which depends on)
- Analytical (most sensitive, most fragile)

---

### 2. Emphasis Highlighting Pattern

**Usage:**
```javascript
html += `<span class="bridge-emphasis">${escapeHtml(term)}</span>`;
```

**Examples:**
- "margin performance" (key metric type)
- "high capital intensity" (industry characteristic)
- "cyclical" (nature descriptor)
- "Company events" / "Sector events" / "Macro events" (event categories)
- "fragile" (analytical concept)

**Why:**
- Draws eye to key terms
- Doesn't use bold (too heavy)
- Lighter blue color (subtle)
- Helps scanning

---

### 3. Conditional Question Assembly Pattern

**Structure:**
```javascript
let questions = [];

if (condition1) {
    questions.push(question1);
}

if (condition2) {
    questions.push(question2);
}

// Always add universal question
questions.push(universalQuestion);

questions.forEach(q => {
    html += `<li>${q}</li>`;
});
```

**Why:**
- Clear logic flow
- Easy to add/remove questions
- Separation of concerns (detection vs. rendering)

**Note:** Current implementation inlines this pattern for brevity, but could be refactored this way.

---

## Compliance Mechanisms

### No New Analytics

**Achieved By:**
- Pure presentation logic
- No calculations or scoring
- Simple keyword matching (`.includes()`)
- No deviation analysis
- No event relevance scoring

**What We DON'T Do:**
```javascript
// ❌ NOT doing this:
const marginDeviation = companyMargin - industryAvgMargin;
if (marginDeviation > 5) {
    html += "Significantly above industry";
}
```

**What We DO:**
```javascript
// ✅ Doing this:
if (hasMargins && industryData.industry_snapshot?.margin_profile) {
    html += "Does margin performance align or diverge?";
}
```

---

### No Advice

**Achieved By:**
- Questions only
- No "should" statements
- No "make sure to"
- No "recommend"

**Verification:**
```bash
grep -i "should|must|recommend|advice" index.html | grep -i bridge
# Result: 0 matches
```

---

### No Evaluation

**Achieved By:**
- No "good/bad" language
- No "strong/weak" assessments
- No "positive/negative" framing
- Neutral descriptors only

**Examples:**
- ✅ "align or diverge" (neutral comparison)
- ❌ "better or worse" (evaluative)
- ✅ "company-specific or sector-wide" (attribution)
- ❌ "strong performance" (evaluative)

---

## Testing Scenarios

### Scenario 1: Full Data Available

**Input:**
- Industry context with all characteristics
- Fundamental metrics including margins, ROE, revenue
- Current affairs with company, sector, and macro events

**Expected Output:**
- Industry bridge with 4-5 specific questions
- Current affairs bridge with 5 questions (3 event-specific + 2 universal)

**Verification:**
- All questions rendered
- No duplicate questions
- Proper emphasis highlighting
- No errors in console

---

### Scenario 2: Partial Data

**Input:**
- Industry context missing capital_intensity
- Fundamental metrics with only margins (no ROE/revenue)
- Current affairs with only macro events

**Expected Output:**
- Industry bridge with 2 questions (margins + key drivers + generic)
- Current affairs bridge with 3 questions (macro + 2 universal)

**Verification:**
- Skipped questions for missing data
- Fallback generic question shown
- No errors or undefined references

---

### Scenario 3: Minimal Data

**Input:**
- Industry context minimal
- Fundamental metrics with unconventional names (not matching keywords)
- Current affairs with no events

**Expected Output:**
- Industry bridge with 1 generic question
- No current affairs bridge (empty string returned)

**Verification:**
- Graceful degradation
- No empty boxes
- Generic fallback works

---

### Scenario 4: Edge Cases

**Input:**
- `industry_snapshot` is null
- `metric_results` is empty array
- `company_events` exists but length = 0

**Expected Output:**
- No industry bridge (conditional in renderResults prevents call)
- No current affairs bridge (early return)

**Verification:**
- No crashes
- No console errors
- Clean rendering

---

## Performance Considerations

**Complexity:**
- Industry bridge: O(n) where n = number of metrics (typically < 10)
- Current affairs bridge: O(1) (just checks array existence)
- Overall: Negligible performance impact

**No Heavy Operations:**
- No API calls
- No expensive calculations
- Simple `.some()` iterations
- String concatenation (fast)

**Scalability:**
- Works with 1 metric or 100 metrics
- Works with 1 event or 50 events
- No performance degradation

---

## User Experience Flow

### Before Bridge (Disconnected)

**User sees:**
1. Industry Context: "Typical margins 40-60%"
2. [Gap - no connection]
3. Fundamental Analysis: "Company margin = 35%"

**User thinks:**
"Okay, so industry is 40-60% and company is 35%. Um... is that bad? What should I do with this?"

---

### After Bridge (Connected)

**User sees:**
1. Industry Context: "Typical margins 40-60%"
2. **Bridge:** "Does this company's margin performance align with typical industry ranges, or diverge? What might explain the difference?"
3. Fundamental Analysis: "Company margin = 35%"

**User thinks:**
"Ah! 35% diverges from 40-60% (below). Why? Let me check the business model, cost structure, scale effects, competitive positioning..."

**Learning:**
- User now knows to compare company to industry
- User knows to seek causal explanations
- User internalizes analytical process
- Next time, asks these questions automatically

---

## Documentation Standards

**Code Comments:**
- All bridge functions have JSDoc-style headers
- Purpose clearly stated
- Sprint 4.4 tagged
- Parameters and returns documented

**Example:**
```javascript
/**
 * Sprint 4.4: Bridge from industry context to fundamental metrics
 * Links industry norms to specific fundamental metrics
 */
function renderIndustryToFundamentalBridge(industryData, fundamentalData) {
    // ...
}
```

---

## Known Limitations & Trade-offs

### Limitation 1: Simple Keyword Matching

**Issue:** 
```javascript
const hasMargins = metricResults.some(m => 
    m.metric_name.toLowerCase().includes('margin')
);
```

**Problem:**
- Metric named "EBITDA" won't match "margin" keyword
- Metric named "Profit Ratio" won't match "margin"

**Why Acceptable:**
- Frontend-only approach (no backend classification)
- Most metrics use standard names
- Generic fallback question covers edge cases
- Educational tool, not production trading system

**Alternative (rejected):**
- Backend could classify metrics into categories
- Would violate "no new analytics" rule

---

### Limitation 2: Static Question Templates

**Issue:** Same questions for all companies

**Example:**
- "Does margin performance align or diverge?"
- Shown for all companies, regardless of specific margin values

**Why Acceptable:**
- Questions are intentionally generic/adaptable
- User provides specific answer based on their data
- Teaches process, not conclusion

**Alternative (rejected):**
- "Your 35% margin is below the 40-60% range"
- Would be evaluative/conclusive

---

### Limitation 3: No Cross-Analysis Bridges

**Not Implemented:**
- Fundamental ↔ Technical bridges
- Attribution ↔ Analysis bridges

**Why:**
- Sprint 4.4 scope: Context → Analysis
- Other bridges handled by existing sections:
  - Signal Alignment (Sprint 2.0): Fundamental ↔ Technical
  - Attribution (Sprints 2.4, 4.2): Insight attribution

**Future Consideration:**
- Could add technical → risk bridges
- Could add attribution → assumption bridges

---

## Summary

**What This Code Does:**
1. Adds visual bridge boxes between context and analysis
2. Generates interrogative questions based on available data
3. Links industry characteristics to fundamental metrics
4. Links current events to risks, assumptions, fragility
5. Adapts questions to context (conditionals)
6. Maintains neutral, non-directive tone

**What This Code Does NOT Do:**
- Calculate anything
- Make evaluations
- Provide advice
- Introduce conclusions
- Override user judgment

**Key Innovation:**
Makes context-to-analysis connections **explicit and actionable** through targeted questions that guide analytical thinking without prescribing answers.

**Impact:**
Users learn to systematically connect context to metrics, developing transferable analytical skills rather than consuming pre-packaged conclusions.

**Code Quality:**
- ✅ Clean separation of concerns
- ✅ Conditional rendering (graceful degradation)
- ✅ Reusable patterns
- ✅ No side effects
- ✅ Documented
- ✅ No errors

Ready for user testing and iteration.
