/**
 * EquityLab - Reusable UI Components
 * HTML builders for cards, badges, sections, and common UI patterns
 */

/**
 * Create a card container
 */
function createCard(content, headerContent = null, extraClasses = '') {
    let html = `<div class="card mb-6 ${extraClasses}">`;
    
    if (headerContent) {
        html += `<div class="card-header">${headerContent}</div>`;
    }
    
    html += `<div class="card-body">${content}</div>`;
    html += '</div>';
    
    return html;
}

/**
 * Create a trend badge
 */
function createTrendBadge(trend) {
    return `<span class="trend-badge trend-${trend}">${escapeHtml(trend)}</span>`;
}

/**
 * Create a confidence badge
 */
function createConfidenceBadge(confidence) {
    return `<span class="confidence-badge confidence-${confidence}">${escapeHtml(confidence)}</span>`;
}

/**
 * Create a generic status badge
 */
function createStatusBadge(label, tone = 'neutral') {
    return `<span class="status-badge status-badge-${tone}">${escapeHtml(label)}</span>`;
}

/**
 * Create a learning mode badge
 */
function createModeBadge(mode) {
    const normalized = (mode || 'guided').toLowerCase();
    const labelMap = {
        quick: 'Quick Overview',
        guided: 'Guided Analysis',
        deep: 'Deep Dive'
    };
    const toneMap = {
        quick: 'info',
        guided: 'fundamental',
        deep: 'judgment'
    };
    return createStatusBadge(labelMap[normalized] || 'Guided Analysis', toneMap[normalized] || 'neutral');
}

/**
 * Create a learning checkpoint card with reflection prompts and a quiz CTA
 */
function createLearningCheckpoint(title, prompts = [], quizHref = '', quizLabel = 'Take Quiz', note = '') {
    const promptItems = Array.isArray(prompts) ? prompts.filter(Boolean) : [];

    let body = '<div class="learning-checkpoint">';
    body += `<div class="learning-checkpoint-title">${escapeHtml(title || 'Learning checkpoint')}</div>`;

    if (note) {
        body += `<p class="learning-checkpoint-note">${escapeHtml(note)}</p>`;
    }

    if (promptItems.length > 0) {
        body += '<ul class="learning-checkpoint-prompts">';
        promptItems.forEach(prompt => {
            body += `<li>${escapeHtml(prompt)}</li>`;
        });
        body += '</ul>';
    }

    if (quizHref) {
        body += '<div class="learning-checkpoint-actions">';
        body += `<a class="learning-checkpoint-cta" href="${escapeHtml(quizHref)}">${escapeHtml(quizLabel || 'Take Quiz')}</a>`;
        body += '</div>';
    }

    body += '</div>';

    return createCard(body, '<h6 class="card-title">🧭 Learning checkpoint</h6>', 'learning-checkpoint-card');
}

/**
 * Create a regime badge (for technical analysis)
 */
function createRegimeBadge(regime) {
    return `<span class="technical-regime-badge regime-${regime}">${escapeHtml(regime)}</span>`;
}

/**
 * Create a section overview box
 */
function createSectionOverview(content, theme = '') {
    return `<div class="section-overview section-overview-${theme}">${content}</div>`;
}

/**
 * Create a "Why this matters" box
 */
function createWhyMattersBox(content) {
    return `<div class="why-matters-box"><strong>Why this matters:</strong> ${content}</div>`;
}

/**
 * Create an "Analyst thinking" box
 */
function createAnalystThinkingBox(content) {
    return `<div class="analyst-thinking-box"><strong>💭 How an analyst might think about this:</strong> ${content}</div>`;
}

/**
 * Create a collapsible section
 */
function createCollapsibleSection(content, buttonText = 'Show details', prefix = 'collapsible') {
    const buttonId = getUniqueId(`${prefix}_btn`);
    const contentId = getUniqueId(`${prefix}_content`);
    const collapsedLabel = escapeHtml(buttonText);
    const expandedLabel = escapeHtml(buttonText.replace(/^Show\b/i, 'Hide'));
    
    let html = `<div class="collapsible-section">`;
    html += `<button type="button" class="collapsible-toggle" id="${buttonId}" aria-expanded="false" aria-controls="${contentId}" data-collapsible-label="${collapsedLabel}" data-collapsible-expanded-label="${expandedLabel}" onclick="toggleCollapsible('${buttonId}', '${contentId}')">`;
    html += `<span class="collapsible-toggle-label">${collapsedLabel}</span> <span class="toggle-icon" aria-hidden="true">▼</span>`;
    html += '</button>';
    html += `<div class="collapsible-content collapsed" id="${contentId}" role="region" aria-hidden="true">`;
    html += `<div class="collapsible-inner">${content}</div>`;
    html += '</div>';
    html += '</div>';
    
    return html;
}

/**
 * Create a data unavailable box
 */
function createDataUnavailableBox(icon, title, explanation) {
    return `
        <div class="data-unavailable-box">
            <div class="unavailable-icon">${icon}</div>
            <div class="unavailable-title">${escapeHtml(title)}</div>
            <div class="unavailable-explanation">${escapeHtml(explanation)}</div>
        </div>
    `;
}

/**
 * Create a section header
 */
function createSectionHeader(icon, title, difficulty = '') {
    let html = '<h5 class="flex items-center gap-2">';
    html += `<span class="font-bold text-text-primary text-xl">${icon} ${escapeHtml(title)}</span>`;
    if (difficulty) {
        html += `<span class="section-difficulty ${difficulty.toLowerCase()} ml-3 px-2 py-0.5 rounded-full text-xs font-medium border border-dark-border bg-dark-surface">${escapeHtml(difficulty)}</span>`;
    }
    html += '</h5>';
    return html;
}

/**
 * Create a section role description
 */
function createSectionRole(description) {
    return `<div class="section-role">${escapeHtml(description)}</div>`;
}

/**
 * Create a metric value display with trend and confidence
 */
function createMetricValueRow(value, unit, trend, confidence) {
    const valueClass = trend === 'improving' || trend === 'positive' ? 'positive' :
                       trend === 'declining' || trend === 'negative' ? 'negative' : '';
    
    let html = '<div class="metric-value-row">';
    if (value !== 'N/A') {
        html += `<div class="metric-value ${valueClass}">${value}${unit}</div>`;
    } else {
        html += '<div class="metric-value value-muted">N/A</div>';
    }
    html += createTrendBadge(trend);
    html += createConfidenceBadge(confidence);
    html += '</div>';
    
    return html;
}

/**
 * Create a visual gauge for metric strength
 */
function createMetricGauge(value, trend) {
    if (value === 'N/A' || isNaN(value)) return '';
    
    const normalizedValue = Math.min(Math.abs(parseFloat(value)), 100);
    
    // Choose color space based on trend
    let strokeClass = 'stroke-accent-fundamental';
    if (trend === 'improving' || trend === 'positive') strokeClass = 'stroke-status-success';
    else if (trend === 'declining' || trend === 'negative') strokeClass = 'stroke-status-warning';

    const radius = 40;
    const circumference = Math.PI * radius;
    const offset = circumference - (normalizedValue / 100) * circumference;

    return `
        <div class="metric-gauge-speedometer flex flex-col items-center justify-center py-2 relative">
            <svg class="w-32 h-16 drop-shadow-md" viewBox="0 0 100 50">
                <!-- Background Arc -->
                <path d="M 10 50 A 40 40 0 0 1 90 50" 
                      fill="none" 
                      class="stroke-dark-hover" 
                      stroke-width="12" 
                      stroke-linecap="round"/>
                
                <!-- Foreground Animated Arc -->
                <path d="M 10 50 A 40 40 0 0 1 90 50" 
                      fill="none" 
                      class="gauge-anim ${strokeClass}" 
                      stroke-width="12" 
                      stroke-linecap="round"
                      style="stroke-dasharray: ${circumference}; stroke-dashoffset: ${circumference}; --target-offset: ${offset};"
                />
            </svg>
            <div class="absolute bottom-1 text-center w-full font-bold text-lg text-text-primary">
                ${normalizedValue.toFixed(0)}<span class="text-xs text-text-muted ml-0.5">Strength</span>
            </div>
        </div>
    `;
}

/**
 * Create driver/contributor detail items
 */
function createDriverDetailItem(label, value) {
    return `<div class="driver-detail-item"><span class="driver-detail-label">${escapeHtml(label)}:</span><span>${escapeHtml(value)}</span></div>`;
}

/**
 * Create an error message display
 */
function createErrorMessage(message) {
    return `
        <div class="error-message" role="alert">
            <h5 class="error-heading">⚠️ Analysis Failed</h5>
            <p class="error-text">${escapeHtml(message)}</p>
        </div>
    `;
}

/**
 * Create skeleton loader
 */
function createSkeletonLoader() {
    return `
        <div class="space-y-6 animate-pulse">
            <div class="space-y-2">
                <div class="h-8 bg-dark-hover rounded w-3/4"></div>
                <div class="h-4 bg-dark-hover rounded w-2/5"></div>
            </div>
            
            <div class="h-12 bg-dark-hover rounded"></div>
            
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                <div class="h-32 bg-dark-hover rounded"></div>
                <div class="h-32 bg-dark-hover rounded"></div>
                <div class="h-32 bg-dark-hover rounded"></div>
            </div>
            
            <div class="space-y-2">
                <div class="h-4 bg-dark-hover rounded"></div>
                <div class="h-4 bg-dark-hover rounded w-3/5"></div>
                <div class="h-4 bg-dark-hover rounded w-4/5"></div>
            </div>
        </div>
    `;
}

/**
 * Toggle collapsible section visibility
 */
function toggleCollapsible(buttonId, contentId) {
    const button = document.getElementById(buttonId);
    const content = document.getElementById(contentId);
    
    if (button && content) {
        const isExpanded = content.classList.contains('expanded');
        const label = button.querySelector('.collapsible-toggle-label');
        const collapsedLabel = button.getAttribute('data-collapsible-label') || '';
        const expandedLabel = button.getAttribute('data-collapsible-expanded-label') || collapsedLabel.replace(/^Show\b/i, 'Hide');

        button.classList.toggle('expanded', !isExpanded);
        content.classList.toggle('expanded', !isExpanded);
        content.classList.toggle('collapsed', isExpanded);
        button.setAttribute('aria-expanded', String(!isExpanded));
        content.setAttribute('aria-hidden', String(isExpanded));

        if (label) {
            label.textContent = isExpanded ? collapsedLabel : expandedLabel;
        }
    }
}
