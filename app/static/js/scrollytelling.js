/**
 * EquityLab - Scrollytelling & Tooltips
 * Implements IntersectionObserver for progressive disclosure
 * and auto-links financial vocabulary to glossary tooltips.
 */

document.addEventListener('DOMContentLoaded', () => {
    // 1. Setup IntersectionObserver for Analyst Thinking boxes
    const setupObservers = () => {
        const observerOptions = {
            root: null,
            rootMargin: '0px 0px -10% 0px',
            threshold: 0.1
        };

        const scrollyObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.remove('scrollytelling-hidden');
                    entry.target.classList.add('scrollytelling-visible');
                    observer.unobserve(entry.target); // Only animate once
                }
            });
        }, observerOptions);

        // Find all elements to animate (we'll run this AFTER results are rendered)
        document.querySelectorAll('.analyst-thinking-box, .why-matters-box, .sectional-overview').forEach(el => {
            // Only add hidden class if it doesn't already have it (to prevent flickering)
            if (!el.classList.contains('scrollytelling-visible')) {
                el.classList.add('scrollytelling-hidden');
                scrollyObserver.observe(el);
            }
        });
    };

    // Dictionary of terms for ELI5 Tooltips
    const glossary = {
        'P/E': 'Price-to-Earnings: How much you pay for ₹1 of the company\'s profit. Lower is usually cheaper.',
        'ROE': 'Return on Equity: The profit a company makes with the money shareholders invested. Higher is better.',
        'Debt to Equity': 'Shows how much the company relies on borrowed money vs. its own money. High debt = higher risk.',
        'RSI': 'Relative Strength Index: A speed gauge for stock prices (0-100). >70 means it might be overpriced, <30 means undervalued.',
        'Moving Average': 'The average price of the stock over the last X days. Smooths out daily noise to show the real trend.',
        'Current Ratio': 'Can the company pay its short-term bills? (Assets / Liabilities). >1.5 is usually safe.',
        'FCF': 'Free Cash Flow: The actual cash left over after the business pays for its operations and investments.',
        'Revenue Growth': 'How fast the company\'s sales are increasing year over year.',
        'Golden Cross': 'When the short-term 50-day average crosses ABOVE the long-term 200-day average. Very bullish.',
        'Death Cross': 'When the 50-day average crosses BELOW the 200-day average. Very bearish.'
    };

    // 2. Setup Glossary Auto-linking
    const processGlossary = (container) => {
        if (!container) return;
        
        // We only want to process text nodes within specific elements to avoid breaking HTML
        const targetSelectors = '.metric-explanation p, .analyst-thinking-box p, .why-matters-box p, .summary-narrative p, .detail-paragraph';
        const elements = container.querySelectorAll(targetSelectors);
        
        elements.forEach(el => {
            // Skip if already processed
            if (el.hasAttribute('data-glossary-processed')) return;
            el.setAttribute('data-glossary-processed', 'true');
            
            let html = el.innerHTML;
            
            // For each term, do a smart replace (word boundaries, not inside tags)
            for (const [term, definition] of Object.entries(glossary)) {
                // Regex: Match term at word boundaries, looking ahead to ensure we aren't inside an HTML tag
                const regex = new RegExp(`\\b(${term.replace(/[-/\\^$*+?.()|[\]{}]/g, '\\$&')})\\b(?![^<]*>)`, 'g');
                
                html = html.replace(regex, `<span class="glossary-term" tabindex="0">$1<div class="glossary-tooltip-overlay">${definition}</div></span>`);
            }
            
            el.innerHTML = html;
        });
    };

    // 3. We need to hook into the rendering lifecycle.
    // Since `renderResults` in results-renderer.js rewrites innerHTML, 
    // we should override it to run our observer setup afterward.
    
    // Check if the global renderResults exists
    if (typeof window.renderResults === 'function') {
        const originalRender = window.renderResults;
        window.renderResults = function(data) {
            // Call original
            originalRender.apply(this, arguments);
            // Apply our enhancements
            setTimeout(() => {
                setupObservers();
                processGlossary(document.getElementById('responseArea'));
            }, 50); // slight delay to ensure DOM is updated
        };
    }
    
    // Also try running immediately for any static content
    setupObservers();
    processGlossary(document.body);
});
