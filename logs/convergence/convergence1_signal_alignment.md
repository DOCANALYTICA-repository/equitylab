# Convergence Step 1 - Signal Alignment Engine

**Date:** January 16, 2026  
**Step:** convergence1.txt  
**Service:** SignalAligner

---

## Implementation Summary

Created a Signal Alignment Engine that reconciles fundamental and technical analysis outputs to teach analysts how to interpret their relationship.

### Files Created

1. **app/services/signal_aligner.py** (600+ lines)
   - SignalAligner class with 8+ methods
   - Stance determination for both domains
   - Confidence evaluation algorithms
   - Alignment classification logic
   - Signal identification (dominant + conflicting)
   - Analyst-style summary generation

2. **code_explanations/signal_aligner.md**
   - Complete service documentation
   - Thresholds reference tables
   - Integration examples
   - Testing scenarios

### Files Modified

1. **app/__init__.py**
   - Added import for `align_signals`
   - Updated step counter logic (+1 step when both analyses selected)
   - Added signal alignment execution after both analyses
   - Added `signal_alignment` to response payload

---

## Core Algorithms

### Stance Determination

**Fundamental:**
```
IF primary_drivers >= 2 AND net_impact > 50:
    stance = bullish
ELIF drag_factors >= 2 AND net_impact < -30:
    stance = bearish
ELSE:
    stance = neutral
```

**Technical:**
```
IF regime == uptrend OR bullish_signals > bearish_signals + 1:
    stance = bullish
ELIF regime == downtrend OR bearish_signals > bullish_signals + 1:
    stance = bearish
ELSE:
    stance = neutral
```

### Confidence Evaluation

**Fundamental:**
- High: ≥3 high-confidence metrics AND avg primary impact > 60
- Medium: ≥2 high-confidence metrics OR avg primary impact > 40
- Low: Below medium thresholds

**Technical:**
- High: Regime strength > 70 AND signal consensus > 60
- Medium: Regime strength > 50 OR signal consensus > 40
- Low: Below medium thresholds

### Alignment Classification

Six classifications:
1. `aligned_bullish` - Both domains bullish
2. `aligned_bearish` - Both domains bearish
3. `fundamental_led` - Fundamental stronger, technical neutral/weaker
4. `technical_led` - Technical stronger, fundamental neutral/weaker
5. `conflicted` - Opposing stances (F:bullish + T:bearish OR F:bearish + T:bullish)
6. `insufficient_data` - Both neutral or low confidence

---

## Output Structure

```json
{
  "ticker": "RELIANCE.NS",
  "company_name": "Reliance Industries",
  "fundamental_stance": "bullish",
  "technical_stance": "neutral",
  "fundamental_confidence": "high",
  "technical_confidence": "medium",
  "alignment_classification": "fundamental_led",
  "dominant_signals": [
    {
      "domain": "fundamental",
      "metric_name": "Return on Equity (ROE)",
      "impact_score": 85.2,
      "reasoning": "ROE has a positive impact..."
    }
  ],
  "conflicting_signals": [
    {
      "domain": "technical",
      "metric_name": "RSI (Relative Strength Index)",
      "impact_score": -42.0,
      "reasoning": "RSI has a negative impact..."
    }
  ],
  "alignment_summary": "The fundamental analysis provides the stronger signal for Reliance Industries. Fundamentals are bullish with high confidence, while technical indicators are neutral with medium confidence. In this scenario, fundamental metrics carry more weight in the overall assessment. The strongest signal comes from fundamental analysis: Return on Equity (ROE). However, 2 drag factors warrant attention, with RSI (Relative Strength Index) being the most significant concern."
}
```

---

## Integration Points

### Flask Route (app/__init__.py)

Signal alignment is automatically triggered when:
1. User selects both fundamental AND technical analysis
2. Both analyses complete successfully
3. Step counter increments: `[7/7] Aligning signals across domains...`

### Response Payload

New section added to `/run-analysis` response:
```json
{
  "status": "success",
  "ticker": "RELIANCE.NS",
  "fundamental_analysis": {...},
  "insight_attribution": {...},
  "technical_analysis": {...},
  "technical_attribution": {...},
  "signal_alignment": {
    "fundamental_stance": "bullish",
    "technical_stance": "neutral",
    "fundamental_confidence": "high",
    "technical_confidence": "medium",
    "alignment_classification": "fundamental_led",
    "dominant_signals": [...],
    "conflicting_signals": [...],
    "alignment_summary": "..."
  }
}
```

---

## Design Philosophy

### Educational Focus
- Teaches how analysts reconcile conflicting information
- Makes judgment process explicit and explainable
- Focuses on signal interpretation, not predictions

### No Trading Advice
- Does NOT compute buy/sell/hold recommendations
- Does NOT predict future price movements
- Does NOT suggest portfolio actions

### Transparency
- All logic is rule-based and auditable
- Thresholds are explicit and documented
- Reasoning is included in summaries

---

## Testing Notes

### Manual Testing Required
1. Run analysis with both fundamental and technical selected
2. Verify signal_alignment appears in response
3. Check alignment_classification matches expected logic
4. Validate alignment_summary is coherent and explains stance difference

### Test Cases
- **Aligned Bullish:** Strong fundamental + uptrend technical
- **Conflicted:** Bullish fundamental + bearish technical
- **Fundamental Led:** Strong fundamental + neutral technical
- **Insufficient Data:** Neutral fundamental + neutral technical

---

## Known Constraints

1. **Fixed Thresholds:** Uses static values that may not fit all market conditions
2. **Equal Domain Weighting:** Does not adjust for market regime
3. **Snapshot Analysis:** Reflects current state only
4. **No Historical Context:** Does not track alignment changes over time

---

## Next Steps

1. Add frontend rendering for signal alignment section
2. Create visual alignment indicator (aligned/conflicted/led)
3. Add confidence gauge visualization
4. Consider adding historical alignment tracking
5. Test with various stock scenarios (growth, value, distressed)

---

**Status:** ✅ Complete  
**Lines of Code:** ~600 (service) + ~350 (docs)  
**Test Status:** Ready for manual testing  
**Frontend Integration:** Pending
