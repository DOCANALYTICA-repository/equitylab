/**
 * EquityLab - Data Extraction Helpers
 * Extract and process analysis data for rendering
 */

/**
 * Extract dominant signals from analysis data
 */
function getDominantSignals(data) {
    const signals = [];
    
    // From signal alignment dominant signals
    if (data.signal_alignment && data.signal_alignment.dominant_signals) {
        data.signal_alignment.dominant_signals.slice(0, 2).forEach(signal => {
            signals.push({
                name: signal.metric_name || 'Unknown metric',
                reason: `High impact in ${signal.domain || 'analysis'} (${Math.abs(signal.impact_score || 0).toFixed(1)})`
            });
        });
    }
    
    // Fallback: use high-confidence fundamental metrics
    if (signals.length === 0 && data.fundamental_analysis && data.fundamental_analysis.metric_results) {
        data.fundamental_analysis.metric_results
            .filter(m => m.confidence_level === 'high' || m.confidence_level === 'medium')
            .slice(0, 2)
            .forEach(metric => {
                signals.push({
                    name: metric.metric_name || 'Unknown',
                    reason: `${metric.trend_direction || 'stable'} trend with ${metric.confidence_level || 'low'} confidence`
                });
            });
    }
    
    return signals;
}

/**
 * Extract conflicts and risk factors
 */
function getConflictsAndRisks(data) {
    const conflicts = [];
    
    // From signal alignment conflicting signals
    if (data.signal_alignment && data.signal_alignment.conflicting_signals) {
        data.signal_alignment.conflicting_signals.slice(0, 2).forEach(signal => {
            conflicts.push(`${signal.metric_name || 'Signal'} shows divergence from dominant view`);
        });
    }
    
    // From fundamental risks
    if (data.fundamental_analysis && data.fundamental_analysis.summary && data.fundamental_analysis.summary.key_risks) {
        const risks = data.fundamental_analysis.summary.key_risks.slice(0, 1);
        conflicts.push(...risks);
    }
    
    // From attribution drag factors
    if (data.insight_attribution && data.insight_attribution.drag_factors && data.insight_attribution.drag_factors.length > 0) {
        const topDrag = data.insight_attribution.drag_factors[0];
        if (topDrag.metric_name) {
            conflicts.push(`${topDrag.metric_name} acts as offsetting factor`);
        }
    }
    
    return conflicts;
}

/**
 * Determine balance of evidence (fundamental vs technical vs mixed)
 */
function getEvidenceBalance(data) {
    if (!data.signal_alignment) {
        return 'Insufficient data for balance assessment';
    }
    
    const alignment = data.signal_alignment;
    const classification = alignment.alignment_classification || '';
    
    if (classification.includes('fundamental_led')) {
        return 'Fundamentals dominant — technical signals weaker or lagging';
    } else if (classification.includes('technical_led')) {
        return 'Technicals dominant — fundamental signals weaker or slower';
    } else if (classification.includes('aligned_bullish')) {
        return 'Aligned bullish — both fundamental and technical signals agree';
    } else if (classification.includes('aligned_bearish')) {
        return 'Aligned bearish — both fundamental and technical signals agree';
    } else if (classification.includes('conflicted')) {
        return 'Mixed — fundamental and technical signals in conflict';
    } else {
        return 'Neutral — signals are balanced or inconclusive';
    }
}

/**
 * Assess overall confidence level
 */
function getOverallConfidence(data) {
    let highConfCount = 0;
    let lowConfCount = 0;
    let totalMetrics = 0;
    
    // Count fundamental confidence levels
    if (data.fundamental_analysis && data.fundamental_analysis.metric_results) {
        data.fundamental_analysis.metric_results.forEach(metric => {
            totalMetrics++;
            if (metric.confidence_level === 'high') highConfCount++;
            if (metric.confidence_level === 'low') lowConfCount++;
        });
    }
    
    // Count technical confidence levels
    if (data.technical_analysis && data.technical_analysis.metric_results) {
        data.technical_analysis.metric_results.forEach(indicator => {
            totalMetrics++;
            if (indicator.confidence_level === 'high') highConfCount++;
            if (indicator.confidence_level === 'low') lowConfCount++;
        });
    }
    
    // Assess based on signal alignment confidence
    const fundConf = data.signal_alignment?.fundamental_confidence || 'low';
    const techConf = data.signal_alignment?.technical_confidence || 'low';
    
    if (fundConf === 'high' && techConf === 'high') {
        return 'High — both fundamental and technical views have strong confidence';
    } else if (fundConf === 'high' || techConf === 'high') {
        return 'Medium — one domain shows high confidence, other is uncertain';
    } else if (lowConfCount > highConfCount) {
        return 'Low — majority of signals have low confidence or data limitations';
    } else {
        return 'Medium — mixed confidence across signals, exercise caution';
    }
}

/**
 * Generate scenario questions dynamically based on analysis data
 */
function generateScenarioQuestions(data) {
    const questions = [];
    
    // Question 1: Based on alignment
    if (data.signal_alignment) {
        const alignment = data.signal_alignment.alignment_classification || '';
        if (alignment.includes('fundamental_led')) {
            questions.push('If price momentum reverses while fundamentals remain strong, how would that affect your view?');
        } else if (alignment.includes('technical_led')) {
            questions.push('If fundamental metrics deteriorate while technicals stay bullish, which signal would you trust?');
        } else if (alignment.includes('aligned')) {
            questions.push('What could break this alignment? Which domain is more vulnerable to change?');
        } else {
            questions.push('Given the conflicting signals, what new information would tip the balance?');
        }
    }
    
    // Question 2: Based on fundamental trends
    if (data.fundamental_analysis && data.fundamental_analysis.metric_results && data.fundamental_analysis.metric_results.length > 0) {
        const firstMetric = data.fundamental_analysis.metric_results[0];
        const metricName = firstMetric.metric_name || 'key metric';
        if (firstMetric.trend_direction === 'increasing' || firstMetric.trend_direction === 'improving') {
            questions.push(`If ${metricName.toLowerCase()} reverses next quarter, which part of this analysis breaks first?`);
        } else {
            questions.push(`If ${metricName.toLowerCase()} improves, would that change the overall picture materially?`);
        }
    }
    
    // Question 3: About reliability
    questions.push('Which signal here would you rely on last, and why?');
    
    // Question 4: About invalidation
    questions.push('What new information would most challenge the current balance of evidence?');
    
    return questions;
}
