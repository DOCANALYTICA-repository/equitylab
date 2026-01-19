# Insight Attribution Engine Documentation

## Overview
The Insight Attribution Engine is EquityLab's reasoning layer that explains WHY fundamental analysis arrived at its conclusions by attributing impact to individual metrics. This is the core educational feature that differentiates EquityLab from simple calculators.

## File Location
`app/services/insight_attributor.py`

## Core Philosophy
**Educational Transparency**: Rather than just presenting numbers, this service teaches users about:
- **Prioritization**: Which metrics matter most in this specific analysis
- **Trade-offs**: How competing factors balance each other
- **Causality**: Why the overall assessment is what it is

This makes analysis auditable, understandable, and instructional.

## Architecture

### Class: `InsightAttributor`

A service class that:
1. Accepts output from FundamentalAnalyzer (does NOT re-run calculations)
2. Computes impact scores based on weight, strength, and trend
3. Classifies metrics into drivers, contributors, and drag factors
4. Generates human-readable attribution summary

### Primary Method: `attribute_insights(fundamental_results)`

**Input:**
```python
fundamental_results = {
    'ticker': str,
    'company_name': str,
    'metric_results': [
        {
            'metric_name': str,
            'computed_value': float,
            'unit': str,
            'trend_direction': str,
            'weight_applied': float,
            'confidence_level': str,
            'explanation': str,
            ...
        }
    ],
    'summary': dict
}
```

**Output:**
```python
{
    'ticker': str,
    'company_name': str,
    'driver_breakdown': [
        {
            # All metric fields plus:
            'impact_score': float,
            'impact_explanation': str,
            'metric_strength': str
        }
    ],
    'primary_drivers': [
        {
            'metric_name': str,
            'impact_score': float,
            'computed_value': float,
            'unit': str,
            'trend_direction': str,
            'confidence_level': str,
            'metric_strength': str,
            'weight_applied': float,
            'reasoning': str,
            'classification': 'primary'
        }
    ],
    'secondary_contributors': [...],  # Same structure, classification: 'secondary'
    'drag_factors': [...],             # Same structure, classification: 'drag'
    'attribution_summary': str         # Analyst-style paragraph
}
```

## Impact Score Calculation

The impact score determines how much a metric influences the overall analysis.

### Formula

```
impact_score = weight × strength_multiplier × trend_modifier × confidence_adjustment
```

### Components

#### 1. Weight (0-100)
User-assigned priority from the UI range sliders.

**Example:**
- ROE weight: 80
- Revenue Growth weight: 70
- Debt-to-Equity weight: 60

#### 2. Strength Multiplier

Based on the metric's computed value:

**ROE (Return on Equity):**
- Positive (×1.0): ROE > 15%
- Neutral (×0.0): ROE 10-15%
- Negative (×-1.0): ROE < 10%

**Revenue Growth:**
- Positive (×1.0): Growth > 10%
- Neutral (×0.0): Growth 3-10%
- Negative (×-1.0): Growth < 3%

**Debt-to-Equity:**
- Positive (×1.0): D/E < 0.5 (low leverage)
- Neutral (×0.0): D/E 0.5-1.0
- Negative (×-1.0): D/E > 1.0 (high leverage)

#### 3. Trend Modifier

Amplifies or dampens impact based on trend direction:

- **Improving (×1.2)**: +20% boost
  - Example: Good metric getting better → even more positive impact
  - Example: Bad metric improving → reduces negative impact
  
- **Stable (×1.0)**: No change
  
- **Declining (×0.8)**: -20% penalty
  - Example: Good metric declining → reduces positive impact
  - Example: Bad metric getting worse → more negative impact

#### 4. Confidence Adjustment

Reduces impact when data quality is questionable:

- **High (×1.0)**: 4+ periods of data, full confidence
- **Medium (×0.9)**: 2-3 periods, -10% reduction
- **Low (×0.7)**: 1 period or issues, -30% reduction

### Impact Score Examples

**Example 1: Strong Positive Driver**
```
ROE = 18.5% (positive strength)
Weight = 80
Trend = improving
Confidence = high

impact_score = 80 × 1.0 × 1.2 × 1.0 = 96.0
```

**Example 2: Moderate Contributor**
```
Revenue Growth = 8% (neutral strength)
Weight = 70
Trend = stable
Confidence = medium

impact_score = 70 × 0.0 × 1.0 × 0.9 = 0.0
```
(Neutral strength → zero impact regardless of weight)

**Example 3: Drag Factor**
```
Debt-to-Equity = 1.8 (negative strength)
Weight = 60
Trend = declining
Confidence = high

impact_score = 60 × -1.0 × 0.8 × 1.0 = -48.0
```

**Example 4: Low Confidence Reduces Impact**
```
ROE = 20% (positive strength)
Weight = 80
Trend = improving
Confidence = low

impact_score = 80 × 1.0 × 1.2 × 0.7 = 67.2
(vs 96.0 with high confidence)
```

## Metric Classification

Metrics are classified based on their impact scores:

### Primary Drivers (impact_score ≥ 60)
High positive impact metrics that are the main reasons for a positive assessment.

**Characteristics:**
- High user-assigned weight (70-100)
- Strong performance (positive strength)
- Often improving trend
- High data confidence

**Example:**
```
ROE: 18.5% (excellent)
Weight: 80
Trend: improving
Impact Score: 96.0
→ Primary Driver
```

### Secondary Contributors (30 ≤ impact_score < 60)
Moderate positive impact metrics that support the assessment.

**Characteristics:**
- Moderate weight (40-70)
- Acceptable performance (neutral or positive strength)
- Stable or improving trend
- Medium to high confidence

**Example:**
```
Revenue Growth: 8% (healthy)
Weight: 50
Trend: stable
Impact Score: 42.0
→ Secondary Contributor
```

### Drag Factors (impact_score ≤ -30)
Negative impact metrics that detract from the assessment.

**Characteristics:**
- Any weight
- Weak performance (negative strength)
- Often declining trend
- Any confidence level

**Example:**
```
Debt-to-Equity: 1.8 (high)
Weight: 60
Trend: declining
Impact Score: -48.0
→ Drag Factor
```

### Unclassified (-30 < impact_score < 30)
Metrics with minimal impact on the overall assessment.

**Reasons:**
- Low user weight
- Neutral performance
- Low confidence data
- Offsetting factors (e.g., declining trend on positive metric)

## Impact Explanation Generation

Each metric receives a human-readable impact explanation.

### Template Structure

```
[Metric Name] has a [direction] impact (score: [X.X]).
[Weight assessment].
[Strength assessment].
[Trend amplification].
[Confidence caveat].
```

### Example Explanations

**High Positive Impact:**
```
Return on Equity (ROE) has a positive impact (score: 96.0).
User assigned high priority (weight: 80).
Metric shows strong performance.
Improving trend amplifies positive impact.
```

**Drag Factor:**
```
Debt-to-Equity Ratio has a negative impact (score: -48.0).
User assigned moderate priority (weight: 60).
Metric shows weak performance.
Declining trend creates additional concern.
```

**Low Confidence:**
```
Revenue Growth has a positive impact (score: 42.0).
User assigned moderate priority (weight: 50).
Metric shows acceptable performance.
Low data confidence reduces impact weight.
```

## Attribution Summary

The attribution summary is an analyst-style paragraph that synthesizes the entire analysis.

### Structure

1. **Company name + overall assessment**
2. **Primary drivers** (top 1-2)
3. **Secondary contributors** (if any)
4. **Drag factors** (concerns, if any)
5. **Key insight** (top driver detail)

### Overall Assessment Logic

Based on net impact score (sum of all impact scores):

- **Strong positive (>50)**: "strong fundamental characteristics"
- **Moderately positive (0-50)**: "moderately positive fundamentals"
- **Mixed (-50 to 0)**: "mixed fundamental indicators"
- **Concerning (<-50)**: "concerning fundamental weakness"

### Example Summaries

**Strong Company:**
```
Analysis of Reliance Industries Limited reveals strong fundamental 
characteristics driven primarily by Return on Equity (ROE) and 
Revenue Growth. The ROE metric carries the highest impact (score: 96.0) 
due to its positive performance and improving trend.
```

**Mixed Signals:**
```
Analysis of Company XYZ reveals mixed fundamental indicators with 
Return on Equity (ROE) and Revenue Growth. However, concerns arise 
from Debt-to-Equity Ratio. The ROE metric carries the highest impact 
(score: 67.2) due to its positive performance and improving trend.
```

**Concerning:**
```
Analysis of Company ABC reveals concerning fundamental weakness 
primarily due to Debt-to-Equity Ratio and Revenue Growth. However, 
Return on Equity (ROE) presents a concern. The Debt-to-Equity Ratio 
metric carries the highest impact (score: -65.0) due to its negative 
performance and declining trend.
```

## Integration with Analysis Pipeline

### Current Flow (Build 4)
```
fetch_stock_data()
    ↓
normalize_stock_data()
    ↓
analyze_fundamentals()
    ↓
return results to frontend
```

### Enhanced Flow (with Reasoning Layer)
```
fetch_stock_data()
    ↓
normalize_stock_data()
    ↓
analyze_fundamentals()
    ↓
attribute_fundamental_insights()  ← New
    ↓
return enriched results to frontend
```

### Future Route Integration

```python
# In app/__init__.py /run-analysis route

# Step 3: Run fundamental analysis
fundamental_results = analyze_fundamentals(snapshot, metric_weights)

# Step 4: Attribute insights (NEW)
attribution = attribute_fundamental_insights(fundamental_results)

# Add attribution to response
response_data['fundamental_analysis'] = {
    'metric_results': fundamental_results.get('metric_results', []),
    'summary': fundamental_results.get('summary', {}),
    'attribution': attribution  # NEW
}
```

## Educational Value

### What Students Learn

1. **Prioritization**
   - Not all metrics are equally important
   - User weights determine what to focus on
   - High-weight metrics have more impact

2. **Trade-offs**
   - Strong ROE but high debt → mixed signals
   - How to balance competing indicators
   - Net impact = sum of positive and negative factors

3. **Trend Matters**
   - A good metric declining is concerning
   - A bad metric improving is encouraging
   - Direction of change matters as much as current value

4. **Data Quality**
   - Low confidence reduces reliability
   - More periods = higher confidence
   - Can't make strong conclusions from limited data

5. **Causality**
   - Why did the analysis reach this conclusion?
   - Which metrics drove the decision?
   - What would change the outcome?

## Design Decisions

### 1. Why Not Re-run Calculations?

The attributor analyzes existing results, doesn't duplicate work:
- **Efficiency**: No redundant API calls or processing
- **Consistency**: Attribution matches exact calculations user saw
- **Separation of Concerns**: Analysis vs. reasoning are separate layers

### 2. Why Impact Score Formula?

The formula balances multiple factors:
- **Weight**: User's stated priorities
- **Strength**: Objective performance assessment
- **Trend**: Change over time (momentum)
- **Confidence**: Data quality/reliability

This mirrors real analyst thinking.

### 3. Why Three Classifications?

Primary/Secondary/Drag matches analyst language:
- Clear hierarchy
- Actionable insights
- Educational framework for thinking about drivers

### 4. Why Analyst-Style Summary?

Paragraph format teaches narrative thinking:
- How to tell a story with data
- How to prioritize information
- How to communicate insights concisely

### 5. Why No Buy/Sell Recommendations?

Educational focus, not investment advice:
- Teaches analytical thinking
- Avoids liability
- Encourages independent decision-making

## Error Handling

### No Metrics Available
```python
{
    'attribution_summary': "Insufficient data available to attribute insights..."
}
```

### Unavailable Metrics
Impact score = 0, excluded from classification.

### All Metrics Neutral
May result in empty primary_drivers and drag_factors lists.

## Performance Considerations

### Computational Complexity
- **Time**: O(n) where n = number of metrics (typically 3-5)
- **Space**: O(n) for storing scored metrics
- **Speed**: < 1ms for typical inputs

### No External Calls
- Pure Python computation
- No API calls
- No database queries
- Deterministic output

## Testing Recommendations

### Unit Tests

```python
def test_strong_positive_impact():
    metric = {
        'metric_name': 'ROE',
        'computed_value': 20.0,
        'weight_applied': 80,
        'trend_direction': 'improving',
        'confidence_level': 'high'
    }
    result = attributor._compute_impact_score(metric)
    assert result['impact_score'] > 80
    assert result['metric_strength'] == 'positive'
```

### Integration Tests

```python
def test_full_attribution():
    fundamental_results = analyze_fundamentals(snapshot, weights)
    attribution = attribute_fundamental_insights(fundamental_results)
    
    assert 'driver_breakdown' in attribution
    assert 'attribution_summary' in attribution
    assert len(attribution['driver_breakdown']) > 0
```

### Manual Testing

1. **Strong company**: All positive metrics → primary drivers
2. **Weak company**: All negative metrics → drag factors
3. **Mixed signals**: Some positive, some negative → both drivers and drags
4. **Low weights**: High-performing metrics with low weight → unclassified
5. **Low confidence**: Reduce impact of otherwise strong metrics

## Example Usage

```python
from app.services.data_fetcher import fetch_stock_data
from app.services.data_normalizer import normalize_stock_data
from app.services.fundamental_analyzer import analyze_fundamentals
from app.services.insight_attributor import attribute_fundamental_insights

# Run analysis pipeline
raw_data = fetch_stock_data("RELIANCE.NS")
snapshot = normalize_stock_data(raw_data)
fundamental_results = analyze_fundamentals(snapshot, {
    'roe': 80,
    'revenue_growth': 70,
    'debt_equity': 60
})

# Attribute insights
attribution = attribute_fundamental_insights(fundamental_results)

# Display results
print("Attribution Summary:")
print(attribution['attribution_summary'])
print()

if attribution['primary_drivers']:
    print("Primary Drivers:")
    for driver in attribution['primary_drivers']:
        print(f"  {driver['metric_name']}: {driver['impact_score']:.1f}")
        print(f"    {driver['reasoning']}")
        print()

if attribution['drag_factors']:
    print("Drag Factors:")
    for drag in attribution['drag_factors']:
        print(f"  {drag['metric_name']}: {drag['impact_score']:.1f}")
        print(f"    {drag['reasoning']}")
```

### Example Output

```
Attribution Summary:
Analysis of Reliance Industries Limited reveals strong fundamental 
characteristics driven primarily by Return on Equity (ROE) and 
Revenue Growth. The ROE metric carries the highest impact (score: 96.0) 
due to its positive performance and improving trend.

Primary Drivers:
  Return on Equity (ROE): 96.0
    Return on Equity (ROE) has a positive impact (score: 96.0). 
    User assigned high priority (weight: 80). Metric shows strong 
    performance. Improving trend amplifies positive impact.

  Revenue Growth: 58.8
    Revenue Growth has a positive impact (score: 58.8). User assigned 
    high priority (weight: 70). Metric shows acceptable performance. 
    Stable trend.
```

## Future Enhancements

### Planned Features
1. **Peer Comparison**: Compare impact scores across similar companies
2. **Historical Attribution**: Track how drivers change over time
3. **What-If Analysis**: "What if ROE weight was 100 instead of 80?"
4. **Visualization**: Impact score charts, driver breakdowns
5. **Custom Thresholds**: User-defined strength thresholds
6. **Sector Weights**: Different weight suggestions per industry

### Advanced Features
1. **Multi-Factor Interaction**: Detect synergies between metrics
2. **Outlier Detection**: Flag unusual impact patterns
3. **Sensitivity Analysis**: Show impact score ranges
4. **Narrative Templates**: More sophisticated summary generation
5. **Export**: PDF reports with attribution analysis

---

**Reasoning Layer:** 1  
**Component:** Insight Attribution Engine  
**Created:** 15 January 2026  
**Dependencies:** FundamentalAnalyzer output, logging
