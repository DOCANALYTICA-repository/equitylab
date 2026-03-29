/**
 * Interactivity Enhancements Module
 * Provides tooltips, copy-to-clipboard, and real-time feedback
 */

// Tooltip definitions for technical terms
const TOOLTIPS = {
    'ROE': 'Return on Equity - Measures how efficiently a company uses shareholder equity to generate profit',
    'RSI': 'Relative Strength Index - Momentum indicator showing overbought (>70) or oversold (<30) conditions',
    'Debt to Equity': 'Financial leverage ratio - Higher values indicate more debt relative to equity',
    'Revenue Growth': 'Year-over-year percentage increase in company revenue',
    'Moving Averages': 'Price trend indicators - When price crosses above MA it may signal upward momentum',
    'P/E Ratio': 'Price-to-Earnings Ratio - Valuation metric comparing stock price to earnings per share',
    'EPS': 'Earnings Per Share - Company profit divided by number of outstanding shares',
    'Market Cap': 'Market Capitalization - Total value of all company shares (Price × Shares Outstanding)',
    'Beta': 'Volatility measure - Beta > 1 means more volatile than market, < 1 means less volatile',
    'Dividend Yield': 'Annual dividend payment as percentage of stock price',
    'MACD': 'Moving Average Convergence Divergence - Trend-following momentum indicator',
    'Bollinger Bands': 'Volatility bands around moving average - Price touching bands may signal reversal',
    'Volume': 'Number of shares traded - High volume confirms price movements',
    'Support Level': 'Price level where stock tends to stop falling and bounce back',
    'Resistance Level': 'Price level where stock tends to stop rising and reverse'
};

/**
 * Initialize tooltips for all technical terms
 */
function initializeTooltips() {
    // Find all text nodes and wrap technical terms
    document.querySelectorAll('.card-body, .collapsible-content').forEach(container => {
        addTooltipsToElement(container);
    });
}

/**
 * Add tooltips to technical terms in an element
 */
function addTooltipsToElement(element) {
    if (!element) return;
    
    // Create regex pattern from tooltip keys
    const pattern = new RegExp(`\\b(${Object.keys(TOOLTIPS).join('|')})\\b`, 'gi');
    
    // Process text nodes
    const walker = document.createTreeWalker(
        element,
        NodeFilter.SHOW_TEXT,
        null,
        false
    );
    
    const nodesToReplace = [];
    let node;
    
    while (node = walker.nextNode()) {
        if (node.nodeValue.trim() && pattern.test(node.nodeValue)) {
            nodesToReplace.push(node);
        }
    }
    
    nodesToReplace.forEach(textNode => {
        const parent = textNode.parentNode;
        if (parent.classList.contains('tooltip-term')) return; // Already processed
        
        const html = textNode.nodeValue.replace(pattern, (match) => {
            const term = Object.keys(TOOLTIPS).find(t => t.toLowerCase() === match.toLowerCase());
            if (term) {
                return `<span class="tooltip-term" data-tooltip="${escapeHtml(TOOLTIPS[term])}">${match}</span>`;
            }
            return match;
        });
        
        if (html !== textNode.nodeValue) {
            const span = document.createElement('span');
            span.innerHTML = html;
            parent.replaceChild(span, textNode);
        }
    });
    
    // Add event listeners for tooltips
    element.querySelectorAll('.tooltip-term').forEach(term => {
        term.addEventListener('mouseenter', showTooltip);
        term.addEventListener('mouseleave', hideTooltip);
        term.addEventListener('focus', showTooltip);
        term.addEventListener('blur', hideTooltip);
        
        // Make focusable for keyboard accessibility
        term.setAttribute('tabindex', '0');
        term.setAttribute('role', 'button');
        term.setAttribute('aria-label', `Definition: ${term.getAttribute('data-tooltip')}`);
    });
}

/**
 * Show tooltip on hover/focus
 */
function showTooltip(e) {
    const term = e.target;
    const tooltipText = term.getAttribute('data-tooltip');
    
    // Remove any existing tooltips
    hideTooltip();
    
    // Create tooltip element
    const tooltip = document.createElement('div');
    tooltip.className = 'custom-tooltip';
    tooltip.id = 'active-tooltip';
    tooltip.textContent = tooltipText;
    tooltip.setAttribute('role', 'tooltip');
    
    document.body.appendChild(tooltip);
    
    // Position tooltip
    const rect = term.getBoundingClientRect();
    const tooltipRect = tooltip.getBoundingClientRect();
    
    let left = rect.left + (rect.width / 2) - (tooltipRect.width / 2);
    let top = rect.top - tooltipRect.height - 8;
    
    // Keep tooltip within viewport
    if (left < 10) left = 10;
    if (left + tooltipRect.width > window.innerWidth - 10) {
        left = window.innerWidth - tooltipRect.width - 10;
    }
    if (top < 10) {
        top = rect.bottom + 8; // Show below if no room above
        tooltip.classList.add('below');
    }
    
    tooltip.style.left = `${left}px`;
    tooltip.style.top = `${top}px`;
    
    // Animate in
    setTimeout(() => tooltip.classList.add('show'), 10);
}

/**
 * Hide tooltip
 */
function hideTooltip() {
    const tooltip = document.getElementById('active-tooltip');
    if (tooltip) {
        tooltip.classList.remove('show');
        setTimeout(() => tooltip.remove(), 200);
    }
}

/**
 * Add copy-to-clipboard functionality to insights
 */
function addCopyButtons() {
    // Add copy buttons to key insights, summaries, and important text blocks
    const selectors = [
        '.summary-text',
        '.insight-text',
        '.key-takeaway',
        '.recommendation-text',
        '[data-copyable]'
    ];
    
    selectors.forEach(selector => {
        document.querySelectorAll(selector).forEach(element => {
            if (element.querySelector('.copy-btn')) return; // Already has button
            
            const copyBtn = document.createElement('button');
            copyBtn.className = 'copy-btn';
            copyBtn.innerHTML = `
                <svg class="copy-icon" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 16H6a2 2 0 01-2-2V6a2 2 0 012-2h8a2 2 0 012 2v2m-6 12h8a2 2 0 002-2v-8a2 2 0 00-2-2h-8a2 2 0 00-2 2v8a2 2 0 002 2z"></path>
                </svg>
                <span class="copy-text">Copy</span>
            `;
            copyBtn.setAttribute('aria-label', 'Copy to clipboard');
            copyBtn.onclick = () => copyToClipboard(element, copyBtn);
            
            element.style.position = 'relative';
            element.appendChild(copyBtn);
        });
    });
}

/**
 * Copy text to clipboard with visual feedback
 */
async function copyToClipboard(element, button) {
    const text = element.textContent.trim();
    
    try {
        await navigator.clipboard.writeText(text);
        
        // Visual feedback
        const originalHTML = button.innerHTML;
        button.innerHTML = `
            <svg class="copy-icon success" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path>
            </svg>
            <span class="copy-text">Copied!</span>
        `;
        button.classList.add('success');
        
        // Announce to screen readers
        announceToScreenReader('Copied to clipboard');
        
        // Reset after 2 seconds
        setTimeout(() => {
            button.innerHTML = originalHTML;
            button.classList.remove('success');
        }, 2000);
        
    } catch (err) {
        console.error('Failed to copy:', err);
        button.innerHTML = `
            <svg class="copy-icon error" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path>
            </svg>
            <span class="copy-text">Failed</span>
        `;
        button.classList.add('error');
        
        setTimeout(() => {
            button.innerHTML = originalHTML;
            button.classList.remove('error');
        }, 2000);
    }
}

/**
 * Add real-time feedback indicators
 */
function addRealTimeFeedback() {
    // Add loading indicators to sections being updated
    const observer = new MutationObserver((mutations) => {
        mutations.forEach((mutation) => {
            if (mutation.type === 'childList' && mutation.addedNodes.length > 0) {
                mutation.addedNodes.forEach(node => {
                    if (node.nodeType === 1) { // Element node
                        // Add tooltips to new content
                        addTooltipsToElement(node);
                        
                        // Add copy buttons to new content
                        if (node.querySelector) {
                            addCopyButtons();
                        }
                    }
                });
            }
        });
    });
    
    // Observe the response area for dynamic content
    const responseArea = document.getElementById('responseArea');
    if (responseArea) {
        observer.observe(responseArea, {
            childList: true,
            subtree: true
        });
    }
}

/**
 * Initialize all interactivity features
 */
function initializeInteractivity() {
    // Add tooltips to existing content
    initializeTooltips();
    
    // Add copy buttons to existing content
    addCopyButtons();
    
    // Set up real-time feedback
    addRealTimeFeedback();
}

// Initialize when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initializeInteractivity);
} else {
    initializeInteractivity();
}

// Re-initialize when new results are rendered
window.addEventListener('resultsRendered', () => {
    setTimeout(initializeInteractivity, 100);
});
