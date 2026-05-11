/**
 * tooltips.js - The Neon Lab Contextual Tooltips
 * Implements "Wait, what's this?" jargon-free analogies for 18-year-old persona.
 */

document.addEventListener('DOMContentLoaded', () => {
    // Financial Terms Dictionary (Analogies)
    const termDictionary = {
        'ROE': "<strong>Return on Equity:</strong> Think of this as the company's 'bang for your buck'. If you gave them ₹100, how much profit did they generate with it? Higher is better.",
        'ROIC': "<strong>Return on Invested Capital:</strong> Like ROE, but includes debt. It's the ultimate measure of how good a company is at turning money (from anywhere) into more money.",
        'P/E': "<strong>Price-to-Earnings Ratio:</strong> How much are you paying for ₹1 of current profit? A high P/E means people expect high growth (or the stock is expensive).",
        'RSI': "<strong>Relative Strength Index:</strong> A momentum speedometer from 0 to 100. Above 70? The stock might be 'overheated'. Below 30? It might be 'on sale'.",
        'MACD': "<strong>Moving Average Convergence Divergence:</strong> Shows if the trend is accelerating or slowing down. Like checking if a car is stepping on the gas or the brakes.",
        'EBITDA': "<strong>EBITDA:</strong> The raw cash profit a business makes from its core operations, ignoring taxes, interest, and paper expenses.",
        'Beta': "<strong>Beta:</strong> A measure of 'bounciness'. Beta > 1 means it bounces higher and lower than the market. Beta < 1 means it's more stable.",
        'Moving Average': "<strong>Moving Average:</strong> Smooths out the daily noise to show the true direction. A 50-day MA is the average price over the last 50 days.",
    };

    // Create Tooltip Element
    const tooltipEl = document.createElement('div');
    tooltipEl.className = 'magic-tooltip glass-panel absolute z-[100] px-4 py-3 text-sm text-text-primary shadow-2xl opacity-0 pointer-events-none transition-opacity duration-200 w-64';
    document.body.appendChild(tooltipEl);

    // Function to bind tooltips (can be called after new content loads)
    window.bindMagicTooltips = () => {
        const triggers = document.querySelectorAll('.magic-tooltip-trigger');
        
        triggers.forEach(trigger => {
            // Prevent multiple bindings
            if (trigger.hasAttribute('data-tooltip-bound')) return;
            trigger.setAttribute('data-tooltip-bound', 'true');

            trigger.addEventListener('mouseenter', (e) => {
                const term = trigger.getAttribute('data-term');
                if (termDictionary[term]) {
                    tooltipEl.innerHTML = termDictionary[term];
                    
                    const rect = trigger.getBoundingClientRect();
                    const top = rect.top + window.scrollY - tooltipEl.offsetHeight - 10;
                    const left = rect.left + window.scrollX - (tooltipEl.offsetWidth / 2) + (rect.width / 2);
                    
                    tooltipEl.style.top = `${top}px`;
                    tooltipEl.style.left = `${left}px`;
                    tooltipEl.style.opacity = '1';
                }
            });

            trigger.addEventListener('mouseleave', () => {
                tooltipEl.style.opacity = '0';
            });
        });
    };

    // Initial binding
    window.bindMagicTooltips();
});
