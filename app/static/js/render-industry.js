/**
 * EquityLab - Industry & Context Renderers
 * Handles industry context, current affairs, and attribution sections
 */

/**
 * Render Industry Context section
 */
function renderIndustryContext(industryData) {
    let html = '<div id="section-industry" class="analysis-section feature-reveal">';
    html += createSectionHeader('🏭', 'Industry Context', 'Beginner');
    html += createSectionRole('This section provides context about typical industry norms and how this company compares.');
    
    // Industry header
    html += createCard(
        `<p class="text-text-secondary text-sm mt-1">${escapeHtml(industryData.sub_sector)}</p>`,
        `<h6 class="text-xl font-semibold text-text-primary">${escapeHtml(industryData.sector)}</h6>`
    );
    
    // Industry snapshot
    if (industryData.industry_snapshot) {
        html += renderIndustrySnapshot(industryData.industry_snapshot);
    }
    
    // Company context
    if (industryData.company_context && industryData.company_context.metrics && 
        industryData.company_context.metrics.length > 0) {
        html += renderCompanyContext(industryData.company_context);
    }
    
    // Inference prompts
    if (industryData.inference_prompts && industryData.inference_prompts.length > 0) {
        let promptsContent = '<ul class="space-y-2 text-text-secondary">';
        industryData.inference_prompts.forEach(prompt => {
            promptsContent += `<li class="leading-relaxed">${escapeHtml(prompt)}</li>`;
        });
        promptsContent += '</ul>';
        
        html += createCard(promptsContent, '<h6 class="card-title">🤔 Industry Context Prompts</h6>');
    }

    html += createLearningCheckpoint(
        'Industry checkpoint',
        [
            'Which industry characteristic is most likely to shape this company\'s financial profile?',
            'What part of the industry story is context, and what part could change the interpretation of the metrics?'
        ],
        '/learn/quiz?topic=industry&difficulty=beginner',
        'Take Industry Quiz',
        'Pause here and connect sector norms to the company view before moving forward.'
    );
    
    html += '</div>';
    return html;
}

/**
 * Render industry snapshot characteristics
 */
function renderIndustrySnapshot(snapshot) {
    let bodyContent = '';
    
    // Cyclicality
    if (snapshot.cyclicality) {
        bodyContent += '<div class="industry-characteristic">';
        bodyContent += '<div class="industry-characteristic-label">Cyclicality</div>';
        bodyContent += `<div class="industry-characteristic-value">${escapeHtml(snapshot.cyclicality.nature)}</div>`;
        bodyContent += `<div class="industry-characteristic-note">${escapeHtml(snapshot.cyclicality.explanation)}</div>`;
        bodyContent += '</div>';
    }
    
    // Margin profile
    if (snapshot.margin_profile) {
        bodyContent += '<div class="industry-characteristic">';
        bodyContent += '<div class="industry-characteristic-label">Typical Margin Profile</div>';
        bodyContent += `<div class="industry-characteristic-value">Gross Margin: ${escapeHtml(snapshot.margin_profile.typical_gross_margin_range)}</div>`;
        bodyContent += `<div class="industry-characteristic-value">Operating Margin: ${escapeHtml(snapshot.margin_profile.typical_operating_margin_range)}</div>`;
        if (snapshot.margin_profile.context) {
            bodyContent += `<div class="industry-characteristic-note">${escapeHtml(snapshot.margin_profile.context)}</div>`;
        }
        bodyContent += '</div>';
    }
    
    // Capital intensity
    if (snapshot.capital_intensity) {
        bodyContent += '<div class="industry-characteristic">';
        bodyContent += '<div class="industry-characteristic-label">Capital Intensity</div>';
        bodyContent += `<div class="industry-characteristic-value">${escapeHtml(snapshot.capital_intensity.level)}</div>`;
        bodyContent += `<div class="industry-characteristic-note">${escapeHtml(snapshot.capital_intensity.explanation)}</div>`;
        bodyContent += '</div>';
    }
    
    // Key value drivers
    if (snapshot.key_value_drivers && snapshot.key_value_drivers.length > 0) {
        bodyContent += '<div class="industry-characteristic">';
        bodyContent += '<div class="industry-characteristic-label">Key Value Drivers in This Industry</div>';
        bodyContent += '<ul class="industry-list">';
        snapshot.key_value_drivers.forEach(driver => {
            bodyContent += `<li>${escapeHtml(driver)}</li>`;
        });
        bodyContent += '</ul></div>';
    }
    
    return createCard(bodyContent, '<h6 class="card-title">Typical Industry Characteristics</h6>');
}

/**
 * Render company context vs industry norms
 */
function renderCompanyContext(companyContext) {
    let bodyContent = '';
    
    if (companyContext.note) {
        bodyContent += `<div class="context-note">${escapeHtml(companyContext.note)}</div>`;
    }
    
    companyContext.metrics.forEach(metric => {
        bodyContent += '<div class="context-metric">';
        bodyContent += '<div class="context-metric-info">';
        bodyContent += `<div class="context-metric-name">${escapeHtml(metric.metric_name)}</div>`;
        bodyContent += `<div class="context-metric-value">Company: ${escapeHtml(metric.company_value)} | Industry Range: ${escapeHtml(metric.industry_typical_range)}</div>`;
        bodyContent += `<div class="context-metric-observation">${escapeHtml(metric.observation)}</div>`;
        bodyContent += '</div></div>';
    });
    
    return createCard(bodyContent, '<h6 class="card-title">📊 This Company vs. Industry Norms</h6>');
}

/**
 * Render Current Affairs Context section
 */
function renderCurrentAffairsContext(contextData) {
    if (!contextData) return '';
    
    let html = '<div id="section-affairs" class="analysis-section feature-reveal current-affairs-section">';
    html += createSectionHeader('📰', 'Current Context', 'Beginner');
    
    if (contextData.context_status || contextData.source_label || contextData.freshness_note || contextData.is_simulated) {
        let trustContent = '<div class="current-context-trust">';
        if (contextData.is_simulated) {
            trustContent += `<div class="current-context-simulated text-warning font-bold mb-2">⚠️ SIMULATED DATA</div>`;
        }
        if (contextData.source_label) {
            trustContent += `<div class="current-context-source">${escapeHtml(contextData.source_label)}</div>`;
        }
        if (contextData.context_status) {
            trustContent += `<div class="current-context-status">${escapeHtml(contextData.context_status)}</div>`;
        }
        if (contextData.freshness_note) {
            trustContent += `<div class="current-context-freshness">${escapeHtml(contextData.freshness_note)}</div>`;
        }
        if (contextData.generated_at) {
            trustContent += `<div class="current-context-generated">Generated: ${escapeHtml(contextData.generated_at)}</div>`;
        }
        trustContent += '</div>';
        html += createCard(trustContent, '<h6 class="card-title">Context Trust & Scope</h6>', 'mb-4');
    }
    
    // Educational note
    if (contextData.educational_note) {
        html += `<div class="educational-note-box">${escapeHtml(contextData.educational_note)}</div>`;
    }
    
    const hasCompany = contextData.company_events && contextData.company_events.length > 0;
    const hasSector = contextData.sector_events && contextData.sector_events.length > 0;
    const hasMacro = contextData.macro_events && contextData.macro_events.length > 0;
    
    if (!hasCompany && !hasSector && !hasMacro) {
        html += createDataUnavailableBox(
            '📋',
            'Current Affairs Data Unavailable',
            'Recent events and news are not available for this ticker. Context analysis works best when market-moving events can be identified and categorized.'
        );
    }
    
    // Render event categories
    if (hasCompany) {
        html += '<div class="event-category">';
        html += '<div class="event-category-title company">🏢 Company Events</div>';
        contextData.company_events.forEach(event => {
            html += renderEventCard(event);
        });
        html += '</div>';
    }
    
    if (hasSector) {
        html += '<div class="event-category">';
        html += '<div class="event-category-title sector">🏭 Sector Events</div>';
        contextData.sector_events.forEach(event => {
            html += renderEventCard(event);
        });
        html += '</div>';
    }
    
    if (hasMacro) {
        html += '<div class="event-category">';
        html += '<div class="event-category-title macro">🌍 Macro Events</div>';
        contextData.macro_events.forEach(event => {
            html += renderEventCard(event);
        });
        html += '</div>';
    }
    
    // Add quiz
    if (contextData.reflection_questions && contextData.reflection_questions.length > 0) {
        html += createLearningCheckpoint(
            'Current context reflection',
            contextData.reflection_questions.slice(0, 4),
            '/learn/quiz?topic=industry&difficulty=beginner',
            'Open Context Quiz',
            'Use these questions to turn current events into analysis context, not forecasts.'
        );
    }

    html += renderQuiz('industry', getQuizData('industry'));
    
    html += '</div>';
    return html;
}

/**
 * Render individual event card
 */
function renderEventCard(event) {
    let bodyContent = '';
    
    // Meta
    bodyContent += '<div class="event-meta">';
    if (event.event_type) {
        bodyContent += `<span class="event-type-badge">${escapeHtml(event.event_type)}</span>`;
    }
    if (event.date) {
        bodyContent += `<span>📅 ${escapeHtml(event.date)}</span>`;
    }
    bodyContent += '</div>';
    
    // Affected areas
    if (event.affected_areas && event.affected_areas.length > 0) {
        bodyContent += '<div class="event-affected-areas">';
        bodyContent += '<h6 class="text-sm font-semibold text-text-primary mb-2">Analysis areas this affects:</h6>';
        bodyContent += '<ul class="list-disc list-inside space-y-1 text-text-secondary ml-4">';
        event.affected_areas.forEach(area => {
            bodyContent += `<li>${escapeHtml(area)}</li>`;
        });
        bodyContent += '</ul></div>';
    }
    
    // Context note
    if (event.context_note) {
        bodyContent += `<div class="event-context-note">${escapeHtml(event.context_note)}</div>`;
    }
    
    return createCard(
        bodyContent,
        `<h6 class="card-title text-base">${escapeHtml(event.headline || 'Unknown event')}</h6>`,
        'mb-4'
    );
}

/**
 * Bridge from industry context to fundamental analysis
 */
function renderIndustryToFundamentalBridge(industryData, fundamentalData) {
    let bodyContent = '';
    
    const metricResults = fundamentalData.metric_results || [];
    const hasMargins = metricResults.some(m => 
        m.metric_name && (m.metric_name.toLowerCase().includes('margin') || 
                         m.metric_name.toLowerCase().includes('profitability')));
    const hasROE = metricResults.some(m => 
        m.metric_name && m.metric_name.toLowerCase().includes('roe'));
    const hasRevenue = metricResults.some(m => 
        m.metric_name && (m.metric_name.toLowerCase().includes('revenue') || 
                         m.metric_name.toLowerCase().includes('growth')));
    
    bodyContent += '<p>Consider how the industry characteristics above might relate to this company\'s specific metrics:</p>';
    bodyContent += '<ul>';
    
    if (hasMargins && industryData.industry_snapshot?.margin_profile) {
        bodyContent += '<li>Does this company\'s <span class="bridge-emphasis">margin performance</span> align with typical industry ranges, or diverge? What might explain the difference?</li>';
    }
    
    if (hasROE && industryData.industry_snapshot?.capital_intensity) {
        const intensity = industryData.industry_snapshot.capital_intensity.level || '';
        bodyContent += `<li>In a <span class="bridge-emphasis">${escapeHtml(intensity)}</span> capital intensity industry, what ROE or efficiency levels might be considered typical vs. exceptional?</li>`;
    }
    
    if (hasRevenue && industryData.industry_snapshot?.cyclicality) {
        const nature = industryData.industry_snapshot.cyclicality.nature || 'this';
        bodyContent += `<li>Given the industry's <span class="bridge-emphasis">${escapeHtml(nature)}</span> cyclicality, are the revenue trends you see company-specific or sector-wide?</li>`;
    }
    
    if (industryData.industry_snapshot?.key_value_drivers && 
        industryData.industry_snapshot.key_value_drivers.length > 0) {
        bodyContent += '<li>Which fundamental metrics directly reflect the industry\'s key value drivers (e.g., ';
        bodyContent += escapeHtml(industryData.industry_snapshot.key_value_drivers.slice(0, 2).join(', '));
        bodyContent += ')?</li>';
    }
    
    if (!hasMargins && !hasROE && !hasRevenue) {
        bodyContent += '<li>How do the calculated metrics compare to what you would expect given this industry\'s typical characteristics?</li>';
    }
    
    bodyContent += '</ul>';
    
    return createCard(
        bodyContent,
        '<h6 class="card-title">🔗 How Industry Context Relates to Fundamental Metrics</h6>',
        'mb-6 border-l-4 border-accent-context'
    );
}

/**
 * Bridge from current affairs to analysis sections
 */
function renderCurrentAffairsToAnalysisBridge(contextData, allData) {
    const hasCompanyEvents = contextData.company_events && contextData.company_events.length > 0;
    const hasSectorEvents = contextData.sector_events && contextData.sector_events.length > 0;
    const hasMacroEvents = contextData.macro_events && contextData.macro_events.length > 0;
    
    if (!hasCompanyEvents && !hasSectorEvents && !hasMacroEvents) {
        return '';
    }
    
    let bodyContent = '<p>The events above provide context for evaluating assumptions and fragility points in your analysis:</p>';
    bodyContent += '<ul>';
    
    if (hasCompanyEvents) {
        bodyContent += '<li><span class="bridge-emphasis">Company events</span> may signal changes to company-specific assumptions about execution, strategy, or operational capabilities. Which of your revenue or margin assumptions depend on these factors?</li>';
    }
    
    if (hasSectorEvents) {
        bodyContent += '<li><span class="bridge-emphasis">Sector events</span> affect all industry players. Are your metrics reflecting company-specific performance or sector-wide tailwinds/headwinds?</li>';
    }
    
    if (hasMacroEvents) {
        bodyContent += '<li><span class="bridge-emphasis">Macro events</span> create external uncertainties. Which parts of your analysis are most sensitive to economic conditions, currency movements, or policy changes?</li>';
    }
    
    bodyContent += '<li>If any of these events materialize differently than expected, which specific metrics or projections would require re-evaluation?</li>';
    bodyContent += '<li>Where is your analysis most <span class="bridge-emphasis">fragile</span> to changes in the context described above? Which assumptions are most critical?</li>';
    bodyContent += '</ul>';
    
    return createCard(
        bodyContent,
        '<h6 class="card-title">🔗 How Current Events Relate to Your Analysis</h6>',
        'mb-6 border-l-4 border-accent-context'
    );
}
