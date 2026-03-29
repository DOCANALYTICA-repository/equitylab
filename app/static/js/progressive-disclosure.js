/**
 * Progressive Disclosure Module
 * Implements collapsible sections, quick summaries, and "show more" functionality
 */

// Track collapsed state
const collapsedSections = new Set();

/**
 * Create collapsible section wrapper
 */
function createCollapsibleSection(title, content, sectionId, defaultExpanded = false) {
    const isExpanded = defaultExpanded && !collapsedSections.has(sectionId);
    const uniqueId = `collapse-${sectionId}-${Date.now()}`;
    
    return `
        <div class="collapsible-section" data-section-id="${sectionId}">
            <button 
                class="collapsible-header" 
                onclick="toggleSection('${uniqueId}', '${sectionId}')"
                aria-expanded="${isExpanded}"
                aria-controls="${uniqueId}"
            >
                <span class="collapsible-title">${title}</span>
                <svg class="collapsible-icon ${isExpanded ? 'rotate-180' : ''}" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"></path>
                </svg>
            </button>
            <div 
                id="${uniqueId}" 
                class="collapsible-content ${isExpanded ? 'expanded' : 'collapsed'}"
                role="region"
            >
                ${content}
            </div>
        </div>
    `;
}

/**
 * Toggle collapsible section
 */
function toggleSection(contentId, sectionId) {
    const content = document.getElementById(contentId);
    const button = document.querySelector(`button[aria-controls="${contentId}"]`);
    const icon = button?.querySelector('.collapsible-icon');
    
    if (!content || !button) return;
    
    const isExpanded = content.classList.contains('expanded');
    
    if (isExpanded) {
        // Collapse
        content.classList.remove('expanded');
        content.classList.add('collapsed');
        button.setAttribute('aria-expanded', 'false');
        icon?.classList.remove('rotate-180');
        collapsedSections.add(sectionId);
    } else {
        // Expand
        content.classList.remove('collapsed');
        content.classList.add('expanded');
        button.setAttribute('aria-expanded', 'true');
        icon?.classList.add('rotate-180');
        collapsedSections.delete(sectionId);
    }
}

/**
 * Create quick summary card
 */
function createQuickSummary(data) {
    let html = '<div class="card mb-6 bg-gradient-to-br from-dark-surface to-dark-elevated border-2 border-accent-fundamental">';
    html += '<div class="card-header">';
    html += '<h3 class="text-xl font-bold text-text-primary flex items-center gap-2">';
    html += '<svg class="w-6 h-6 text-accent-fundamental" fill="currentColor" viewBox="0 0 20 20"><path d="M9 2a1 1 0 000 2h2a1 1 0 100-2H9z"></path><path fill-rule="evenodd" d="M4 5a2 2 0 012-2 3 3 0 003 3h2a3 3 0 003-3 2 2 0 012 2v11a2 2 0 01-2 2H6a2 2 0 01-2-2V5zm3 4a1 1 0 000 2h.01a1 1 0 100-2H7zm3 0a1 1 0 000 2h3a1 1 0 100-2h-3zm-3 4a1 1 0 100 2h.01a1 1 0 100-2H7zm3 0a1 1 0 100 2h3a1 1 0 100-2h-3z" clip-rule="evenodd"></path></svg>';
    html += 'Quick Summary';
    html += '</h3>';
    html += '<p class="text-text-secondary text-sm mt-1">Key highlights at a glance</p>';
    html += '</div>';
    html += '<div class="card-body">';
    
    // Extract key metrics
    const highlights = [];
    
    // Fundamental highlights
    if (data.fundamental_analysis?.metrics) {
        const metrics = data.fundamental_analysis.metrics;
        const topMetric = Object.entries(metrics)
            .filter(([_, m]) => m.value !== null && m.value !== undefined)
            .sort((a, b) => Math.abs(b[1].value) - Math.abs(a[1].value))[0];
        
        if (topMetric) {
            highlights.push({
                icon: '📊',
                label: 'Top Fundamental Metric',
                value: `${formatLabel(topMetric[0])}: ${topMetric[1].value}`,
                color: 'accent-fundamental'
            });
        }
    }
    
    // Technical highlights
    if (data.technical_analysis?.indicators) {
        const rsi = data.technical_analysis.indicators.rsi;
        if (rsi) {
            highlights.push({
                icon: '📈',
                label: 'RSI Signal',
                value: `${rsi.value.toFixed(1)} (${rsi.signal})`,
                color: 'accent-technical'
            });
        }
    }
    
    // Signal alignment
    if (data.signal_alignment) {
        const dominant = data.signal_alignment.dominant_signal;
        if (dominant) {
            highlights.push({
                icon: '🎯',
                label: 'Dominant Signal',
                value: dominant,
                color: 'accent-judgment'
            });
        }
    }
    
    // Industry context
    if (data.industry_context?.sector) {
        highlights.push({
            icon: '🏭',
            label: 'Sector',
            value: data.industry_context.sector,
            color: 'accent-industry'
        });
    }
    
    // Render highlights
    if (highlights.length > 0) {
        html += '<div class="grid grid-cols-1 md:grid-cols-2 gap-4">';
        highlights.forEach(highlight => {
            html += `
                <div class="bg-dark-surface border border-dark-border rounded-lg p-4 hover:border-${highlight.color} transition-colors">
                    <div class="flex items-start gap-3">
                        <span class="text-2xl">${highlight.icon}</span>
                        <div class="flex-1">
                            <p class="text-text-muted text-xs mb-1">${highlight.label}</p>
                            <p class="text-text-primary font-semibold">${escapeHtml(String(highlight.value))}</p>
                        </div>
                    </div>
                </div>
            `;
        });
        html += '</div>';
    } else {
        html += '<p class="text-text-muted text-center py-4">No summary data available</p>';
    }
    
    html += '</div></div>';
    return html;
}

/**
 * Create expandable detail section with "Show More"
 */
function createExpandableDetail(content, previewLength = 500, sectionId = 'detail') {
    const plainText = content.replace(/<[^>]*>/g, '');
    
    if (plainText.length <= previewLength) {
        return content;
    }
    
    const uniqueId = `expandable-${sectionId}-${Date.now()}`;
    const preview = content.substring(0, previewLength);
    
    return `
        <div class="expandable-detail">
            <div id="${uniqueId}-preview">
                ${preview}...
            </div>
            <div id="${uniqueId}-full" class="hidden">
                ${content}
            </div>
            <button 
                class="show-more-btn mt-3" 
                onclick="toggleExpandable('${uniqueId}')"
                data-expanded="false"
            >
                <span class="show-more-text">Show More</span>
                <svg class="show-more-icon" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"></path>
                </svg>
            </button>
        </div>
    `;
}

/**
 * Toggle expandable detail
 */
function toggleExpandable(uniqueId) {
    const preview = document.getElementById(`${uniqueId}-preview`);
    const full = document.getElementById(`${uniqueId}-full`);
    const button = document.querySelector(`button[onclick="toggleExpandable('${uniqueId}')"]`);
    
    if (!preview || !full || !button) return;
    
    const isExpanded = button.getAttribute('data-expanded') === 'true';
    
    if (isExpanded) {
        // Show preview, hide full
        preview.classList.remove('hidden');
        full.classList.add('hidden');
        button.setAttribute('data-expanded', 'false');
        button.querySelector('.show-more-text').textContent = 'Show More';
        button.querySelector('.show-more-icon').style.transform = 'rotate(0deg)';
    } else {
        // Hide preview, show full
        preview.classList.add('hidden');
        full.classList.remove('hidden');
        button.setAttribute('data-expanded', 'true');
        button.querySelector('.show-more-text').textContent = 'Show Less';
        button.querySelector('.show-more-icon').style.transform = 'rotate(180deg)';
    }
}

/**
 * Collapse all sections
 */
function collapseAllSections() {
    document.querySelectorAll('.collapsible-content.expanded').forEach(content => {
        const button = document.querySelector(`button[aria-controls="${content.id}"]`);
        const icon = button?.querySelector('.collapsible-icon');
        const sectionId = content.closest('.collapsible-section')?.getAttribute('data-section-id');
        
        content.classList.remove('expanded');
        content.classList.add('collapsed');
        button?.setAttribute('aria-expanded', 'false');
        icon?.classList.remove('rotate-180');
        
        if (sectionId) {
            collapsedSections.add(sectionId);
        }
    });
}

/**
 * Expand all sections
 */
function expandAllSections() {
    document.querySelectorAll('.collapsible-content.collapsed').forEach(content => {
        const button = document.querySelector(`button[aria-controls="${content.id}"]`);
        const icon = button?.querySelector('.collapsible-icon');
        const sectionId = content.closest('.collapsible-section')?.getAttribute('data-section-id');
        
        content.classList.remove('collapsed');
        content.classList.add('expanded');
        button?.setAttribute('aria-expanded', 'true');
        icon?.classList.add('rotate-180');
        
        if (sectionId) {
            collapsedSections.delete(sectionId);
        }
    });
}

/**
 * Add expand/collapse all controls
 */
function addSectionControls(containerId) {
    const container = document.getElementById(containerId);
    if (!container) return;
    
    const controls = document.createElement('div');
    controls.className = 'section-controls';
    controls.innerHTML = `
        <div class="flex items-center justify-end gap-3 mb-4">
            <button onclick="expandAllSections()" class="text-sm text-accent-fundamental hover:text-blue-400 transition-colors flex items-center gap-1">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 8V4m0 0h4M4 4l5 5m11-1V4m0 0h-4m4 0l-5 5M4 16v4m0 0h4m-4 0l5-5m11 5l-5-5m5 5v-4m0 4h-4"></path>
                </svg>
                Expand All
            </button>
            <button onclick="collapseAllSections()" class="text-sm text-accent-fundamental hover:text-blue-400 transition-colors flex items-center gap-1">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path>
                </svg>
                Collapse All
            </button>
        </div>
    `;
    
    container.insertBefore(controls, container.firstChild);
}
