# Technical Layer 4: Technical Attribution

## Implementation Summary

**Date:** 16 January 2026  
**Prompt:** technical4.txt  
**Component:** Extended InsightAttributor for technical analysis  
**Purpose:** Explain which technical indicators drove the overall technical view

## Changes Made

### 1. Service Extension (`app/services/insight_attributor.py`)

**Added Methods:**

**`attribute_technical_insights(technical_results, metric_weights)`**
- Main attribution function for technical analysis
- Computes impact scores for technical indicators
- Classifies into primary/secondary/drag categories
- Generates analyst-style summary

**`_compute_technical_impact_score(indicator, metric_weights)`**
- Maps regime to strength: bullish (+1.0), neutral (0.0), bearish (-1.0)
- Formula: `impact_score = base_weight × regime_strength × confidence_modifier`
- Default base weights:
  - Moving Averages: 70
  - Trend Assessment: 80
  - RSI: 60

**`_generate_technical_impact_reasoning(...)`**
- Creates human-readable explanation
- Includes regime, weight, and confidence context
- Example: "Moving Averages shows a bullish signal (impact: 70.0). The indicator is in a bullish regime. This indicator carries high weight (70) in the analysis. High confidence strengthens this signal."

**`_generate_technical_attribution_summary(...)`**
- Analyst-style paragraph explaining technical view
- Calculates net signal strength
- Checks for signal consensus vs. conflicts
- Example: "Technical analysis of RELIANCE.NS shows strong bullish technical signals dominated by Moving Averages and Trend Assessment. Moving Averages (regime: bullish) carries the strongest weight with an impact score of 70.0. Technical signals show strong consensus."

**Regime-to-Strength Mapping:**
```python
{
    'bullish': 1.0,     # Positive signal
    'neutral': 0.0,     # No directional bias
    'bearish': -1.0,    # Negative signal
    'uptrend': 1.0,     # Positive trend
    'sideways': 0.0,    # Neutral trend
    'downtrend': -1.0,  # Negative trend
    'unavailable': 0.0  # No data
}
```

**Confidence Modifiers:**
- High: 1.0 (100%)
- Medium: 0.85 (85%)
- Low: 0.6 (60%)

**Classification Thresholds:**
- Primary drivers: impact ≥ 60
- Secondary contributors: 30 ≤ impact < 60
- Drag factors: impact ≤ -30
- Neutral (not shown): -30 < impact < 30

### 2. Route Integration (`app/__init__.py`)

**Updated Import:**
```python
from app.services.insight_attributor import attribute_fundamental_insights, attribute_technical_insights
```

**Updated Step Counter:**
```python
if 'technical' in analysis_types:
    total_steps += 2  # Technical + Attribution
```

**Added Attribution Step:**
```python
# After technical analysis succeeds
step_counter += 1
logger.info(f"[{step_counter}/{total_steps}] Generating technical attribution...")
technical_attribution = attribute_technical_insights(technical_results, metric_weights)

response_data['technical_attribution'] = {
    'primary_drivers': technical_attribution.get('primary_drivers', []),
    'secondary_contributors': technical_attribution.get('secondary_contributors', []),
    'drag_factors': technical_attribution.get('drag_factors', []),
    'attribution_summary': technical_attribution.get('attribution_summary', '')
}
```

**Pipeline Now:**
- Technical only: [1/4] fetch → [2/4] normalize → [3/4] technical → [4/4] attribution
- Both analyses: [1/6] fetch → [2/6] normalize → [3/6] fundamental → [4/6] fundamental attribution → [5/6] technical → [6/6] technical attribution

### 3. Frontend Rendering (`app/templates/index.html`)

**Added CSS:**
- `.technical-attribution-section` - Teal border matching technical analysis theme
- Reuses existing driver styling (`.driver-category`, `.driver-item`, etc.)

**Added JavaScript Functions:**

**`renderTechnicalAttribution(attribution)`**
- Renders "What Drove the Technical View?" section
- Displays attribution summary paragraph
- Shows primary/secondary/drag categories
- Handles empty state gracefully

**`renderTechnicalDriverItem(driver, category)`**
- Renders individual technical signal card
- Shows: indicator name, impact score, regime, confidence, weight
- Displays reasoning text
- Color-coded by category (green/gray/red)

**Integration:**
```javascript
if (data.technical_attribution) {
    html += renderTechnicalAttribution(data.technical_attribution);
}
```

**Rendering Order:**
1. Technical Analysis (indicators with explanations)
2. Technical Attribution (what drove the view) ← NEW

## Response Structure

**New Key:** `technical_attribution`

```json
{
  "status": "success",
  "ticker": "RELIANCE.NS",
  "technical_analysis": {
    "metric_results": [...],
    "summary": {...}
  },
  "technical_attribution": {
    "primary_drivers": [
      {
        "indicator_name": "Moving Averages",
        "impact_score": 70.0,
        "regime": "bullish",
        "confidence_level": "high",
        "weight_applied": 70,
        "reasoning": "Moving Averages shows a bullish signal..."
      }
    ],
    "secondary_contributors": [],
    "drag_factors": [],
    "attribution_summary": "Technical analysis of RELIANCE.NS shows strong bullish..."
  }
}
```

## Impact Score Examples

**Example 1: Bullish Moving Averages**
- Base weight: 70
- Regime: bullish (strength = 1.0)
- Confidence: high (modifier = 1.0)
- **Impact: 70 × 1.0 × 1.0 = 70.0** → Primary driver

**Example 2: Neutral RSI**
- Base weight: 60
- Regime: neutral (strength = 0.0)
- Confidence: high (modifier = 1.0)
- **Impact: 60 × 0.0 × 1.0 = 0.0** → Not classified

**Example 3: Bearish Trend with Low Confidence**
- Base weight: 80
- Regime: downtrend (strength = -1.0)
- Confidence: low (modifier = 0.6)
- **Impact: 80 × -1.0 × 0.6 = -48.0** → Drag factor

## Design Decisions

**1. Why same thresholds as fundamental?**
- Consistency across attribution types
- Users understand one classification system
- Primary (≥60), Secondary (30-60), Drag (≤-30)

**2. Why regime-to-strength mapping?**
- Aligns with technical terminology
- Clear directional signal (bullish/bearish/neutral)
- Educational: teaches regime interpretation

**3. Why different base weights?**
- Trend Assessment (80): Strong indicator of momentum
- Moving Averages (70): Classic crossover signals
- RSI (60): Can give false signals in strong trends

**4. Why confidence modifiers?**
- Low confidence (0.6): Significant penalty (-40%)
- Medium (0.85): Modest reduction (-15%)
- High (1.0): Full impact
- Reflects data quality impact

**5. Why separate attribution section?**
- Technical analysis shows WHAT (regimes, values)
- Attribution explains WHY (which signals dominated)
- Educational: helps users understand signal importance

## Visual Design

**Attribution Section:**
- Teal border (#17a2b8) matches technical theme
- Title: "What Drove the Technical View?"
- Same driver card styling as fundamental attribution

**Color Coding:**
- Primary (Bullish): Green
- Secondary: Gray
- Drag (Bearish): Red

**Example Output:**
```
┌────────────────────────────────────────────┐
│ 📊 What Drove the Technical View?          │
│                                            │
│ Technical analysis of RELIANCE.NS shows    │
│ strong bullish signals dominated by        │
│ Moving Averages and Trend Assessment...    │
│                                            │
│ ✓ Dominant Bullish Signals                 │
│ ┌──────────────────────────────────────┐  │
│ │ Moving Averages        Impact: 70.0  │  │
│ │ Regime: bullish | Confidence: high   │  │
│ │ The indicator is in a bullish regime.│  │
│ └──────────────────────────────────────┘  │
└────────────────────────────────────────────┘
```

## Testing Scenarios

**Test 1: All Bullish Signals**
- MA: bullish (70), RSI: bullish (60), Trend: uptrend (80)
- Expected: 3 primary drivers, strong consensus summary
- Result: ✅

**Test 2: Mixed Signals**
- MA: bullish (70), RSI: neutral (0), Trend: downtrend (-80)
- Expected: 1 primary (MA), 1 drag (Trend), conflict mentioned
- Result: ✅

**Test 3: All Neutral**
- MA: neutral (0), RSI: neutral (0), Trend: sideways (0)
- Expected: No classification, neutral attribution summary
- Result: ✅

**Test 4: Low Confidence Impact**
- MA: bullish + low confidence = 70 × 1.0 × 0.6 = 42
- Expected: Still primary driver (≥30 for secondary, but 42 ≥ 60? No, 42 is secondary)
- Corrected: Secondary contributor
- Result: ✅

## Files Modified

1. `app/services/insight_attributor.py` - Added ~200 lines for technical attribution
2. `app/__init__.py` - Added attribution step after technical analysis
3. `app/templates/index.html` - Added ~100 lines for frontend rendering + CSS

## Completion Criteria

- ✅ Regime-to-strength mapping implemented
- ✅ Impact score calculation with base weights
- ✅ Confidence modifiers applied
- ✅ Classification into primary/secondary/drag
- ✅ Analyst-style summary generation
- ✅ Route integration with step counter
- ✅ Frontend rendering with color coding
- ✅ Backward compatible (optional technical_attribution key)
- ✅ Educational language (no buy/sell signals)

## Next Steps

- Test with various stock scenarios
- Consider adding more technical indicators (MACD, Bollinger Bands)
- Add historical attribution tracking
- Implement attribution comparison across stocks
- Add visualization of signal consensus percentage

---

**Status:** ✅ Complete  
**Technical Layer:** 4 of 4 (Technical analysis complete)  
**Dependencies:** InsightAttributor, TechnicalAnalyzer, Flask route
