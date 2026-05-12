/**
 * EquityLab - Attribution & Alignment Renderers
 * Handles insight attribution, signal alignment, and judgment workspace
 */

/**
 * Render Attribution section
 */
function renderAttribution(attribution) {
    if (!attribution) return '';
    
    let html = '<div id="section-attribution" class="analysis-section feature-reveal attribution-section">';
    html += createSectionHeader('🔍', 'Evidence Trail', 'Intermediate');
    html += createSectionRole('This section shows which signals mattered most and why they mattered.');
    
    if (attribution.attribution_summary) {
        html += `<div class="attribution-summary-text">${escapeHtml(attribution.attribution_summary)}</div>`;
    }
    
    const hasPrimary = attribution.primary_drivers && attribution.primary_drivers.length > 0;
    const hasSecondary = attribution.secondary_contributors && attribution.secondary_contributors.length > 0;
    const hasDrag = attribution.drag_factors && attribution.drag_factors.length > 0;
    
    if (!hasPrimary && !hasSecondary && !hasDrag) {
        html += createDataUnavailableBox(
            '🔍',
            'Driver Attribution Unavailable',
            'Driver attribution identifies which metrics had the strongest influence on the analysis. This requires sufficient data quality and metric variability.'
        );
        html += '</div>';
        return html;
    }
    
    html += '<div class="grid grid-cols-1 md:grid-cols-3 gap-6">';

    if (hasPrimary) {
        html += '<div>';
        html += '<h6 class="text-lg font-semibold text-text-primary mb-3 text-green-500">✓ Primary Drivers</h6>';
        html += '<div class="space-y-4">';
        attribution.primary_drivers.forEach(driver => {
            html += renderDriverItem(driver, 'primary');
        });
        html += '</div></div>';
    }
    
    if (hasSecondary) {
        html += '<div>';
        html += '<h6 class="text-lg font-semibold text-text-primary mb-3 text-yellow-500">→ Secondary Contributors</h6>';
        html += '<div class="space-y-4">';
        attribution.secondary_contributors.forEach(driver => {
            html += renderDriverItem(driver, 'secondary');
        });
        html += '</div></div>';
    }
    
    if (hasDrag) {
        html += '<div>';
        html += '<h6 class="text-lg font-semibold text-text-primary mb-3 text-red-500">⚠ Drag Factors / Risks</h6>';
        html += '<div class="space-y-4">';
        attribution.drag_factors.forEach(driver => {
            html += renderDriverItem(driver, 'drag');
        });
        html += '</div></div>';
    }

    html += '</div>';
    
    html += '</div>';
    return html;
}

/**
 * Render individual driver item
 */
function renderDriverItem(driver, category) {
    let html = `<div class="driver-card p-4 rounded-lg bg-dark-hover border-l-4 ${'border-' + category}">`;

    html += `<div class="flex justify-between items-center mb-2">
                <div class="font-semibold text-text-primary">${escapeHtml(driver.metric_name || 'Unknown Metric')}</div>
                ${driver.impact_score !== undefined && driver.impact_score !== null ? `<div class="text-xs font-bold px-2 py-1 rounded-full bg-dark-surface">${'Impact: ' + Math.abs(driver.impact_score).toFixed(1)}</div>` : ''}
             </div>`;

    if (driver.reasoning) {
        html += `<p class="text-sm text-text-secondary mb-3">${escapeHtml(driver.reasoning)}</p>`;
    }

    let detailsContent = '<div class="grid grid-cols-2 gap-2 text-xs">';
    if (driver.computed_value !== undefined && driver.computed_value !== null && driver.computed_value !== 'N/A') {
        const unit = driver.unit || '';
        detailsContent += `<div><div class="text-text-muted">Value</div><div class="font-semibold">${driver.computed_value}${unit}</div></div>`;
    }
    if (driver.trend_direction) {
        detailsContent += `<div><div class="text-text-muted">Trend</div><div class="font-semibold">${driver.trend_direction}</div></div>`;
    }
    if (driver.confidence_level) {
        detailsContent += `<div><div class="text-text-muted">Confidence</div><div class="font-semibold">${driver.confidence_level}</div></div>`;
    }
    detailsContent += '</div>';
    
    html += detailsContent;
    html += '</div>';
    return html;
}

/**
 * Render Industry vs Company Attribution
 */
function renderIndustryCompanyAttribution(attribution) {
    if (!attribution) return '';
    
    let html = '<div class="industry-company-attribution-section">';
    html += '<h5><span>🏭</span> Industry vs Company Attribution</h5>';
    
    if (attribution.attribution_summary) {
        html += `<div class="attribution-summary-text">${escapeHtml(attribution.attribution_summary)}</div>`;
    }
    
    const hasIndustry = attribution.industry_aligned_signals && attribution.industry_aligned_signals.length > 0;
    const hasCompany = attribution.company_specific_signals && attribution.company_specific_signals.length > 0;
    
    if (!hasIndustry && !hasCompany) {
        html += createDataUnavailableBox(
            '🏭',
            'Attribution Data Unavailable',
            'Industry vs. company attribution requires sufficient metrics with clear industry benchmarks to distinguish company-specific performance from sector-wide trends.'
        );
        html += '</div>';
        return html;
    }
    
    if (hasIndustry) {
        html += '<div class="industry-signals-container">';
        html += '<div class="industry-signals-header">📊 Industry-Aligned Signals</div>';
        html += '<div class="industry-signals-subheader">Performance consistent with sector norms</div>';
        attribution.industry_aligned_signals.forEach(signal => {
            html += `<div class="signal-item-row">`;
            html += `<div class="signal-item-name">${escapeHtml(signal.metric_name || 'Unknown')}</div>`;
            if (signal.attribution_explanation) {
                html += `<div class="signal-item-explanation">${escapeHtml(signal.attribution_explanation)}</div>`;
            }
            html += `</div>`;
        });
        html += '</div>';
    }
    
    if (hasCompany) {
        html += '<div class="company-signals-container">';
        html += '<div class="company-signals-header">⚡ Company-Specific Signals</div>';
        html += '<div class="company-signals-subheader">Unique factors diverging from industry norms</div>';
        attribution.company_specific_signals.forEach(signal => {
            html += `<div class="signal-item-row">`;
            html += `<div class="signal-item-name">${escapeHtml(signal.metric_name || 'Unknown')}</div>`;
            if (signal.attribution_explanation) {
                html += `<div class="signal-item-explanation">${escapeHtml(signal.attribution_explanation)}</div>`;
            }
            html += `</div>`;
        });
        html += '</div>';
    }
    
    html += '</div>';
    return html;
}

/**
 * Render Signal Alignment section
 */
function renderSignalAlignment(alignment) {
    let html = '<div id="section-alignment" class="analysis-section feature-reveal signal-alignment-section">';
    html += createSectionHeader('🎯', 'Analyst Judgement: Signal Alignment', 'Advanced');
    html += createSectionRole('This section highlights where signals agree, diverge, or show mixed patterns.');
    
    const classification = alignment.alignment_classification || 'insufficient_data';
    const classificationLabel = formatAlignmentClassification(classification);
    html += `<div class="alignment-classification-badge ${classification}">${classificationLabel}</div>`;
    
    // Stance grid
    html += '<div class="stance-grid">';
    
    // Fundamental stance
    html += '<div class="stance-card fundamental">';
    html += '<div class="stance-card-title">Fundamental View</div>';
    const fStance = alignment.fundamental_stance || 'neutral';
    html += `<div class="stance-value ${fStance}">${fStance.toUpperCase()}</div>`;
    html += `<div class="stance-confidence">Confidence: ${alignment.fundamental_confidence || 'low'}</div>`;
    html += '</div>';
    
    // Technical stance
    html += '<div class="stance-card technical">';
    html += '<div class="stance-card-title">Technical View</div>';
    const tStance = alignment.technical_stance || 'neutral';
    html += `<div class="stance-value ${tStance}">${tStance.toUpperCase()}</div>`;
    html += `<div class="stance-confidence">Confidence: ${alignment.technical_confidence || 'low'}</div>`;
    html += '</div>';
    
    html += '</div>';
    
    // Alignment summary
    if (alignment.alignment_summary) {
        html += `<div class="alignment-summary-text">${escapeHtml(alignment.alignment_summary)}</div>`;
    }
    
    // Dominant signals
    if (alignment.dominant_signals && alignment.dominant_signals.length > 0) {
        html += '<div class="signal-list">';
        html += '<div class="signal-list-title dominant">✓ Dominant Signals</div>';
        alignment.dominant_signals.forEach(signal => {
            html += renderSignalItem(signal, 'dominant');
        });
        html += '</div>';
    }
    
    // Conflicting signals
    if (alignment.conflicting_signals && alignment.conflicting_signals.length > 0) {
        html += '<div class="signal-list">';
        html += '<div class="signal-list-title conflicting">⚠ Conflicting Signals</div>';
        alignment.conflicting_signals.forEach(signal => {
            html += renderSignalItem(signal, 'conflicting');
        });
        html += '</div>';
    }
    
    // Inference anchor
    html += '<div class="inference-anchor-box section-overview-judgment">';
    html += '<strong>🧠 Inference Anchor:</strong> ';
    html += 'An analyst would now ask: Which signals matter most given the current market context? What could change this alignment?';
    html += '</div>';
    
    html += '</div>';
    return html;
}

/**
 * Render individual signal item
 */
function renderSignalItem(signal, type) {
    let html = `<div class="signal-item ${type}">`;
    
    html += '<div>';
    html += `<span class="signal-name">${escapeHtml(signal.metric_name || 'Unknown')}</span>`;
    html += `<span class="signal-domain">[${escapeHtml(signal.domain || 'unknown')}]</span>`;
    html += '</div>';
    
    if (signal.impact_score !== undefined && signal.impact_score !== null) {
        const absImpact = Math.abs(signal.impact_score).toFixed(1);
        html += `<div class="signal-impact">${absImpact}</div>`;
    }
    
    html += '</div>';
    return html;
}
