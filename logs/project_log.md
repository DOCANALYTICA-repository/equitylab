# EquityLab Project Log

> **Purpose:** High-level chronicle of EquityLab development milestones  
> **Detailed Documentation:** See `code_explanations/` and layer-specific logs in `logs/`

---

## Project Overview

**EquityLab** is an educational stock analysis platform for Indian markets (NSE) built with Flask and vanilla JavaScript. The platform provides explainable analysis across multiple dimensions: fundamental, technical, and industry comparisons.

**Tech Stack:** Python 3, Flask, Bootstrap 5.3.2, Yahoo Finance API, vanilla JavaScript  
**Architecture:** Service-oriented backend, AJAX-based frontend, multi-analysis pipeline

---

## 14 January 2026: Foundation & Setup

### Flask Application Bootstrap
- **Setup:** Application factory pattern, debug mode, health check endpoint
- **Routes:** Homepage (GET /) and analysis endpoint (POST /run-analysis)
- **UI:** Bootstrap 5.3.2, gradient purple theme, responsive design
- **Form:** Stock ticker input, analysis type checkboxes, metric weight sliders (0-100)
- **AJAX:** Fetch API for async form submission, JSON response display

---

## 15 January 2026: Data Layer

### Data Fetching Service
- **Component:** `app/services/data_fetcher.py` (~200 lines)
- **Capabilities:** Yahoo Finance integration, 2-year historical data, NSE ticker support
- **Features:** Error handling, logging, data validation, comprehensive metadata
- **Output:** Raw data dictionary with prices, financials, technical indicators

### Data Normalization Service
- **Component:** `app/services/data_normalizer.py` (~400 lines)
- **Purpose:** Transform raw Yahoo Finance data into clean, analysis-ready format
- **Features:** Price scaling (Cr to Lakhs), ratio calculations, growth metrics, data validation
- **Output:** Immutable DataSnapshot with normalized metrics

---

## 15 January 2026: Fundamental Analysis

### FundamentalAnalyzer Service
- **Component:** `app/services/fundamental_analyzer.py` (~640 lines)
- **Metrics:** ROE, Revenue Growth, Debt-to-Equity, Free Cash Flow, Price-to-Book
- **Features:** Weighted scoring, confidence assessment, trend analysis, educational explanations
- **Output:** Metric results + summary with quality assessment, strengths, and risks

### Frontend Rendering
- **Component:** `app/templates/index.html` - JavaScript functions
- **Features:** Card-based metric display, trend badges, confidence levels, purple gradient summary
- **Design:** Professional, educational, accessible

---

## 16 January 2026: Reasoning Layer (Attribution)

### Insight Attribution Backend
- **Component:** `app/services/insight_attributor.py` (~550 lines)
- **Purpose:** Explain *why* stock quality is high/low by attributing impact to specific metrics
- **Algorithm:** Weighted impact scoring, statistical thresholds, category assignment
- **Categories:** Primary drivers (>75 impact), Secondary contributors (50-75), Drag factors (<40)
- **Output:** Categorized drivers with impact scores and reasoning

### Attribution Frontend Rendering
- **Component:** `app/templates/index.html` - CSS + JavaScript
- **Design:** Color-coded categories (green/gray/red), impact scores, detailed reasoning
- **Features:** Attribution summary narrative, driver cards with trend/confidence/weight

---

## 16 January 2026: Technical Analysis Layer

### TechnicalAnalyzer Service
- **Component:** `app/services/technical_analyzer.py` (~680 lines)
- **Indicators:** 
  - Moving Averages: 50-day SMA, 200-day SMA, Golden/Death Cross detection
  - RSI: 14-period Relative Strength Index
  - Trend Assessment: 1-day, 5-day, 20-day price changes
- **Regimes:** Bullish, Neutral, Bearish, Uptrend, Downtrend, Sideways
- **Philosophy:** Educational (no buy/sell signals), explainable, deterministic

### Route Integration
- **Component:** `app/__init__.py` - Modified /run-analysis route
- **Features:** 
  - Dynamic step counter (adapts to selected analysis types)
  - Conditional execution (fundamental and/or technical)
  - Data reuse (single fetch feeds both analyses)
  - Graceful degradation (technical failure doesn't abort request)
- **Pipeline Variations:**
  - Fundamental only: [1/4] → [4/4] (fetch → normalize → analyze → attribute)
  - Technical only: [1/3] → [3/3] (fetch → normalize → technical)
  - Both: [1/5] → [5/5] (fetch → normalize → fundamental → attribute → technical)
- **Backward Compatible:** Existing fundamental-only clients unchanged

### Technical Frontend Rendering
- **Component:** `app/templates/index.html` - CSS + JavaScript (~350 lines)
- **Design:** Teal color scheme, regime-based badges (green/amber/red)
- **Features:**
  - Indicator cards with computed values (currency, percentages, RSI)
  - Regime badges (bullish/neutral/bearish)
  - Confidence badges (high/medium/low)
  - Technical summary with teal gradient and key observations
- **Value Formatting:** Currency (₹), percentages (%), RSI (2 decimals), trend capitalization
- **Integration:** Seamlessly integrated into renderResults() function
- **Visual Separation:** Teal theme distinguishes from fundamental (purple) and attribution

### Technical Attribution
- **Component:** Extended `app/services/insight_attributor.py` (~200 lines added)
- **Purpose:** Explain which technical indicators drove the overall technical view
- **Algorithm:** Regime-to-strength mapping (bullish=+1.0, neutral=0.0, bearish=-1.0)
- **Impact Formula:** `base_weight × regime_strength × confidence_modifier`
- **Base Weights:** Moving Averages (70), Trend Assessment (80), RSI (60)
- **Classification:** Same thresholds as fundamental (Primary ≥60, Secondary 30-60, Drag ≤-30)
- **Frontend:** "What Drove the Technical View?" section with color-coded signal attribution
- **Pipeline Update:** Technical now includes attribution step ([4/4] or [6/6] if both analyses)

### Signal Alignment Engine (Convergence Layer)
- **Component:** `app/services/signal_aligner.py` (~600 lines)
- **Purpose:** Reconcile fundamental and technical analysis to explain signal relationships
- **Capabilities:**
  - Domain stance determination (bullish/neutral/bearish for each domain)
  - Confidence evaluation (high/medium/low for each domain)
  - Alignment classification: aligned_bullish, aligned_bearish, fundamental_led, technical_led, conflicted, insufficient_data
  - Dominant signals identification (top 5 across both domains)
  - Conflicting signals identification (top 5 drag factors)
  - Analyst-style alignment summary generation
- **Design Philosophy:** Educational focus, no buy/sell advice, transparent logic
- **Integration:** Automatically triggered when both fundamental AND technical selected
- **Pipeline:** Executes as final step ([7/7] when both analyses selected)
- **Documentation:** Complete guide in `code_explanations/signal_aligner.md`

### Signal Alignment Frontend
- **Component:** `app/templates/index.html` - CSS + JavaScript (~350 lines)
- **Purpose:** Visual rendering of analyst judgment on signal alignment
- **Features:**
  - Color-coded classification badges (6 types: aligned_bullish, aligned_bearish, fundamental_led, technical_led, conflicted, insufficient_data)
  - Stance grid comparing fundamental vs technical (bullish/neutral/bearish + confidence)
  - Alignment summary paragraph (analyst-style explanation)
  - Dominant signals list (green accent, top cross-domain signals)
  - Conflicting signals list (red accent, drag factors)
- **Design:** Purple for fundamental-led, Teal for technical-led, Green for aligned bullish, Red for aligned bearish, Amber for conflicted
- **Bug Fix:** Corrected corrupted `renderTechnicalDriverItem()` function (was mixing driver + analysis code)
- **Documentation:** `code_explanations/signal_alignment_frontend.md`

---

## Current State (16 January 2026)

### ✅ Implemented Features
- **Data Pipeline:** Fetch → Normalize → Multi-analysis
- **Fundamental Analysis:** 5 metrics with weighted scoring and explanations
- **Fundamental Attribution:** Impact-based driver categorization with reasoning
- **Technical Analysis:** Moving averages, RSI, trend assessment (backend + frontend)
- **Technical Attribution:** Signal strength analysis explaining which indicators dominated
- **Signal Alignment (Backend):** Cross-domain reconciliation explaining stance agreement/conflict
- **Signal Alignment (Frontend):** Complete visual rendering with color-coded badges and signal lists
- **Frontend:** Complete rendering for all 5 analysis sections
- **Architecture:** Service-oriented, conditional execution, graceful error handling
- **Visual Design:** Color-coded regimes, professional UI, responsive layout

### 🔄 In Progress
- None (all planned features implemented)

### ❌ Future Enhancements
- **Technical:** Interactive charts, multi-timeframe analysis, more indicators (MACD, Bollinger Bands)
- **Industry:** Sector comparison, peer benchmarking
- **Performance:** Response caching, parallel analysis execution
- **UX:** Streaming responses, chart visualizations, tooltips
- **Data:** Additional fundamental metrics, alternative data sources

---

## Architecture Summary

### Backend Services
```
DataFetcher (200 lines)
    ↓
DataNormalizer (400 lines)
    ↓
┌───────────────────┬─────────────────────┐
│                   │                     │
FundamentalAnalyzer │     TechnicalAnalyzer
(640 lines)         │     (680 lines)
    ↓               │         ↓
InsightAttributor   │     InsightAttributor
(750 lines)         │     (technical mode)
    ↓               │         ↓
└───────────────────┴─────────────────────┘
            ↓
    SignalAligner (600 lines)
            ↓
    JSON Response (10-20 KB)
```

### Frontend Flow
```
User Form Submission
    ↓
AJAX POST /run-analysis
    ↓
renderResults(data)
    ↓
├─ renderFundamentalAnalysis() [purple theme]
├─ renderAttribution() [fundamental - color-coded drivers]
├─ renderTechnicalAnalysis() [teal theme]
├─ renderTechnicalAttribution() [technical - signal attribution]
└─ renderSignalAlignment() [convergence - multi-color badges]
```

### Response Structure
```json
{
  "status": "success",
  "ticker": "RELIANCE.NS",
  "analysis_timestamp": "2026-01-16T...",
  "fundamental_analysis": {
    "metric_results": [...],
    "summary": {...}
  },
  "insight_attribution": {
    "primary_drivers": [...],
    "secondary_contributors": [...],
    "drag_factors": [...],
    "attribution_summary": "..."
  },
  "technical_analysis": {
    "metric_results": [...],
    "summary": {...}
  },
  "technical_attribution": {
    "primary_drivers": [...],
    "secondary_contributors": [...],
    "drag_factors": [...],
    "attribution_summary": "..."
  },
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

## Documentation Structure

### Code Explanations (`code_explanations/`)
- Comprehensive documentation for each service/component
- Design decisions, algorithms, testing strategies
- 10+ detailed markdown files

### Implementation Logs (`logs/`)
- **Project Log:** This file (high-level milestones)
- **Layer Logs:** `logs/fundamental/`, `logs/reasoning_layer/`, `logs/technical/`
- **Step Logs:** Minimal implementation logs for each granular step

---

## Key Design Principles

1. **Explainability First:** Every metric includes educational explanation
2. **No Financial Advice:** No buy/sell signals, purely educational
3. **Service Isolation:** Each analyzer is independent, testable
4. **Graceful Degradation:** Partial failures don't abort entire request
5. **Backward Compatibility:** New features don't break existing clients
6. **Immutable Data:** DataSnapshot pattern ensures consistency
7. **Visual Clarity:** Color-coded categories, clear hierarchy
8. **Accessibility:** Semantic HTML, screen reader support, WCAG AA contrast

---

## Performance Metrics

**Response Times:**
- Data Fetch: 2-5 seconds (Yahoo Finance API)
- Normalization: <100ms
- Fundamental Analysis: <100ms
- Attribution: <5ms
- Technical Analysis: <30ms
- **Total:** ~2-5 seconds (dominated by fetch)

**Response Sizes:**
- Fundamental only: 5-8 KB
- Technical only: 3-5 KB
- Both analyses: 8-13 KB

---

## Testing Coverage

### Manual Testing
- ✅ All analysis type combinations (fundamental/technical/both)
- ✅ Empty states and error conditions
- ✅ Multiple stock tickers (RELIANCE.NS, TCS.NS, INFY.NS)
- ✅ Various metric weights
- ✅ Mobile responsiveness

### Validation
- ✅ XSS protection (escapeHtml)
- ✅ Input sanitization
- ✅ Graceful error handling
- ✅ Backward compatibility

---

**Last Updated:** 16 January 2026  
**Total Lines of Code:** ~6000+  
**Services:** 6 (Fetch, Normalize, Fundamental, Technical, Attribution, SignalAligner)  
**Frontend Components:** 5 renderers (Fundamental, Attribution, Technical, Technical Attribution, Signal Alignment) + form handler
