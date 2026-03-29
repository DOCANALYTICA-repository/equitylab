/**
 * Form Enhancements Module
 * Handles validation, autocomplete, recent searches, and loading states
 */

// Recent searches storage key
const RECENT_SEARCHES_KEY = 'equitylab_recent_searches';
const MAX_RECENT_SEARCHES = 10;

/**
 * Get recent searches from localStorage
 */
function getRecentSearches() {
    try {
        const searches = localStorage.getItem(RECENT_SEARCHES_KEY);
        return searches ? JSON.parse(searches) : [];
    } catch (error) {
        console.error('Error loading recent searches:', error);
        return [];
    }
}

/**
 * Add ticker to recent searches
 */
function addRecentSearch(ticker) {
    try {
        let searches = getRecentSearches();
        
        // Remove duplicates (case-insensitive)
        searches = searches.filter(s => s.toUpperCase() !== ticker.toUpperCase());
        
        // Add to beginning
        searches.unshift(ticker.toUpperCase());
        
        // Limit to MAX_RECENT_SEARCHES
        searches = searches.slice(0, MAX_RECENT_SEARCHES);
        
        localStorage.setItem(RECENT_SEARCHES_KEY, JSON.stringify(searches));
    } catch (error) {
        console.error('Error saving recent search:', error);
    }
}

/**
 * Clear all recent searches
 */
function clearRecentSearches() {
    try {
        localStorage.removeItem(RECENT_SEARCHES_KEY);
        renderRecentSearches();
    } catch (error) {
        console.error('Error clearing recent searches:', error);
    }
}

/**
 * Render recent searches dropdown
 */
function renderRecentSearches() {
    const container = document.getElementById('recentSearchesContainer');
    if (!container) return;
    
    const searches = getRecentSearches();
    
    if (searches.length === 0) {
        container.innerHTML = '';
        container.classList.add('hidden');
        return;
    }
    
    let html = '<div class="bg-dark-surface border border-dark-border rounded-lg p-4 mb-4">';
    html += '<div class="flex items-center justify-between mb-3">';
    html += '<h3 class="text-sm font-semibold text-text-primary">Recent Searches</h3>';
    html += '<button type="button" onclick="clearRecentSearches()" class="text-xs text-text-muted hover:text-text-primary transition-colors">Clear All</button>';
    html += '</div>';
    html += '<div class="flex flex-wrap gap-2">';
    
    searches.forEach(ticker => {
        html += `<button type="button" onclick="fillTickerFromRecent('${ticker}')" class="px-3 py-1.5 bg-dark-elevated border border-dark-border rounded-md text-sm text-text-primary hover:bg-dark-hover hover:border-accent-fundamental transition-all">
            ${escapeHtml(ticker)}
        </button>`;
    });
    
    html += '</div></div>';
    container.innerHTML = html;
    container.classList.remove('hidden');
}

/**
 * Fill ticker input from recent search
 */
function fillTickerFromRecent(ticker) {
    const input = document.getElementById('stock_ticker');
    if (input) {
        input.value = ticker;
        input.focus();
        validateTickerInput();
    }
}

/**
 * Validate ticker input in real-time
 */
function validateTickerInput() {
    const input = document.getElementById('stock_ticker');
    const feedback = document.getElementById('tickerValidationFeedback');
    
    if (!input || !feedback) return;
    
    const value = input.value.trim().toUpperCase();
    
    // Clear if empty
    if (value === '') {
        feedback.innerHTML = '';
        feedback.classList.add('hidden');
        input.classList.remove('border-status-success', 'border-status-danger');
        return;
    }
    
    // Check format: Should end with .NS or .BO for Indian stocks
    const isValidFormat = /^[A-Z0-9&]+\.(NS|BO)$/i.test(value);
    const hasNSorBO = /\.(NS|BO)$/i.test(value);
    
    if (isValidFormat) {
        // Valid format
        feedback.innerHTML = '<div class="flex items-center gap-2 text-status-success text-sm"><svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"/></svg><span>Valid ticker format</span></div>';
        feedback.classList.remove('hidden');
        input.classList.remove('border-status-danger');
        input.classList.add('border-status-success');
    } else if (!hasNSorBO && value.length > 0) {
        // Missing .NS or .BO
        feedback.innerHTML = '<div class="flex items-center gap-2 text-status-warning text-sm"><svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM11 13a1 1 0 11-2 0 1 1 0 012 0zm-1-8a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clip-rule="evenodd"/></svg><span>Add .NS for NSE or .BO for BSE (e.g., RELIANCE.NS)</span></div>';
        feedback.classList.remove('hidden');
        input.classList.remove('border-status-success');
        input.classList.add('border-status-danger');
    } else {
        // Other validation issues
        feedback.innerHTML = '<div class="flex items-center gap-2 text-status-danger text-sm"><svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clip-rule="evenodd"/></svg><span>Invalid ticker format</span></div>';
        feedback.classList.remove('hidden');
        input.classList.remove('border-status-success');
        input.classList.add('border-status-danger');
    }
}

/**
 * Show enhanced loading state
 */
function showLoadingState() {
    const responseArea = document.getElementById('responseArea');
    const submitBtn = document.querySelector('button[type="submit"]');
    
    // Disable submit button
    if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.innerHTML = '<svg class="animate-spin h-5 w-5 mr-2 inline-block" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path></svg>Analyzing...';
    }
    
    // Show skeleton loading
    responseArea.innerHTML = `
        <div class="space-y-6 animate-pulse">
            <div class="card">
                <div class="card-body space-y-4">
                    <div class="h-8 bg-dark-hover rounded w-3/4"></div>
                    <div class="h-4 bg-dark-hover rounded w-2/5"></div>
                </div>
            </div>
            
            <div class="card">
                <div class="card-body">
                    <div class="h-12 bg-dark-hover rounded mb-4"></div>
                    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                        <div class="h-32 bg-dark-hover rounded"></div>
                        <div class="h-32 bg-dark-hover rounded"></div>
                        <div class="h-32 bg-dark-hover rounded"></div>
                    </div>
                </div>
            </div>
            
            <div class="card">
                <div class="card-body space-y-2">
                    <div class="h-4 bg-dark-hover rounded"></div>
                    <div class="h-4 bg-dark-hover rounded w-3/5"></div>
                    <div class="h-4 bg-dark-hover rounded w-4/5"></div>
                </div>
            </div>
            
            <div class="text-center text-text-muted py-8">
                <p class="text-lg mb-2">🔍 Analyzing stock data...</p>
                <p class="text-sm">This may take a few moments</p>
            </div>
        </div>
    `;
    responseArea.classList.add('show');
}

/**
 * Reset form state after analysis
 */
function resetFormState() {
    const submitBtn = document.querySelector('button[type="submit"]');
    
    if (submitBtn) {
        submitBtn.disabled = false;
        submitBtn.innerHTML = 'Run Analysis';
    }
}

/**
 * Initialize form enhancements
 */
function initializeFormEnhancements() {
    const tickerInput = document.getElementById('stock_ticker');
    
    if (tickerInput) {
        // Real-time validation
        tickerInput.addEventListener('input', validateTickerInput);
        tickerInput.addEventListener('blur', validateTickerInput);
        
        // Auto-uppercase
        tickerInput.addEventListener('input', function() {
            this.value = this.value.toUpperCase();
        });
        
        // Add autocomplete suggestions
        tickerInput.setAttribute('autocomplete', 'off');
        tickerInput.setAttribute('spellcheck', 'false');
    }
    
    // Render recent searches on page load
    renderRecentSearches();
    
    // Handle form submission to save recent search
    const form = document.getElementById('analysisForm');
    if (form) {
        form.addEventListener('submit', function(e) {
            const ticker = tickerInput.value.trim().toUpperCase();
            if (ticker) {
                addRecentSearch(ticker);
            }
        });
    }
}

// Initialize when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initializeFormEnhancements);
} else {
    initializeFormEnhancements();
}
