/**
 * EquityLab - Technical Analysis Renderer
 * Renders technical indicators, summary, and attribution
 */

/**
 * Render technical analysis section
 */
function renderTechnicalAnalysis(technicalData) {
    let html = '<div id="section-technical" class="analysis-section feature-reveal technical-section">';
    html += createSectionHeader('📈', 'Technical Analysis Overview', 'Intermediate');
    html += createSectionRole('This section describes price patterns and market behavior indicators.');
    
    const metricResults = technicalData.metric_results || [];
    
    // Section overview
    if (technicalData.summary && technicalData.summary.overall_technical_outlook) {
        html += createSectionOverview(
            `<strong>Quick Overview:</strong> ${escapeHtml(technicalData.summary.overall_technical_outlook)}`,
            'technical'
        );
    }
    
    // Key signals
    if (metricResults.length > 0) {
        let signalsHtml = '<div class="key-signals-list"><strong>Key signals:</strong><ul>';
        metricResults.slice(0, 3).forEach(indicator => {
            const name = escapeHtml(indicator.indicator_name || 'Unknown');
            const signal = indicator.regime || 'neutral';
            signalsHtml += `<li>${name}: ${createRegimeBadge(signal)}</li>`;
        });
        signalsHtml += '</ul></div>';
        html += signalsHtml;
    }
    
    // Render each indicator
    if (metricResults.length > 0) {
        metricResults.forEach(indicator => {
            html += renderTechnicalIndicator(indicator);
        });
    } else {
        html += createDataUnavailableBox(
            '📊',
            'Technical Indicators Unavailable',
            'Technical analysis requires sufficient historical price data. Most indicators need at least 14-50 trading sessions to calculate meaningful values.'
        );
    }
    
    // Render summary
    if (technicalData.summary) {
        html += renderTechnicalSummary(technicalData.summary);
    }

    html += createLearningCheckpoint(
        'Technical checkpoint',
        [
            'Which indicator is most aligned with the broader trend, and which one creates the most doubt?',
            'What would you want to confirm before trusting this momentum view more deeply?'
        ],
        '/learn/quiz?topic=technical&difficulty=intermediate',
        'Take Technical Quiz',
        'Pause here and separate pattern recognition from prediction before moving on.'
    );
    
    // Add quiz
    html += renderQuiz('technical', getQuizData('technical'));
    
    // Inference anchor
    html += '<div class="inference-anchor-box technical">';
    html += '<strong>🧠 Inference Anchor:</strong> ';
    html += 'At this stage, an analyst would ask: Is the price action confirming strength or showing divergence? What\'s the risk/reward profile at current levels?';
    html += '</div>';
    
    // Cross-section bridge
    html += '<div class="cross-section-bridge">';
    html += 'At this stage, attention usually shifts to: How do fundamental and technical views align? Where are the conflicts?';
    html += '</div>';
    
    html += '</div>';
    return html;
}

/**
 * Render individual technical indicator card
 */
function renderTechnicalIndicator(indicator) {
    const indicatorName = escapeHtml(indicator.indicator_name || 'Unknown Indicator');
    const regime = indicator.regime || 'unavailable';
    const confidenceLevel = indicator.confidence_level || 'low';
    const explanation = escapeHtml(indicator.explanation || 'No explanation available');
    const computedValues = indicator.computed_values || {};
    
    let bodyContent = '';
    
    // Overview
    bodyContent += createSectionOverview(
        `<div class="technical-indicator-name">${indicatorName}</div>
         <div>${createRegimeBadge(regime)}
         <span class="technical-confidence ${confidenceLevel}">${confidenceLevel} confidence</span></div>`,
        'technical'
    );
    
    // Why this matters
    bodyContent += createWhyMattersBox(explanation);
    
    // Analyst thinking
    bodyContent += createAnalystThinkingBox(
        `Is this ${regime} regime confirmed by volume or other indicators? How long do such regimes typically last? What would invalidate this signal?`
    );
    
    // Collapsible computed values
    if (Object.keys(computedValues).length > 0) {
        let detailsContent = '<div class="technical-values-row">';
        
        for (const [key, value] of Object.entries(computedValues)) {
            if (value !== null && value !== undefined) {
                const label = formatTechnicalLabel(key);
                const formattedValue = formatTechnicalValue(key, value);
                
                detailsContent += '<div class="technical-value-item">';
                detailsContent += `<span class="technical-value-label">${label}</span>`;
                detailsContent += `<span class="technical-value-number">${formattedValue}</span>`;
                detailsContent += '</div>';
            }
        }
        
        detailsContent += '</div>';
        bodyContent += createCollapsibleSection(detailsContent, 'Show indicator calculations', 'technical');
    }
    
    return `<div class="technical-indicator-card">${bodyContent}</div>`;
}

/**
 * Render technical summary
 */
function renderTechnicalSummary(summary) {
    let html = '<div class="technical-summary">';
    html += '<h6>Technical Summary</h6>';
    
    if (summary.overall_technical_state) {
        html += `<div class="technical-summary-text">${escapeHtml(summary.overall_technical_state)}</div>`;
    }
    
    if (summary.key_observations && summary.key_observations.length > 0) {
        html += '<ul class="technical-observations">';
        summary.key_observations.forEach(observation => {
            html += `<li>${escapeHtml(observation)}</li>`;
        });
        html += '</ul>';
    }
    
    html += '</div>';
    return html;
}

/**
 * Render technical attribution section
 */
function renderTechnicalAttribution(attribution) {
    let html = '<div class="technical-attribution-section">';
    html += '<h5>📊 What Drove the Technical View?</h5>';
    
    if (attribution.attribution_summary) {
        html += `<div class="attribution-summary-text">${escapeHtml(attribution.attribution_summary)}</div>`;
    }
    
    const hasPrimary = attribution.primary_drivers && attribution.primary_drivers.length > 0;
    const hasSecondary = attribution.secondary_contributors && attribution.secondary_contributors.length > 0;
    const hasDrag = attribution.drag_factors && attribution.drag_factors.length > 0;
    
    if (!hasPrimary && !hasSecondary && !hasDrag) {
        html += createDataUnavailableBox(
            '📈',
            'Technical Attribution Unavailable',
            'Technical signal attribution shows which indicators most influenced the technical stance. This requires clear, differentiated signals across multiple indicators.'
        );
        html += '</div>';
        return html;
    }
    
    if (hasPrimary) {
        html += '<div class="driver-category">';
        html += '<div class="driver-category-title primary">✓ Dominant Bullish Signals</div>';
        attribution.primary_drivers.forEach(driver => {
            html += renderTechnicalDriverItem(driver, 'primary');
        });
        html += '</div>';
    }
    
    if (hasSecondary) {
        html += '<div class="driver-category">';
        html += '<div class="driver-category-title secondary">→ Supporting Signals</div>';
        attribution.secondary_contributors.forEach(driver => {
            html += renderTechnicalDriverItem(driver, 'secondary');
        });
        html += '</div>';
    }
    
    if (hasDrag) {
        html += '<div class="driver-category">';
        html += '<div class="driver-category-title drag">⚠ Bearish / Conflicting Signals</div>';
        attribution.drag_factors.forEach(driver => {
            html += renderTechnicalDriverItem(driver, 'drag');
        });
        html += '</div>';
    }
    
    html += '</div>';
    return html;
}

/**
 * Render individual technical driver item
 */
function renderTechnicalDriverItem(driver, category) {
    let html = `<div class="driver-item ${category}">`;
    
    html += '<div class="driver-header">';
    html += `<div class="driver-metric-name">${escapeHtml(driver.metric_name || 'Unknown Metric')}</div>`;
    if (driver.impact_score !== undefined && driver.impact_score !== null) {
        html += `<div class="driver-impact-score ${category}">Impact: ${Math.abs(driver.impact_score).toFixed(1)}</div>`;
    }
    html += '</div>';
    
    html += '<div class="driver-details">';
    
    if (driver.computed_value !== undefined && driver.computed_value !== null && driver.computed_value !== 'N/A') {
        const unit = driver.unit || '';
        html += createDriverDetailItem('Value', `${driver.computed_value}${unit}`);
    }
    
    if (driver.trend_direction) {
        html += createDriverDetailItem('Trend', driver.trend_direction);
    }
    
    if (driver.confidence_level) {
        html += createDriverDetailItem('Confidence', driver.confidence_level);
    }
    
    if (driver.weight_applied !== undefined && driver.weight_applied !== null) {
        html += createDriverDetailItem('Weight', driver.weight_applied);
    }
    
    html += '</div>';
    
    if (driver.reasoning) {
        html += `<div class="driver-reasoning">${escapeHtml(driver.reasoning)}</div>`;
    }
    
    html += '</div>';
    return html;
}
