/**
 * EquityLab - Fundamental Analysis Renderer
 * Renders fundamental metrics, summary, and related sections
 */

/**
 * Render fundamental analysis section with progressive disclosure
 */
function renderFundamentalAnalysis(fundamentalData) {
    let html = '<div id="section-fundamental" class="analysis-section feature-reveal">';
    html += createSectionHeader('📊', 'Fundamental Analysis', 'Beginner');
    html += createSectionRole('This section describes financial metrics and their recent trends.');
    
    const metricResults = fundamentalData.metric_results || [];
    
    // Section overview
    if (fundamentalData.summary && fundamentalData.summary.overall_fundamental_quality) {
        html += createCard(
            createSectionOverview(`<strong>Quick Overview:</strong> ${escapeHtml(fundamentalData.summary.overall_fundamental_quality)}`)
        );
    }
    
    // Key signals
    if (metricResults.length > 0) {
        let signalsContent = '<ul class="space-y-2">';
        metricResults.slice(0, 3).forEach(metric => {
            const name = escapeHtml(metric.metric_name || 'Unknown');
            const trend = metric.trend_direction || 'unavailable';
            signalsContent += `<li class="text-text-secondary">${name}: ${createTrendBadge(trend)}</li>`;
        });
        signalsContent += '</ul>';
        
        html += createCard(signalsContent, '<h6 class="card-title">Key Signals</h6>');
    }
    
    // Render each metric
    if (metricResults.length > 0) {
        metricResults.forEach(metric => {
            html += renderMetricCard(metric);
        });
    } else {
        html += createCard('<p class="text-text-secondary text-center">No fundamental metrics were calculated. Try a different ticker or analysis type.</p>');
    }
    
    // Render summary
    if (fundamentalData.summary) {
        html += renderSummary(fundamentalData.summary);
    }

    html += createLearningCheckpoint(
        'Fundamentals checkpoint',
        [
            'Which metric changed your confidence the most, and why?',
            'What would you compare this company against if you wanted to validate the interpretation?'
        ],
        '/learn/quiz?topic=fundamental&difficulty=beginner',
        'Take Fundamental Quiz',
        'Pause here and connect the financial metrics to the business story before moving on.'
    );
    
    // Add quiz
    html += renderQuiz('fundamental', getQuizData('fundamental'));
    
    // Transition
    html += '<div class="section-transition">Next: market behavior and price patterns</div>';
    
    html += '</div>';
    return html;
}

/**
 * Render a single metric card with progressive disclosure
 */
function renderMetricCard(metric) {
    const metricName = escapeHtml(metric.metric_name || 'Unknown Metric');
    const computedValue = metric.computed_value !== null && metric.computed_value !== undefined 
        ? metric.computed_value 
        : 'N/A';
    const unit = escapeHtml(metric.unit || '');
    const trendDirection = metric.trend_direction || 'unavailable';
    const confidenceLevel = metric.confidence_level || 'low';
    const explanation = escapeHtml(metric.explanation || 'No explanation available');
    const trendExplanation = escapeHtml(metric.trend_explanation || '');
    
    let bodyContent = '';
    
    // Value row with badges and gauge
    bodyContent += createMetricValueRow(computedValue, unit, trendDirection, confidenceLevel);
    bodyContent += createMetricGauge(computedValue, trendDirection);
    
    // Why this matters
    if (trendExplanation) {
        bodyContent += createWhyMattersBox(trendExplanation);
    }
    
    // Analyst thinking prompt
    bodyContent += createAnalystThinkingBox(
        `Consider how this ${metricName.toLowerCase()} trend compares to industry peers. What business conditions could explain this pattern? What might change this trajectory?`
    );
    
    // Collapsible details
    let detailsContent = `<div class="metric-explanation">${explanation}</div>`;
    detailsContent += renderMetricTransparency(metric);
    
    bodyContent += createCollapsibleSection(detailsContent, 'Show calculation details', 'fundamental');
    
    return createCard(bodyContent, `<h6 class="card-title">${metricName}</h6>`);
}

/**
 * Render metric transparency classification
 */
function renderMetricTransparency(metric) {
    const confidenceLevel = metric.confidence_level || 'low';
    const trendDirection = metric.trend_direction || 'unavailable';
    
    const isDriver = confidenceLevel === 'high' || confidenceLevel === 'medium';
    const isDrag = trendDirection === 'declining' || trendDirection === 'negative';
    
    let html = '<div class="metric-transparency-box">';
    html += '<strong>Metric role classification:</strong>';
    html += '<div class="detail-text">';
    
    if (isDriver && !isDrag) {
        html += '<span class="metric-tag driver">Primary driver</span>';
        html += '<p class="detail-paragraph">';
        html += `This metric has <strong>${confidenceLevel} confidence</strong> and shows a <strong>${trendDirection}</strong> trend, making it a key factor in the overall analysis.`;
        html += '</p>';
    } else if (isDrag) {
        html += '<span class="metric-tag drag">Drag factor</span>';
        html += '<p class="detail-paragraph">';
        html += `This metric's <strong>${trendDirection}</strong> trend may offset positive signals elsewhere in the analysis.`;
        html += '</p>';
    } else {
        html += '<span class="metric-tag contributor">Supporting contributor</span>';
        html += '<p class="detail-paragraph">';
        html += `This metric provides context with <strong>${confidenceLevel} confidence</strong>, supporting the overall analysis without being a primary driver.`;
        html += '</p>';
    }
    
    html += '</div></div>';
    return html;
}

/**
 * Render summary section
 */
function renderSummary(summary) {
    let bodyContent = '';
    
    // Overall quality
    if (summary.overall_fundamental_quality) {
        bodyContent += `<div class="summary-narrative">${escapeHtml(summary.overall_fundamental_quality)}</div>`;
    }
    
    // Key strengths
    if (summary.key_strengths && summary.key_strengths.length > 0) {
        bodyContent += '<div class="summary-subsection">';
        bodyContent += '<h6 class="text-lg font-semibold text-text-primary mb-3">✓ Key Strengths</h6>';
        bodyContent += '<ul class="summary-list">';
        summary.key_strengths.forEach(strength => {
            bodyContent += `<li class="strength-item">${escapeHtml(strength)}</li>`;
        });
        bodyContent += '</ul></div>';
    }
    
    // Key risks
    if (summary.key_risks && summary.key_risks.length > 0) {
        bodyContent += '<div class="summary-subsection">';
        bodyContent += '<h6 class="text-lg font-semibold text-text-primary mb-3">⚠ Key Risks</h6>';
        bodyContent += '<ul class="summary-list">';
        summary.key_risks.forEach(risk => {
            bodyContent += `<li class="risk-item">${escapeHtml(risk)}</li>`;
        });
        bodyContent += '</ul></div>';
    }
    
    // Data availability note
    if (summary.data_availability && summary.data_availability.note) {
        bodyContent += `<div class="educational-note-divider"><em>${escapeHtml(summary.data_availability.note)}</em></div>`;
    }
    
    return createCard(
        bodyContent,
        '<h6 class="card-title">Summary</h6>',
        'border-l-4 border-accent-fundamental'
    );
}
