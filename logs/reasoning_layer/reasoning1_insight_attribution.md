# Reasoning Layer 1: Insight Attribution Engine - Step Log

## Implementation Steps

### Step 1: Create Service File
- Created `app/services/insight_attributor.py`
- Set up InsightAttributor class
- Added logging configuration

### Step 2: Main Method - attribute_insights()
- Accepts fundamental_results dictionary from FundamentalAnalyzer
- Extracts ticker, company_name, metric_results
- Returns structured attribution dictionary

### Step 3: Impact Score Calculation Method
- Created `_compute_impact_score(metric)` method
- Implements formula: weight × strength × trend × confidence
- Returns metric with impact_score and impact_explanation added

### Step 4: Metric Strength Assessment
- Created `_assess_metric_strength(metric_name, value)` method
- ROE thresholds: >15% (positive), 10-15% (neutral), <10% (negative)
- Revenue Growth thresholds: >10% (positive), 3-10% (neutral), <3% (negative)
- Debt-to-Equity thresholds: <0.5 (positive), 0.5-1.0 (neutral), >1.0 (negative)

### Step 5: Strength Multiplier Logic
- Positive strength: ×1.0
- Neutral strength: ×0.0
- Negative strength: ×-1.0

### Step 6: Trend Modifier Logic
- Improving: ×1.2 (+20% boost)
- Stable: ×1.0 (no change)
- Declining: ×0.8 (-20% penalty)
- Unavailable: ×1.0

### Step 7: Confidence Adjustment Logic
- High (4+ periods): ×1.0
- Medium (2-3 periods): ×0.9 (-10%)
- Low (1 period): ×0.7 (-30%)

### Step 8: Impact Explanation Generator
- Created `_generate_impact_explanation()` method
- Template: direction + weight assessment + strength + trend + confidence
- Example: "ROE has a positive impact (score: 96.0). User assigned high priority..."

### Step 9: Metric Classification Logic
- Primary Drivers: impact_score ≥ 60
- Secondary Contributors: 30 ≤ impact_score < 60
- Drag Factors: impact_score ≤ -30
- Unclassified: -30 < impact_score < 30

### Step 10: Driver Entry Creation
- Created `_create_driver_entry()` method
- Structures entry with metric details + reasoning + classification
- Used for primary_drivers, secondary_contributors, drag_factors lists

### Step 11: Attribution Summary Generator
- Created `_generate_attribution_summary()` method
- Analyst-style paragraph synthesis
- Overall assessment based on net impact score
- Lists top primary drivers and drag factors
- Includes key insight about top driver

### Step 12: Overall Assessment Logic
- Net impact > 50: "strong fundamental characteristics"
- Net impact 0-50: "moderately positive fundamentals"
- Net impact -50 to 0: "mixed fundamental indicators"
- Net impact < -50: "concerning fundamental weakness"

### Step 13: Driver Breakdown Ranking
- Sort scored_metrics by absolute impact score (descending)
- Most impactful metrics appear first (positive or negative)

### Step 14: Empty Attribution Handler
- Created `_create_empty_attribution()` method
- Handles cases with no available metrics
- Returns empty lists with explanatory summary

### Step 15: Convenience Function
- Added `attribute_fundamental_insights()` wrapper function
- Simplifies usage for callers

### Step 16: Example Usage
- Added `__main__` block with example integration
- Shows complete pipeline: fetch → normalize → analyze → attribute
- Demonstrates how to display attribution results

### Step 17: Logging
- INFO: Service initialization, analysis start/completion, classification counts
- WARNING: No metrics available
- All major steps logged for debugging

### Step 18: Documentation
- Created `code_explanations/insight_attribution_engine.md`
- Documented impact score formula with examples
- Documented classification logic and thresholds
- Documented educational value and design decisions
- Included example calculations and outputs

### Step 19: Update Project Log
- Added reasoning1 entry to `logs/project_log.md`
- Documented implementation details, examples, benefits
- Explained integration pattern

## Files Created

1. `app/services/insight_attributor.py` - Main service (549 lines)
2. `code_explanations/insight_attribution_engine.md` - Comprehensive documentation
3. `logs/reasoning_layer/reasoning1_insight_attribution.md` - This file

## Key Features

✅ Impact score calculation (weight × strength × trend × confidence)
✅ Metric classification (primary/secondary/drag)
✅ Human-readable impact explanations
✅ Analyst-style attribution summary
✅ Driver breakdown ranking
✅ Educational transparency
✅ Deterministic reasoning
✅ No re-calculations (analyzes existing results)

## Impact Score Formula

```
impact_score = weight × strength_multiplier × trend_modifier × confidence_adjustment

Where:
- weight: 0-100 (user-assigned)
- strength_multiplier: 1.0 (positive), 0.0 (neutral), -1.0 (negative)
- trend_modifier: 1.2 (improving), 1.0 (stable), 0.8 (declining)
- confidence_adjustment: 1.0 (high), 0.9 (medium), 0.7 (low)
```

## Metric Classification

- **Primary Drivers**: impact_score ≥ 60 (high positive impact)
- **Secondary Contributors**: 30 ≤ impact_score < 60 (moderate impact)
- **Drag Factors**: impact_score ≤ -30 (negative impact)
- **Unclassified**: -30 < impact_score < 30 (minimal impact)

## Output Structure

```python
{
    'ticker': str,
    'company_name': str,
    'driver_breakdown': [
        # Ranked list with impact_score, metric_strength, impact_explanation
    ],
    'primary_drivers': [
        # High positive impact metrics with reasoning
    ],
    'secondary_contributors': [
        # Moderate positive impact metrics
    ],
    'drag_factors': [
        # Negative impact metrics
    ],
    'attribution_summary': str  # Analyst-style paragraph
}
```

## Educational Value

Teaches students:
1. **Prioritization**: Which metrics matter most
2. **Trade-offs**: Balancing competing indicators
3. **Trend Analysis**: Direction of change matters
4. **Data Quality**: Confidence impacts reliability
5. **Causality**: Why analysis reached its conclusion

## Example Impact Scores

**Strong Driver:**
- ROE 18.5%, weight 80, improving, high confidence → 96.0

**Drag Factor:**
- D/E 1.8, weight 60, declining, high confidence → -48.0

**Reduced by Low Confidence:**
- ROE 20%, weight 80, improving, low confidence → 67.2 (vs 96.0)

## Integration Ready

Service is ready for:
- Integration with /run-analysis route
- Addition to JSON response structure
- Frontend attribution display
- What-if analysis features

---

**Reasoning Layer:** 1  
**Component:** Insight Attribution Engine  
**Status:** Complete
