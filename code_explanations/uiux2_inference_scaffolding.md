# Sprint 2.2: Inference Scaffolding Implementation

**Sprint:** 2.2 - Inference Scaffolding  
**Focus:** Help users move from understanding to forming initial judgment  
**Files Modified:** `app/templates/index.html`  
**Date:** 17 January 2026  
**Status:** ✅ Complete

---

## 🎯 Objective

Guide users from analysis comprehension to independent judgment formation **without** providing recommendations or predictions. Add cognitive scaffolding that mirrors how professional analysts think through equity analysis.

---

## 📋 Requirements from uiux2.txt

### Core Principles
1. **NO buy/sell/hold language** - Remain strictly neutral
2. **NO new analytics** - UI/UX changes only
3. **NO backend modifications** - Frontend wording and structure only
4. **Analyst-style thinking** - Professional cognitive patterns

### Implementation Targets
1. **Inference Anchors** - Neutral thinking starting points at end of each major section
2. **Cross-Section Bridges** - Guide users to next logical analysis step
3. **Metric Role Clarity** - Dynamic tags with plain-language explanations
4. **Progressive Disclosure** - Maintain Sprint 2.1 patterns

---

## 🔧 Implementation Details

### 1. New CSS Styles (~50 lines)

#### Inference Anchor Box
```css
.inference-anchor-box {
    background: linear-gradient(135deg, rgba(102, 126, 234, 0.12), rgba(102, 126, 234, 0.06));
    border-left: 4px solid #667eea;
    border-radius: 8px;
    padding: 16px;
    margin: 20px 0;
    font-size: 0.96rem;
    line-height: 1.7;
    color: #e8e8e8;
}

.inference-anchor-box.technical {
    background: linear-gradient(135deg, rgba(23, 162, 184, 0.12), rgba(23, 162, 184, 0.06));
    border-left-color: #17a2b8;
}
```

**Visual Design:**
- Purple gradient for fundamental sections (#667eea)
- Teal gradient for technical sections (#17a2b8)
- Yellow border for signal alignment (#ffc107)
- Prominent but not intrusive (12% opacity gradients)

**Purpose:**
- Provide neutral "next question" prompts
- Mirror professional analyst thinking patterns
- Visible by default (not collapsible)

---

#### Cross-Section Bridge
```css
.cross-section-bridge {
    background: linear-gradient(135deg, rgba(255, 255, 255, 0.06), rgba(255, 255, 255, 0.03));
    border: 1px dashed rgba(255, 255, 255, 0.3);
    border-radius: 8px;
    padding: 14px;
    margin: 24px 0;
    font-size: 0.93rem;
    font-style: italic;
    color: #d0d0d0;
    text-align: center;
}

.cross-section-bridge::before {
    content: "⤵";
    display: block;
    font-size: 1.3rem;
    margin-bottom: 8px;
    opacity: 0.7;
}
```

**Visual Design:**
- Dashed border to suggest "pathway"
- Downward arrow (⤵) to indicate flow
- Center-aligned text
- Italic styling for softer emphasis

**Purpose:**
- Connect sections logically
- Guide cognitive flow
- Suggest next analysis step without prescribing it

---

### 2. Inference Anchors Added to 3 Sections

#### A. Fundamental Analysis Inference Anchor

**Location:** End of `renderFundamentalAnalysis()` function  
**Placement:** After summary section, before cross-section bridge

**Code:**
```javascript
// INFERENCE ANCHOR: Neutral thinking starting point
html += `<div class="inference-anchor-box">`;
html += `<strong>🧠 Inference Anchor:</strong> `;
html += `At this stage, an analyst would ask: Does the business quality justify the current valuation? Are the trends sustainable or cyclical?`;
html += `</div>`;
```

**Reasoning:**
- **"Business quality vs valuation"** - Core fundamental analysis question
- **"Sustainable or cyclical"** - Encourages trend context thinking
- **No predictions** - Purely interrogative framing
- **Analyst-style** - Uses professional language patterns

**User Benefit:**
- Prompts independent valuation judgment
- Encourages comparison thinking
- Sets up technical analysis need

---

#### B. Technical Analysis Inference Anchor

**Location:** End of `renderTechnicalAnalysis()` function  
**Placement:** After technical summary, before cross-section bridge

**Code:**
```javascript
// INFERENCE ANCHOR: Neutral thinking starting point
html += `<div class="inference-anchor-box technical">`;
html += `<strong>🧠 Inference Anchor:</strong> `;
html += `At this stage, an analyst would ask: Is the price action confirming strength or showing divergence? What's the risk/reward profile at current levels?`;
html += `</div>`;
```

**Reasoning:**
- **"Confirming or diverging"** - Classic technical analysis question
- **"Risk/reward profile"** - Objective position sizing consideration
- **No buy/sell language** - Neutral assessment framing
- **Teal theme** - Matches technical section color

**User Benefit:**
- Prompts price action interpretation
- Encourages risk assessment
- Sets up signal alignment need

---

#### C. Signal Alignment Inference Anchor

**Location:** End of `renderSignalAlignment()` function  
**Placement:** After conflicting signals section

**Code:**
```javascript
// INFERENCE ANCHOR: Neutral thinking starting point
html += `<div class="inference-anchor-box" style="border-left-color: #ffc107;">`;
html += `<strong>🧠 Inference Anchor:</strong> `;
html += `An analyst would now weigh: Which signals carry more weight given the current market context? What could change this alignment?`;
html += `</div>`;
```

**Reasoning:**
- **"Which signals carry more weight"** - Encourages prioritization
- **"Current market context"** - Prompts external factor consideration
- **"What could change this"** - Scenario thinking
- **Yellow border** - Distinct from fundamental/technical

**User Benefit:**
- Prompts signal weighting judgment
- Encourages context-dependent thinking
- Promotes scenario analysis

---

### 3. Cross-Section Bridges (2 Added)

#### A. Fundamental → Technical Bridge

**Location:** End of `renderFundamentalAnalysis()` after inference anchor

**Code:**
```javascript
// CROSS-SECTION BRIDGE: Guide to technical confirmation
html += `<div class="cross-section-bridge">`;
html += `The next question analysts ask: Do technical indicators confirm or challenge this fundamental view?`;
html += `</div>`;
```

**Cognitive Flow:**
1. User reads fundamental analysis
2. Forms initial business quality judgment (inference anchor)
3. Sees bridge suggesting technical confirmation
4. Naturally flows to technical section

**Professional Pattern:**
- Fundamental analysts **always** check technicals for confirmation
- Avoids "fundamental-only" bias
- Mirrors institutional workflow

---

#### B. Technical → Signal Alignment Bridge

**Location:** End of `renderTechnicalAnalysis()` after inference anchor

**Code:**
```javascript
// CROSS-SECTION BRIDGE: Guide to alignment and risk
html += `<div class="cross-section-bridge">`;
html += `At this stage, attention usually shifts to: How do fundamental and technical views align? Where are the conflicts?`;
html += `</div>`;
```

**Cognitive Flow:**
1. User reads technical analysis
2. Forms risk/reward assessment (inference anchor)
3. Sees bridge suggesting alignment check
4. Naturally flows to signal alignment section

**Professional Pattern:**
- Technical analysts **always** check fundamental alignment
- Identifies divergence (key risk indicator)
- Mirrors portfolio manager workflow

---

### 4. Dynamic Metric Role Clarity

#### A. Fundamental Metric Cards - Dynamic Tags

**OLD IMPLEMENTATION (Sprint 2.1):**
```javascript
// Hardcoded tags
<span class="metric-tag driver">Primary driver</span>
<span class="metric-tag contributor">Supporting data</span>
```

**NEW IMPLEMENTATION (Sprint 2.2):**
```javascript
// Determine role based on confidence and trend
const isDriver = confidenceLevel === 'high' || confidenceLevel === 'medium';
const isDrag = trendDirection === 'declining' || trendDirection === 'negative';

if (isDriver && !isDrag) {
    detailsContent += `<span class="metric-tag driver">Primary driver</span>`;
    detailsContent += `<p style="margin: 10px 0 0 0; font-size: 0.9rem;">`;
    detailsContent += `This metric has <strong>${confidenceLevel} confidence</strong> and shows a <strong>${trendDirection}</strong> trend, making it a key factor in the overall analysis.`;
    detailsContent += `</p>`;
} else if (isDrag) {
    detailsContent += `<span class="metric-tag drag">Drag factor</span>`;
    detailsContent += `<p style="margin: 10px 0 0 0; font-size: 0.9rem;">`;
    detailsContent += `This metric's <strong>${trendDirection}</strong> trend may offset positive signals elsewhere in the analysis.`;
    detailsContent += `</p>`;
} else {
    detailsContent += `<span class="metric-tag contributor">Supporting contributor</span>`;
    detailsContent += `<p style="margin: 10px 0 0 0; font-size: 0.9rem;">`;
    detailsContent += `This metric provides context with <strong>${confidenceLevel} confidence</strong>, supporting the overall analysis without being a primary driver.`;
    detailsContent += `</p>`;
}
```

**Classification Logic:**

| Condition | Tag | Explanation |
|-----------|-----|-------------|
| `confidence: high/medium` AND `trend: not declining/negative` | **Primary driver** | "High confidence + positive trend = key factor" |
| `trend: declining/negative` | **Drag factor** | "Negative trend offsets positive signals" |
| `confidence: low` OR `neutral trend` | **Supporting contributor** | "Provides context, not dominant" |

**Benefits:**
- Tags change based on actual metric values
- Plain language explains **why** it's classified this way
- Users learn classification logic
- More accurate than hardcoded tags

---

#### B. Attribution Driver Items - Role Explanations

**NEW ADDITION:**
```javascript
// ROLE CLARITY: Explain why it's classified this way
html += `<div style="margin: 10px 0; padding: 10px; background: rgba(255,255,255,0.04); border-radius: 6px; font-size: 0.91rem; color: #c0c0c0;">`;
if (category === 'primary') {
    html += `<strong style="color: #4caf50;">Primary driver:</strong> This metric has a significant impact score (${Math.abs(driver.impact_score).toFixed(1)}) and strongly influences the overall assessment.`;
} else if (category === 'drag') {
    html += `<strong style="color: #ff6b6b;">Drag factor:</strong> This metric's negative influence (impact ${driver.impact_score.toFixed(1)}) offsets positive signals in the analysis.`;
} else {
    html += `<strong style="color: #b0b0b0;">Supporting contributor:</strong> This metric provides context with moderate impact (${Math.abs(driver.impact_score).toFixed(1)}), supporting but not dominating the analysis.`;
}
html += `</div>`;
```

**Explanation Content:**

| Category | Color | Explanation Template |
|----------|-------|---------------------|
| Primary driver | Green (#4caf50) | "Significant impact score (X.X) strongly influences assessment" |
| Drag factor | Red (#ff6b6b) | "Negative influence (impact -X.X) offsets positive signals" |
| Secondary contributor | Gray (#b0b0b0) | "Moderate impact (X.X) supports but doesn't dominate" |

**Benefits:**
- Users see **actual impact scores** in context
- Color-coded for quick scanning
- Plain language explains influence mechanism
- Visible by default (not collapsed)

---

## 🧠 Cognitive Scaffolding Patterns

### Professional Analyst Workflow Mirrored

**Traditional Equity Analysis Flow:**
```
1. Fundamental Analysis
   ↓
   [Valuation judgment]
   ↓
2. Technical Analysis (confirm/challenge fundamental view)
   ↓
   [Risk/reward assessment]
   ↓
3. Signal Alignment (resolve conflicts)
   ↓
   [Position sizing / conviction level]
   ↓
4. Decision
```

**EquityLab Sprint 2.2 Flow:**
```
1. Fundamental Analysis
   ↓
   🧠 Inference Anchor: "Does quality justify valuation?"
   ↓
   ⤵ Bridge: "Do technicals confirm this view?"
   ↓
2. Technical Analysis
   ↓
   🧠 Inference Anchor: "Is price confirming or diverging?"
   ↓
   ⤵ Bridge: "How do views align? Where are conflicts?"
   ↓
3. Signal Alignment
   ↓
   🧠 Inference Anchor: "Which signals carry more weight?"
   ↓
   [User forms independent judgment]
```

**Result:** Users follow professional workflow without explicit instruction

---

### Neutral Framing Techniques

All inference anchors use these linguistic patterns:

| Technique | Example | Purpose |
|-----------|---------|---------|
| **Interrogative framing** | "Does the business quality justify..." | Prompts thinking, doesn't answer |
| **Conditional language** | "An analyst would ask..." | Neutral observer stance |
| **Open-ended questions** | "What could change this alignment?" | Encourages scenario thinking |
| **Professional terminology** | "Risk/reward profile", "market context" | Mirrors institutional language |
| **No directional bias** | "Confirming or showing divergence" | Equal weight to both outcomes |

**Forbidden patterns (never used):**
- ❌ "This suggests buying"
- ❌ "You should consider..."
- ❌ "Strong buy signal"
- ❌ "Recommended action"
- ❌ "Likely to increase"

---

## 📊 Visual Hierarchy Summary

### Inference Anchor Styling
- **Background:** 12% opacity gradient (subtle, not intrusive)
- **Border:** 4px left border (color-coded by section)
- **Typography:** 0.96rem, line-height 1.7 (readable but compact)
- **Icon:** 🧠 brain emoji (consistent identifier)
- **Placement:** End of section (after content, before bridge)

### Cross-Section Bridge Styling
- **Background:** 6% white gradient (lighter than inference anchors)
- **Border:** 1px dashed (suggests pathway, not barrier)
- **Arrow:** ⤵ downward arrow (clear directional cue)
- **Typography:** 0.93rem italic (softer, less authoritative)
- **Alignment:** Center-aligned (visual break between sections)

### Role Clarity Styling
- **Background:** 4% white overlay (very subtle)
- **Typography:** 0.91rem (slightly smaller, supporting detail)
- **Color coding:**
  - Green (#4caf50) for primary drivers
  - Red (#ff6b6b) for drag factors
  - Gray (#b0b0b0) for contributors
- **Placement:** Between "Why this matters" and collapsible details

---

## 🧪 Testing Checklist

### Inference Anchors
- [ ] Fundamental inference anchor appears after summary
- [ ] Technical inference anchor appears after technical summary
- [ ] Signal alignment inference anchor appears after conflicting signals
- [ ] All anchors use 🧠 icon
- [ ] No buy/sell/hold language present
- [ ] Questions are open-ended and neutral

### Cross-Section Bridges
- [ ] Bridge appears between fundamental and technical sections
- [ ] Bridge appears between technical and signal alignment sections
- [ ] ⤵ arrow displays correctly
- [ ] Center alignment works
- [ ] Dashed border visible
- [ ] Italic text renders properly

### Dynamic Metric Roles
- [ ] High confidence metrics tagged as "Primary driver"
- [ ] Declining/negative metrics tagged as "Drag factor"
- [ ] Low confidence metrics tagged as "Supporting contributor"
- [ ] Explanations show actual confidence levels
- [ ] Explanations show actual trend directions
- [ ] Impact scores display correctly in driver role explanations

### Visual Consistency
- [ ] Purple gradient for fundamental inference anchor
- [ ] Teal gradient for technical inference anchor
- [ ] Yellow border for signal alignment inference anchor
- [ ] Color-coded role explanations (green/red/gray)
- [ ] All fonts render consistently
- [ ] Responsive design maintains hierarchy

---

## 📝 Code Quality

### Maintainability
- ✅ New CSS classes follow Sprint 2.1 naming conventions
- ✅ JavaScript logic inline (no new functions needed)
- ✅ Conditional logic clear and documented
- ✅ Consistent formatting across all sections

### Performance
- ✅ No new DOM queries (static HTML generation)
- ✅ No external dependencies
- ✅ Minimal computational overhead (simple conditionals)
- ✅ CSS gradients (GPU-accelerated)

### Backward Compatibility
- ✅ No changes to backend API
- ✅ No changes to JSON response format
- ✅ Graceful fallback if confidence/trend fields missing
- ✅ Works with existing Sprint 2.1 infrastructure

---

## 🔄 Integration with Sprint 2.1

Sprint 2.2 **extends** Sprint 2.1 without modifying its core patterns:

| Sprint 2.1 Feature | Sprint 2.2 Enhancement |
|--------------------|------------------------|
| Progressive disclosure toggles | Maintained unchanged |
| "Why this matters" boxes | Maintained unchanged |
| "How analyst might think" boxes | Maintained unchanged |
| Metric transparency box | **Enhanced:** Now dynamic with explanations |
| Section overviews | Maintained unchanged |
| Key signals lists | Maintained unchanged |

**New Additions Only:**
- Inference anchor boxes (3 new sections)
- Cross-section bridge boxes (2 new sections)
- Dynamic metric role logic
- Role clarity explanations

**Nothing Removed or Refactored**

---

## 📌 Examples of Inference Anchors in Action

### Example 1: Fundamental Analysis
**User sees:**
```
📊 Fundamental Analysis
[metrics and summary displayed]

🧠 Inference Anchor:
At this stage, an analyst would ask: Does the business quality 
justify the current valuation? Are the trends sustainable or cyclical?

⤵
The next question analysts ask: Do technical indicators confirm 
or challenge this fundamental view?
```

**User thinks:**
- "Hmm, ROE is 18% with high confidence, ROCE is 22%"
- "Revenue growth is increasing but margins are declining"
- "Does 18% ROE justify current P/E ratio?"
- "Are these trends cyclical (commodity price driven)?"
- "Let me check if technicals support this..."
- [**Clicks to Technical Analysis**]

---

### Example 2: Technical Analysis
**User sees:**
```
📈 Technical Analysis Overview
[indicators displayed]

🧠 Inference Anchor:
At this stage, an analyst would ask: Is the price action confirming 
strength or showing divergence? What's the risk/reward profile 
at current levels?

⤵
At this stage, attention usually shifts to: How do fundamental 
and technical views align? Where are the conflicts?
```

**User thinks:**
- "RSI shows bullish regime but ADX shows weakening trend"
- "Price is above 50-day MA but volume is declining"
- "Is this divergence (fundamentals strong, technicals weak)?"
- "What's my downside if this breaks support?"
- "Let me check signal alignment..."
- [**Scrolls to Signal Alignment**]

---

### Example 3: Signal Alignment
**User sees:**
```
🎯 Analyst Judgement: Signal Alignment
Alignment: Fundamental Led
[signals displayed]

🧠 Inference Anchor:
An analyst would now weigh: Which signals carry more weight given 
the current market context? What could change this alignment?
```

**User thinks:**
- "Fundamental view is bullish, technical is neutral"
- "In this sector, fundamentals usually lead technicals by 2-3 months"
- "If market sentiment shifts, technicals could catch up"
- "What events could invalidate the fundamental thesis?"
- [**Forms independent judgment**]

---

## 🚀 User Journey Improvement

### Before Sprint 2.2
1. User sees fundamental metrics
2. User sees technical indicators
3. User sees signal alignment
4. **User thinks:** "Okay... so what do I do with this?"
5. **Problem:** No guidance on cognitive next steps

### After Sprint 2.2
1. User sees fundamental metrics
2. **Inference anchor prompts:** "Does quality justify valuation?"
3. **Bridge guides:** "Do technicals confirm this view?"
4. User sees technical indicators
5. **Inference anchor prompts:** "Is price confirming or diverging?"
6. **Bridge guides:** "How do views align?"
7. User sees signal alignment
8. **Inference anchor prompts:** "Which signals carry more weight?"
9. **User outcome:** Forms independent judgment using professional framework

**Result:** Users think like analysts without being told what to think

---

## ✅ Compliance with uiux2.txt

| Requirement | Status | Implementation |
|------------|--------|----------------|
| NO buy/sell/hold language | ✅ | All text reviewed - purely interrogative |
| NO new analytics | ✅ | Only UI/UX changes (rendering logic) |
| NO backend modifications | ✅ | Frontend-only changes |
| Inference anchors (3 sections) | ✅ | Fundamental, Technical, Signal Alignment |
| Cross-section bridges (2 needed) | ✅ | Fundamental→Technical, Technical→Alignment |
| Analyst-style language | ✅ | Professional terminology throughout |
| Neutral thinking starting points | ✅ | Open-ended questions only |
| Dynamic metric role clarity | ✅ | Confidence + trend based classification |
| Simple language explanations | ✅ | Plain language in all role clarity boxes |
| Maintain progressive disclosure | ✅ | Sprint 2.1 patterns preserved |
| Incremental implementation | ✅ | CSS → Anchors → Bridges → Role clarity |
| Documentation per change | ✅ | This document + progress log |

---

## 📏 Metrics for Success

### Qualitative Indicators
1. **User feedback:** "I know what questions to ask now"
2. **Reduced confusion:** Fewer "what does this mean?" questions
3. **Independent judgment:** Users form opinions without asking "should I buy?"

### Quantitative Indicators (Future Tracking)
1. **Time on signal alignment section** - Should increase (users weighing signals)
2. **Scroll pattern** - Should flow F → T → SA (following bridges)
3. **Collapsible toggle rate** - Should remain high (detail exploration)
4. **Help documentation views** - Should decrease (self-explanatory)

---

## 🏁 Summary

**Lines Added:** ~150  
**Lines Modified:** ~50  
**Functions Changed:** 3 core rendering functions  
**New CSS Classes:** 2 (`.inference-anchor-box`, `.cross-section-bridge`)  
**New Logic:** Dynamic metric role classification  

**Impact:**
- Users gain cognitive scaffolding mirroring professional analyst workflow
- Neutral framing maintains non-advisory stance
- Dynamic role explanations teach classification logic
- Cross-section bridges create natural cognitive flow
- Zero backend changes, fully backward compatible

**Status:** ✅ Ready for user testing and feedback
