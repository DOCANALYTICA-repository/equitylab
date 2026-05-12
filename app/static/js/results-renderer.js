/**
 * EquityLab - Main Results Renderer
 * Orchestrates rendering of all analysis sections
 */

// Global state for current view
let currentView = null;
let analysisData = null;
let isSpeedMode = false; // Add Speed Mode state

function setSpeedMode(isSpeed) {
    isSpeedMode = isSpeed;
    const container = document.getElementById('responseArea');
    if (container) {
        if (isSpeedMode) {
            container.classList.add('speed-mode');
        } else {
            container.classList.remove('speed-mode');
        }
    }
    // Re-render nav buttons to reflect state
    if (analysisData) renderResults(analysisData);
}

/**
 * Render analysis results (VIEW-BASED: only one section at a time)
 */
function renderResults(data) {
    // Store data globally for view switching
    analysisData = data;
    
    // Determine available sections
    const sections = getAvailableJourneySections(data);
    
    // Initialize currentView if not set
    if (!currentView && sections.length > 0) {
        currentView = sections[0].id;
    }
    
    const responseArea = document.getElementById('responseArea');
    let html = '';
    
    // Results header
    html += createCard(
        `<p class="timestamp-text mt-2">Analysis completed at ${formatTimestamp(data.analysis_timestamp)}</p>`,
        `<h4 class="text-3xl font-bold text-text-primary">${escapeHtml(data.ticker || 'Stock Analysis')}</h4>`
    );

    // Journey overview panel
    html += renderAnalysisJourneyOverview(data, sections);

    if (Array.isArray(data.warnings) && data.warnings.length > 0) {
        html += renderAnalysisWarnings(data.warnings);
    }

    if (Array.isArray(data.comparison_summary) && data.comparison_summary.length > 0) {
        html += renderComparisonSummary(data);
    }

    // Section navigator
    html += renderSectionNavigator(data);
    
    // Render ONLY the current view section
    let sectionHtml = '';
    
    if (currentView === 'section-industry' && data.industry_context) {
        sectionHtml += '<div class="stagger-enter delay-1 glow-box glow-industry">';
        sectionHtml += renderIndustryContext(data.industry_context);
        
        // Bridge to fundamental if available
        if (data.fundamental_analysis) {
            sectionHtml += renderIndustryToFundamentalBridge(data.industry_context, data.fundamental_analysis);
        }
        sectionHtml += '</div>';
    }
    
    else if (currentView === 'section-fundamental' && data.fundamental_analysis) {
        sectionHtml += '<div class="stagger-enter delay-1 glow-box glow-fundamental">';
        sectionHtml += renderFundamentalAnalysis(data.fundamental_analysis);
        
        // System boundary reminder
        sectionHtml += createCard(
            '<span class="boundary-reminder-icon">ℹ️</span> <strong>Remember:</strong> This analysis describes metrics and patterns. It does not recommend buying, selling, or holding.',
            null,
            'mb-6 border-l-4 border-status-warning bg-status-warning-bg'
        );
        sectionHtml += '</div>';
    }
    
    else if (currentView === 'section-attribution' && data.insight_attribution) {
        sectionHtml += '<div class="stagger-enter delay-1 glow-box glow-judgment">';
        sectionHtml += renderAttribution(data.insight_attribution);
        
        // Industry vs company attribution if available
        if (data.industry_company_attribution) {
            sectionHtml += renderIndustryCompanyAttribution(data.industry_company_attribution);
        }
        sectionHtml += '</div>';
    }
    
    else if (currentView === 'section-affairs' && data.current_affairs_context) {
        sectionHtml += '<div class="stagger-enter delay-1 glow-box glow-context">';
        sectionHtml += renderCurrentAffairsContext(data.current_affairs_context);
        
        // Bridge to analysis
        sectionHtml += renderCurrentAffairsToAnalysisBridge(data.current_affairs_context, data);
        sectionHtml += '</div>';
    }
    
    else if (currentView === 'section-technical' && data.technical_analysis) {
        sectionHtml += '<div class="stagger-enter delay-1 glow-box glow-technical">';
        sectionHtml += renderTechnicalAnalysis(data.technical_analysis);
        
        // System boundary reminder
        sectionHtml += createCard(
            '<span class="boundary-reminder-icon">ℹ️</span> <strong>Remember:</strong> Technical indicators show price patterns, not future predictions. No signal guarantees outcomes.',
            null,
            'mb-6 border-l-4 border-status-warning bg-status-warning-bg'
        );
        
        // Technical attribution if available
        if (data.technical_attribution) {
            sectionHtml += renderTechnicalAttribution(data.technical_attribution);
        }
        sectionHtml += '</div>';
    }
    
    else if (currentView === 'section-alignment' && data.signal_alignment) {
        sectionHtml += '<div class="stagger-enter delay-1 glow-box glow-judgment">';
        sectionHtml += renderSignalAlignment(data.signal_alignment);
        sectionHtml += '</div>';
    }
    
    else if (currentView === 'section-judgment') {
        sectionHtml += '<div class="stagger-enter delay-1 glow-box glow-judgment">';
        // Render analyst judgment workspace
        if (data.fundamental_analysis || data.technical_analysis || data.signal_alignment) {
            sectionHtml += renderAnalystJudgmentWorkspace(data);
        }
        
        // Analysis completion message
        if (data.fundamental_analysis || data.technical_analysis || data.signal_alignment) {
            sectionHtml += renderCompletionMessage(data);
        }
        sectionHtml += '</div>';
    }
    
    html += sectionHtml;
    
    // If no analysis sections are present
    if (sections.length === 0) {
        html += createCard(
            '<p class="warning-text">No analysis results available. Please select at least one analysis type.</p>',
            null,
            'mb-6 border-2 border-status-warning bg-status-warning-bg text-center'
        );
    }
    
    responseArea.innerHTML = html;

    // Initialize magic tooltips if available
    if (window.bindMagicTooltips) {
        setTimeout(window.bindMagicTooltips, 100);
    }
}

function getAvailableJourneySections(data) {
    const sections = [];
    const pushSection = (id, label, icon, status = 'ready', note = '') => {
        sections.push({ id, label, icon, status, note });
    };

    if (data.industry_context) {
        pushSection('section-industry', 'Industry', '🏭', 'ready', 'Context layer');
    }

    if (data.fundamental_analysis) {
        const metricCount = Array.isArray(data.fundamental_analysis.metric_results)
            ? data.fundamental_analysis.metric_results.length
            : 0;
        pushSection(
            'section-fundamental',
            'Fundamentals',
            '📊',
            metricCount > 0 ? 'ready' : 'partial',
            metricCount > 0 ? `${metricCount} signals` : 'Limited data'
        );
    }

    if (data.insight_attribution) {
        pushSection('section-attribution', 'Evidence trail', '🎯', 'ready', 'Driver trail');
    }

    if (data.current_affairs_context) {
        pushSection('section-affairs', 'Context', '📰', 'ready', 'Bounded context');
    }

    if (data.technical_analysis) {
        const metricCount = Array.isArray(data.technical_analysis.metric_results)
            ? data.technical_analysis.metric_results.length
            : 0;
        pushSection(
            'section-technical',
            'Technical',
            '📈',
            metricCount > 0 ? 'ready' : 'partial',
            metricCount > 0 ? `${metricCount} signals` : 'Limited data'
        );
    }

    if (data.signal_alignment) {
        pushSection('section-alignment', 'Alignment', '⚖️', 'ready', 'Synthesis');
    }

    if (data.fundamental_analysis || data.technical_analysis || data.signal_alignment) {
        pushSection('section-judgment', 'Judgment', '✍️', 'ready', 'Reflection');
    }

    return sections;
}

function getLearningModeLabel(mode) {
    const normalized = (mode || 'guided').toLowerCase();
    const map = {
        quick: 'Quick Overview',
        guided: 'Guided Analysis',
        deep: 'Deep Dive'
    };
    return map[normalized] || 'Guided Analysis';
}

function getSectionStatusTone(status) {
    const map = {
        ready: 'success',
        partial: 'warning',
        current: 'info',
        upcoming: 'neutral'
    };
    return map[status] || 'neutral';
}

function renderAnalysisJourneyOverview(data, sections) {
    if (!sections.length) return '';

    const activeIndex = Math.max(sections.findIndex(section => section.id === currentView), 0);
    const completedCount = Math.max(activeIndex, 0);
    const modeLabel = getLearningModeLabel(data.learning_mode);
    const sectionCount = sections.length;

    let html = '<div class="analysis-journey-overview card mb-6">';
    html += '<div class="card-body">';
    html += '<div class="analysis-journey-topline">';
    html += '<div>';
    html += '<p class="analysis-journey-kicker">Learning Flow</p>';
    html += '<h3 class="analysis-journey-title">Explore, compare, then reflect</h3>';
    html += '<p class="analysis-journey-copy">The analysis remains explainable and non-advisory. This panel shows where you are in the learning path.</p>';
    html += '</div>';
    html += '<div class="analysis-journey-badges">';
    html += createModeBadge(data.learning_mode);
    html += createStatusBadge(
        (data.analysis_status === 'partial' ? 'Partial results' : 'Complete results'),
        data.analysis_status === 'partial' ? 'warning' : 'success'
    );
    html += createStatusBadge(`${sectionCount} sections`, 'neutral');
    html += createStatusBadge(`${completedCount + 1}/${sectionCount || 1} in view`, 'info');
    html += '</div>';
    html += '</div>';
    html += '<div class="analysis-journey-banner">';
    html += '<span class="boundary-reminder-icon">ℹ️</span>';
    html += '<strong>Boundary:</strong> This workspace explains patterns and context. It does not make recommendations or predictions.';
    html += '</div>';
    html += '<div class="analysis-journey-rail">';

    sections.forEach((section, index) => {
        const state = index < activeIndex ? 'completed' : index === activeIndex ? 'current' : 'upcoming';
        html += `<div class="analysis-step analysis-step-${state}">`;
        html += `<div class="analysis-step-icon">${section.icon}</div>`;
        html += `<div class="analysis-step-body">`;
        html += `<div class="analysis-step-label">${escapeHtml(section.label)}</div>`;
        html += `<div class="analysis-step-note">${escapeHtml(section.note || 'Ready')}</div>`;
        html += createStatusBadge(state === 'current' ? 'Current' : state === 'completed' ? 'Done' : 'Next', getSectionStatusTone(state));
        html += `</div></div>`;
    });

    html += '</div>';
    html += '</div></div>';
    return html;
}

function renderAnalysisWarnings(warnings) {
    if (!warnings || warnings.length === 0) return '';

    let html = '<div class="analysis-warnings card mb-6">';
    html += '<div class="card-header"><h5 class="card-title">Trust Notes</h5></div>';
    html += '<div class="card-body">';
    html += '<div class="analysis-warnings-banner">';
    html += '<span class="boundary-reminder-icon">⚠️</span>';
    html += '<div>';
    html += '<strong>Some layers were incomplete.</strong>';
    html += '<p class="text-text-secondary text-sm mt-1">The analysis continues with whatever data is available, and this panel tells you what to treat cautiously.</p>';
    html += '</div></div>';
    html += '<ul class="analysis-warnings-list">';
    warnings.forEach(warning => {
        html += `<li>${escapeHtml(warning)}</li>`;
    });
    html += '</ul>';
    html += '</div></div>';
    return html;
}

function renderComparisonSummary(data) {
    let html = '<div class="analysis-comparison card mb-6">';
    html += '<div class="card-header"><h5 class="card-title">What Changed Since Last Time</h5></div>';
    html += '<div class="card-body">';
    html += '<div class="analysis-comparison-banner">';
    html += '<span class="boundary-reminder-icon">🔁</span>';
    html += '<div>';
    html += '<strong>Revisit mode is active.</strong>';
    html += '<p class="text-text-secondary text-sm mt-1">This comparison highlights what changed since the previous run for this ticker.</p>';
    if (data.previous_analysis_timestamp) {
        html += `<p class="text-text-muted text-xs mt-1">Previous run: ${escapeHtml(formatTimestamp(data.previous_analysis_timestamp))}</p>`;
    }
    html += '</div></div>';
    html += '<ul class="analysis-warnings-list">';
    data.comparison_summary.forEach(item => {
        html += `<li>${escapeHtml(item)}</li>`;
    });
    html += '</ul>';
    html += '</div></div>';
    return html;
}

/**
 * Render section navigator (sticky)
 */
function renderSectionNavigator(data) {
    const sections = getAvailableJourneySections(data);
    
    if (sections.length === 0) return '';
    
    let html = '<div class="flex justify-between items-center mb-2 px-2">';
    html += '<h3 class="text-lg font-bold text-text-primary">Analysis Sections</h3>';
    html += '<div class="speed-mode-controls flex bg-dark-surface border border-dark-border rounded-lg p-1 transition-all">';
    html += '<button id="story-mode-btn" class="px-3 py-1 rounded-md text-sm transition-colors ' + (isSpeedMode ? 'text-text-muted hover:text-text-primary' : 'bg-status-info-bg text-info font-bold drop-shadow') + '" onclick="setSpeedMode(false)">📖 Story</button>';
    html += '<button id="speed-mode-btn" class="px-3 py-1 rounded-md text-sm transition-colors ' + (isSpeedMode ? 'bg-status-warning-bg text-status-warning font-bold drop-shadow' : 'text-text-muted hover:text-text-primary') + '" onclick="setSpeedMode(true)">⚡ Speed</button>';
    html += '</div></div>';
    
    html += '<div class="section-navigator">';
    html += '<div class="nav-sections">';
    
    sections.forEach((section) => {
        const activeClass = (currentView === section.id) ? 'active' : '';
        html += `<button class="nav-section-btn ${activeClass}" data-section="${section.id}" onclick="navigateToSection('${section.id}')" aria-label="Navigate to ${section.label}">`;
        html += `${section.icon} ${section.label}`;
        html += `<span class="nav-section-status">${escapeHtml(section.status === 'partial' ? 'Limited' : 'Ready')}</span>`;
        html += '</button>';
    });
    
    html += '</div>';
    html += '</div>';
    
    return html;
}

/**
 * Section navigation - view-based (no scrolling)
 */
function navigateToSection(sectionId) {
    currentView = sectionId;
    
    // Track section visit
    trackSectionVisit(sectionId);
    
    // Update active nav button
    document.querySelectorAll('.nav-section-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    const activeBtn = document.querySelector(`[data-section="${sectionId}"]`);
    if (activeBtn) {
        activeBtn.classList.add('active');
    }
    
    // Re-render with new currentView
    if (analysisData) {
        renderResults(analysisData);
    }
}

/**
 * Track section visit
 */
function trackSectionVisit(sectionId) {
    fetch('/api/track-section', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ section: sectionId })
    }).catch(err => console.log('Tracking error:', err));
}

/**
 * Render error message
 */
function renderError(message) {
    const responseArea = document.getElementById('responseArea');
    responseArea.innerHTML = createErrorMessage(message);
}

// Make navigation function globally accessible
window.navigateToSection = navigateToSection;
