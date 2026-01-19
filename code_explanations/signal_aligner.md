# Signal Aligner Service

**File:** `app/services/signal_aligner.py`  
**Purpose:** Reconciles fundamental and technical analysis outputs to determine signal alignment, conflicts, and confidence balance.

---

## Overview

The Signal Alignment Engine teaches analysts how to interpret relationships between fundamental and technical analysis. It **does not** provide buy/sell/hold recommendations but rather explains:

- Whether signals agree or conflict
- Which domain carries more weight and why
- Where uncertainty remains

---

## Core Responsibilities

### 1. Domain Stance Determination

**Fundamental Stance:**
- **Bullish:** ≥2 primary drivers AND net impact > 50
- **Bearish:** ≥2 drag factors AND net impact < -30
- **Neutral:** Mixed signals or insufficient data

**Technical Stance:**
- **Bullish:** Uptrend regime OR bullish signals > bearish signals + 1
- **Bearish:** Downtrend regime OR bearish signals > bullish signals + 1
- **Neutral:** Ranging regime or balanced signals

### 2. Confidence Evaluation

**Fundamental Confidence:**
- **High:** ≥3 high-confidence metrics AND avg primary impact > 60
- **Medium:** ≥2 high-confidence metrics OR avg primary impact > 40
- **Low:** Below medium thresholds

**Technical Confidence:**
- **High:** Regime strength > 70 AND signal consensus > 60
- **Medium:** Regime strength > 50 OR signal consensus > 40
- **Low:** Below medium thresholds

### 3. Alignment Classification

Six possible classifications:

1. **aligned_bullish** - Both domains bullish
2. **aligned_bearish** - Both domains bearish
3. **fundamental_led** - Fundamental stronger, technical neutral/weaker
4. **technical_led** - Technical stronger, fundamental neutral/weaker
5. **conflicted** - Opposing stances (bullish vs bearish)
6. **insufficient_data** - Both neutral or too weak to classify

### 4. Signal Identification

**Dominant Signals:**
- Top 5 strongest signals across both domains
- Sorted by absolute impact score
- Represents consensus drivers

**Conflicting Signals:**
- Top 5 drag factors across both domains
- Sorted by most negative impact
- Represents areas of concern

---

## Class: `SignalAligner`

### Main Method: `align_signals()`

**Input:**
```python
{
    'fundamental_analysis': Dict,      # From FundamentalAnalyzer
    'fundamental_attribution': Dict,   # From InsightAttributor (fundamental)
    'technical_analysis': Dict,        # From TechnicalAnalyzer
    'technical_attribution': Dict      # From InsightAttributor (technical)
}
```

**Output:**
```python
{
    'ticker': str,
    'company_name': str,
    'fundamental_stance': str,          # bullish / neutral / bearish
    'technical_stance': str,            # bullish / neutral / bearish
    'fundamental_confidence': str,      # high / medium / low
    'technical_confidence': str,        # high / medium / low
    'alignment_classification': str,    # aligned_bullish / aligned_bearish / etc.
    'dominant_signals': List[Dict],     # Top 5 strongest signals
    'conflicting_signals': List[Dict],  # Top 5 drag factors
    'alignment_summary': str            # Analyst-style paragraph
}
```

---

## Private Methods

### `_determine_fundamental_stance()`
Analyzes fundamental attribution to determine overall stance.

**Logic:**
- Counts primary drivers and drag factors
- Calculates net impact (primary + drag)
- Returns stance based on thresholds

### `_determine_technical_stance()`
Analyzes technical attribution to determine overall stance.

**Logic:**
- Checks regime from technical summary
- Counts bullish vs bearish signals
- Returns stance based on regime and signal balance

### `_evaluate_fundamental_confidence()`
Assesses confidence in fundamental stance.

**Factors:**
- Number of high-confidence metrics
- Average impact of primary drivers
- Data availability

### `_evaluate_technical_confidence()`
Assesses confidence in technical stance.

**Factors:**
- Regime strength
- Signal consensus
- Indicator confirmation

### `_classify_alignment()`
Determines alignment classification between domains.

**Decision Tree:**
1. Check for insufficient data (both neutral)
2. Check for alignment (same stance)
3. Check for conflict (opposing stances)
4. Use confidence to determine leader

### `_identify_dominant_signals()`
Extracts strongest signals from both domains.

**Process:**
- Takes top 3 from fundamental primary drivers
- Takes top 3 from technical primary drivers
- Combines and sorts by absolute impact
- Returns top 5 overall

### `_identify_conflicting_signals()`
Extracts opposing signals from both domains.

**Process:**
- Collects fundamental drag factors
- Collects technical drag factors
- Sorts by most negative impact
- Returns top 5 concerns

### `_generate_alignment_summary()`
Creates analyst-style narrative explanation.

**Structure:**
- Opening statement based on classification
- Dominant signals context
- Conflicting signals context (if present)
- Uncertainty caveat (if low confidence)

---

## Design Philosophy

### Educational Focus
- Teaches analysts how to reconcile conflicting information
- Makes judgment process explicit and explainable
- Avoids making trading decisions

### No Trading Advice
- Does NOT compute buy/sell/hold recommendations
- Does NOT predict future price movements
- Does NOT suggest portfolio actions

### Transparency
- All logic is rule-based and auditable
- Thresholds are explicit and documented
- Reasoning is included in summaries

---

## Integration Example

```python
from app.services.signal_aligner import align_signals

# After running both analysis pipelines
alignment = align_signals(
    fundamental_analysis,
    fundamental_attribution,
    technical_analysis,
    technical_attribution
)

# Display results
print(f"Classification: {alignment['alignment_classification']}")
print(f"Fundamental: {alignment['fundamental_stance']} ({alignment['fundamental_confidence']})")
print(f"Technical: {alignment['technical_stance']} ({alignment['technical_confidence']})")
print(f"\nSummary: {alignment['alignment_summary']}")

# Access dominant signals
for signal in alignment['dominant_signals']:
    print(f"  - [{signal['domain']}] {signal['metric_name']}: {signal['impact_score']}")

# Access conflicting signals
for conflict in alignment['conflicting_signals']:
    print(f"  - [{conflict['domain']}] {conflict['metric_name']}: {conflict['impact_score']}")
```

---

## Thresholds Reference

| Metric | Bullish | Neutral | Bearish |
|--------|---------|---------|---------|
| **Fundamental Net Impact** | > 50 | -30 to 50 | < -30 |
| **Fundamental Primary Drivers** | ≥ 2 | 0-1 | 0 |
| **Fundamental Drag Factors** | 0 | 0-1 | ≥ 2 |
| **Technical Regime** | uptrend | ranging | downtrend |
| **Technical Signal Balance** | bullish > bearish + 1 | balanced | bearish > bullish + 1 |

| Confidence Level | High | Medium | Low |
|-----------------|------|--------|-----|
| **Fundamental** | ≥3 high-conf metrics + avg impact > 60 | ≥2 high-conf OR avg impact > 40 | Below medium |
| **Technical** | Regime strength > 70 + consensus > 60 | Regime strength > 50 OR consensus > 40 | Below medium |

---

## Testing Scenarios

### Scenario 1: Aligned Bullish
- Fundamental: 3 primary drivers, net impact +120
- Technical: Uptrend regime, 4 bullish signals
- Expected: `aligned_bullish` classification

### Scenario 2: Conflicted
- Fundamental: Bearish stance (2 drag factors)
- Technical: Bullish stance (uptrend)
- Expected: `conflicted` classification

### Scenario 3: Fundamental Led
- Fundamental: Bullish with high confidence
- Technical: Neutral with low confidence
- Expected: `fundamental_led` classification

### Scenario 4: Insufficient Data
- Fundamental: Neutral stance
- Technical: Neutral stance
- Expected: `insufficient_data` classification

---

## Limitations

1. **No Predictive Power:** This engine explains current signals, not future outcomes
2. **Rules-Based:** Uses fixed thresholds that may not fit all market conditions
3. **Equal Weighting:** Does not adjust for market regime or sector-specific factors
4. **Snapshot in Time:** Analysis reflects current state, may change rapidly

---

## Future Enhancements

1. **Confidence Weighting:** Dynamically adjust classification thresholds based on confidence
2. **Historical Alignment:** Track alignment over time to identify trend changes
3. **Sector Adjustments:** Customize thresholds for different industries
4. **Risk Metrics:** Add risk-adjusted alignment classifications
5. **Time Horizon Analysis:** Separate short-term vs long-term signal alignment

---

**Last Updated:** January 16, 2026  
**Version:** 1.0  
**Author:** EquityLab Development Team
