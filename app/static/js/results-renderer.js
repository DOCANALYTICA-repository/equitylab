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
    const sections = [];
    if (data.industry_context) sections.push('section-industry');
    if (data.fundamental_analysis) sections.push('section-fundamental');
    if (data.insight_attribution) sections.push('section-attribution');
    if (data.current_affairs_context) sections.push('section-affairs');
    if (data.technical_analysis) sections.push('section-technical');
    if (data.signal_alignment) sections.push('section-alignment');
    if (data.fundamental_analysis || data.technical_analysis || data.signal_alignment) {
        sections.push('section-judgment');
    }
    
    // Initialize currentView if not set
    if (!currentView && sections.length > 0) {
        currentView = sections[0];
    }
    
    const responseArea = document.getElementById('responseArea');
    let html = '';
    
    // Results header
    html += createCard(
        `<p class="timestamp-text mt-2">Analysis completed at ${formatTimestamp(data.analysis_timestamp)}</p>`,
        `<h4 class="text-3xl font-bold text-text-primary">${escapeHtml(data.ticker || 'Stock Analysis')}</h4>`
    );
    
    // Section navigator
    html += renderSectionNavigator(data);
    
    // Analysis Journey Indicator
    html += createCard(
        `<p class="text-center text-text-secondary mb-4">You're currently exploring this company's profile through multiple lenses.</p>
         <div class="journey-path">
            <span class="journey-step">Context</span>
            <span class="journey-arrow">→</span>
            <span class="journey-step">Analysis</span>
            <span class="journey-arrow">→</span>
            <span class="journey-step">Synthesis</span>
            <span class="journey-arrow">→</span>
            <span class="journey-step">Judgment</span>
         </div>`
    );
    
    // Render ONLY the current view section
    if (currentView === 'section-industry' && data.industry_context) {
        html += renderIndustryContext(data.industry_context);
        
        // Bridge to fundamental if available
        if (data.fundamental_analysis) {
            html += renderIndustryToFundamentalBridge(data.industry_context, data.fundamental_analysis);
        }
    }
    
    else if (currentView === 'section-fundamental' && data.fundamental_analysis) {
        html += renderFundamentalAnalysis(data.fundamental_analysis);
        
        // System boundary reminder
        html += createCard(
            '<span class="boundary-reminder-icon">ℹ️</span> <strong>Remember:</strong> This analysis describes metrics and patterns. It does not recommend buying, selling, or holding.',
            null,
            'mb-6 border-l-4 border-status-warning bg-status-warning-bg'
        );
    }
    
    else if (currentView === 'section-attribution' && data.insight_attribution) {
        html += renderAttribution(data.insight_attribution);
        
        // Industry vs company attribution if available
        if (data.industry_company_attribution) {
            html += renderIndustryCompanyAttribution(data.industry_company_attribution);
        }
    }
    
    else if (currentView === 'section-affairs' && data.current_affairs_context) {
        html += renderCurrentAffairsContext(data.current_affairs_context);
        
        // Bridge to analysis
        html += renderCurrentAffairsToAnalysisBridge(data.current_affairs_context, data);
    }
    
    else if (currentView === 'section-technical' && data.technical_analysis) {
        html += renderTechnicalAnalysis(data.technical_analysis);
        
        // System boundary reminder
        html += createCard(
            '<span class="boundary-reminder-icon">ℹ️</span> <strong>Remember:</strong> Technical indicators show price patterns, not future predictions. No signal guarantees outcomes.',
            null,
            'mb-6 border-l-4 border-status-warning bg-status-warning-bg'
        );
        
        // Technical attribution if available
        if (data.technical_attribution) {
            html += renderTechnicalAttribution(data.technical_attribution);
        }
    }
    
    else if (currentView === 'section-alignment' && data.signal_alignment) {
        html += renderSignalAlignment(data.signal_alignment);
    }
    
    else if (currentView === 'section-judgment') {
        // Render analyst judgment workspace
        if (data.fundamental_analysis || data.technical_analysis || data.signal_alignment) {
            html += renderAnalystJudgmentWorkspace(data);
        }
        
        // Analysis completion message
        if (data.fundamental_analysis || data.technical_analysis || data.signal_alignment) {
            html += renderCompletionMessage(data);
        }
    }
    
    // If no analysis sections are present
    if (sections.length === 0) {
        html += createCard(
            '<p class="warning-text">No analysis results available. Please select at least one analysis type.</p>',
            null,
            'mb-6 border-2 border-status-warning bg-status-warning-bg text-center'
        );
    }
    
    responseArea.innerHTML = html;
}

/**
 * Render section navigator (sticky)
 */
function renderSectionNavigator(data) {
    const sections = [];
    
    if (data.industry_context) sections.push({ id: 'section-industry', label: 'Industry', icon: '🏭' });
    if (data.fundamental_analysis) sections.push({ id: 'section-fundamental', label: 'Fundamentals', icon: '📊' });
    if (data.insight_attribution) sections.push({ id: 'section-attribution', label: 'Attribution', icon: '🎯' });
    if (data.current_affairs_context) sections.push({ id: 'section-affairs', label: 'Context', icon: '📰' });
    if (data.technical_analysis) sections.push({ id: 'section-technical', label: 'Technical', icon: '📈' });
    if (data.signal_alignment) sections.push({ id: 'section-alignment', label: 'Alignment', icon: '⚖️' });
    if (data.fundamental_analysis || data.technical_analysis || data.signal_alignment) {
        sections.push({ id: 'section-judgment', label: 'Judgment', icon: '✍️' });
    }
    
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
