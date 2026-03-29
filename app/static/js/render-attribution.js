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
    html += createSectionHeader('🔍', 'What Drove This Analysis?', 'Intermediate');
    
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
    
    if (hasPrimary) {
        html += '<div class="driver-category">';
        html += '<div class="driver-category-title primary">✓ Primary Drivers</div>';
        attribution.primary_drivers.forEach(driver => {
            html += renderDriverItem(driver, 'primary');
        });
        html += '</div>';
    }
    
    if (hasSecondary) {
        html += '<div class="driver-category">';
        html += '<div class="driver-category-title secondary">→ Secondary Contributors</div>';
        attribution.secondary_contributors.forEach(driver => {
            html += renderDriverItem(driver, 'secondary');
        });
        html += '</div>';
    }
    
    if (hasDrag) {
        html += '<div class="driver-category">';
        html += '<div class="driver-category-title drag">⚠ Drag Factors / Risks</div>';
        attribution.drag_factors.forEach(driver => {
            html += renderDriverItem(driver, 'drag');
        });
        html += '</div>';
    }
    
    html += '</div>';
    return html;
}

/**
 * Render individual driver item
 */
function renderDriverItem(driver, category) {
    let html = `<div class="driver-item ${category}">`;
    
    // Overview
    html += `<div class="section-overview section-overview-${category}">`;
    html += `<div class="driver-metric-name">${escapeHtml(driver.metric_name || 'Unknown Metric')}</div>`;
    if (driver.impact_score !== undefined && driver.impact_score !== null) {
        html += `<div class="driver-impact-score ${category}">Impact: ${Math.abs(driver.impact_score).toFixed(1)}</div>`;
    }
    html += '</div>';
    
    // Why this matters
    if (driver.reasoning) {
        html += createWhyMattersBox(escapeHtml(driver.reasoning));
    }
    
    // Weight reference
    if (driver.weight_applied !== undefined && driver.weight_applied !== null) {
        html += `<div class="weight-reference">`;
        html += `📊 <strong>Your assigned weight:</strong> ${driver.weight_applied}/100 — This metric had ${driver.weight_applied > 70 ? 'high' : driver.weight_applied > 40 ? 'moderate' : 'low'} priority in your analysis configuration.`;
        html += `</div>`;
    }
    
    // Role clarity
    html += `<div class="attribution-explanation-box">`;
    if (category === 'primary') {
        html += `<span class="attribution-primary-label">Primary driver:</span> This metric has a significant impact score (${driver.impact_score ? Math.abs(driver.impact_score).toFixed(1) : 'N/A'}) and strongly influences the overall assessment.`;
    } else if (category === 'drag') {
        html += `<span class="attribution-drag-label">Drag factor:</span> This metric's negative influence (impact ${driver.impact_score ? driver.impact_score.toFixed(1) : 'N/A'}) offsets positive signals in the analysis.`;
    } else {
        html += `<span class="attribution-secondary-label">Supporting contributor:</span> This metric provides context with moderate impact (${driver.impact_score ? Math.abs(driver.impact_score).toFixed(1) : 'N/A'}), supporting but not dominating the analysis.`;
    }
    html += `</div>`;
    
    // Collapsible details
    let detailsContent = '<div class="driver-details">';
    
    if (driver.computed_value !== undefined && driver.computed_value !== null && driver.computed_value !== 'N/A') {
        const unit = driver.unit || '';
        detailsContent += createDriverDetailItem('Value', `${driver.computed_value}${unit}`);
    }
    
    if (driver.trend_direction) {
        detailsContent += createDriverDetailItem('Trend', driver.trend_direction);
    }
    
    if (driver.confidence_level) {
        detailsContent += createDriverDetailItem('Confidence', driver.confidence_level);
    }
    
    if (driver.weight_applied !== undefined && driver.weight_applied !== null) {
        detailsContent += createDriverDetailItem('Weight', driver.weight_applied);
    }
    
    detailsContent += '</div>';
    html += createCollapsibleSection(detailsContent, 'Show metric details', 'fundamental');
    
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
    html += 'An analyst would now weigh: Which signals carry more weight given the current market context? What could change this alignment?';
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
