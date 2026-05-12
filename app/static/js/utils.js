/**
 * EquityLab - Utility Functions
 * Common helpers for HTML escaping, formatting, and data manipulation
 */

/**
 * Escape HTML to prevent XSS
 */
function escapeHtml(text) {
    if (text === null || text === undefined) return '';
    const div = document.createElement('div');
    div.textContent = text.toString();
    return div.innerHTML;
}

/**
 * Get sentiment class for styling based on positive/negative/neutral keywords
 */
function getSentimentClass(sentiment) {
    if (!sentiment) return '';
    const s = sentiment.toLowerCase();
    if (s.includes('positive') || s.includes('favorable') || s.includes('strong')) {
        return 'text-positive';
    } else if (s.includes('negative') || s.includes('unfavorable') || s.includes('weak')) {
        return 'text-negative';
    } else if (s.includes('neutral') || s.includes('mixed')) {
        return 'text-neutral';
    } else {
        return '';
    }
}

/**
 * Format ISO timestamp to readable format
 */
function formatTimestamp(isoString) {
    if (!isoString) return 'Unknown time';
    try {
        const date = new Date(isoString);
        return date.toLocaleString('en-IN', {
            year: 'numeric',
            month: 'short',
            day: 'numeric',
            hour: '2-digit',
            minute: '2-digit',
            timeZoneName: 'short'
        });
    } catch (e) {
        return isoString;
    }
}

/**
 * Format technical indicator label
 */
function formatTechnicalLabel(key) {
    const labelMap = {
        'sma_50': '50-Day SMA',
        'sma_200': '200-Day SMA',
        'current_price': 'Current Price',
        'rsi': 'RSI',
        'period': 'Period',
        'trend_direction': 'Trend',
        'change_1d': '1-Day Change',
        'change_5d': '5-Day Change',
        'change_20d': '20-Day Change'
    };
    
    return labelMap[key] || key.replace(/_/g, ' ').toUpperCase();
}

/**
 * Format technical indicator value
 */
function formatTechnicalValue(key, value) {
    // Percentage changes
    if (key.startsWith('change_')) {
        return `${value >= 0 ? '+' : ''}${value.toFixed(2)}%`;
    }
    
    // RSI
    if (key === 'rsi') {
        return value.toFixed(2);
    }
    
    // Prices and moving averages
    if (key.includes('price') || key.includes('sma')) {
        return `₹${value.toFixed(2)}`;
    }
    
    // Period (integer)
    if (key === 'period') {
        return value.toString();
    }
    
    // Trend direction (capitalize)
    if (key === 'trend_direction') {
        return value.charAt(0).toUpperCase() + value.slice(1);
    }
    
    // Default: 2 decimal places
    if (typeof value === 'number') {
        return value.toFixed(2);
    }
    
    return escapeHtml(value.toString());
}

/**
 * Format alignment classification to human-readable label
 */
function formatAlignmentClassification(classification) {
    const labelMap = {
        'aligned_bullish': '✓ Aligned Bullish',
        'aligned_bearish': '✓ Aligned Bearish',
        'fundamental_led': '→ Fundamental Led',
        'technical_led': '→ Technical Led',
        'conflicted': '⚡ Conflicted Signals',
        'insufficient_data': '? Insufficient Data'
    };
    return labelMap[classification] || 'Unknown';
}

/**
 * Generate unique ID for collapsible sections
 */
let collapsibleCounter = 0;
function getUniqueId(prefix) {
    return `${prefix}_${collapsibleCounter++}`;
}

/**
 * Show reflection acknowledgment when user types
 */
function showReflectionAcknowledgment(element) {
    const acknowledgment = element.nextElementSibling;
    if (acknowledgment && acknowledgment.classList.contains('reflection-acknowledged')) {
        if (element.value.trim().length > 0) {
            acknowledgment.classList.add('show');
        } else {
            acknowledgment.classList.remove('show');
        }
    }
}

// Expose to global scope for minification compatibility
window.escapeHtml = escapeHtml;
window.getSentimentClass = getSentimentClass;
window.formatTimestamp = formatTimestamp;
window.formatTechnicalLabel = formatTechnicalLabel;
window.formatTechnicalValue = formatTechnicalValue;
window.formatAlignmentClassification = formatAlignmentClassification;
window.getUniqueId = getUniqueId;
window.showReflectionAcknowledgment = showReflectionAcknowledgment;

