/**
 * User Guidance Module
 * Onboarding, contextual help, and educational features
 */

// Check if user has seen onboarding
const ONBOARDING_KEY = 'equitylab_onboarding_complete';
const HELP_DISMISSED_KEY = 'equitylab_help_dismissed';

/**
 * Show onboarding modal for first-time users
 */
function showOnboarding() {
    // Check if already completed
    if (localStorage.getItem(ONBOARDING_KEY)) {
        return;
    }
    
    const modal = createOnboardingModal();
    document.body.appendChild(modal);
    
    // Animate in
    setTimeout(() => modal.classList.add('show'), 10);
    
    // Focus trap
    addFocusTrap(modal);
    
    // Announce to screen readers
    announceToScreenReader('Welcome to EquityLab. Please review the introduction.');
}

/**
 * Create onboarding modal
 */
function createOnboardingModal() {
    const modal = document.createElement('div');
    modal.className = 'modal-overlay';
    modal.id = 'onboarding-modal';
    modal.setAttribute('role', 'dialog');
    modal.setAttribute('aria-labelledby', 'onboarding-title');
    modal.setAttribute('aria-modal', 'true');
    
    modal.innerHTML = `
        <div class="modal-content onboarding-content">
            <button class="modal-close" onclick="closeOnboarding(true)" aria-label="Close onboarding">
                <svg fill="none" stroke="currentColor" viewBox="0 0 24 24" width="24" height="24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path>
                </svg>
            </button>
            
            <div class="onboarding-header">
                <h2 id="onboarding-title" class="text-3xl font-bold text-text-primary mb-2">
                    Welcome to EquityLab! 🎓
                </h2>
                <p class="text-text-secondary">Your educational platform for transparent stock analysis</p>
            </div>
            
            <div class="onboarding-body">
                <div class="onboarding-step">
                    <div class="step-icon">📊</div>
                    <h3 class="text-xl font-semibold text-text-primary mb-2">What is EquityLab?</h3>
                    <p class="text-text-secondary">
                        EquityLab helps you understand stock analysis through transparent, explainable insights. 
                        We show you <strong>how</strong> analysis works, not just what to do.
                    </p>
                </div>
                
                <div class="onboarding-step">
                    <div class="step-icon">🔍</div>
                    <h3 class="text-xl font-semibold text-text-primary mb-2">How it works</h3>
                    <ol class="text-text-secondary space-y-2 ml-6">
                        <li><strong>1. Enter a ticker:</strong> Use NSE format (e.g., RELIANCE.NS)</li>
                        <li><strong>2. Choose analysis types:</strong> Select fundamental, technical, or industry analysis</li>
                        <li><strong>3. Adjust weights:</strong> Control which metrics matter most to you</li>
                        <li><strong>4. Explore results:</strong> Get detailed explanations for every insight</li>
                    </ol>
                </div>
                
                <div class="onboarding-step">
                    <div class="step-icon">💡</div>
                    <h3 class="text-xl font-semibold text-text-primary mb-2">Helpful Features</h3>
                    <ul class="text-text-secondary space-y-2">
                        <li><strong>Hover tooltips:</strong> Technical terms are underlined - hover for definitions</li>
                        <li><strong>Copy insights:</strong> Click copy buttons to save key findings</li>
                        <li><strong>Collapsible sections:</strong> Expand/collapse to focus on what matters</li>
                        <li><strong>Recent searches:</strong> Quick access to your previous analyses</li>
                    </ul>
                </div>
                
                <div class="onboarding-step bg-accent-fundamental bg-opacity-10 border border-accent-fundamental rounded-lg p-4">
                    <p class="text-text-primary">
                        <strong>⚠️ Important:</strong> EquityLab is for educational purposes only. 
                        This is not investment advice. Always do your own research before making investment decisions.
                    </p>
                </div>
            </div>
            
            <div class="onboarding-footer">
                <label class="flex items-center gap-2 text-text-secondary">
                    <input type="checkbox" id="dont-show-again" class="w-4 h-4">
                    <span>Don't show this again</span>
                </label>
                <button onclick="closeOnboarding()" class="btn btn-primary">
                    Get Started
                </button>
            </div>
        </div>
    `;
    
    return modal;
}

/**
 * Close onboarding modal
 */
function closeOnboarding(skipOnly = false) {
    const modal = document.getElementById('onboarding-modal');
    if (!modal) return;
    
    const dontShowAgain = document.getElementById('dont-show-again')?.checked || !skipOnly;
    
    if (dontShowAgain) {
        localStorage.setItem(ONBOARDING_KEY, 'true');
    }
    
    modal.classList.remove('show');
    setTimeout(() => modal.remove(), 300);
    
    // Return focus to first interactive element
    document.querySelector('input, button')?.focus();
}

/**
 * Add contextual help icons
 */
function addContextualHelp() {
    const helpPoints = [
        {
            selector: '#stock_ticker',
            title: 'Stock Ticker Format',
            content: 'Enter the NSE ticker symbol followed by .NS (e.g., RELIANCE.NS for Reliance Industries, TCS.NS for Tata Consultancy Services). For BSE stocks, use .BO suffix.',
            position: 'right'
        },
        {
            selector: '[name="analysis_types"]',
            title: 'Analysis Types',
            content: '<strong>Fundamental:</strong> Financial health metrics<br><strong>Technical:</strong> Price patterns and momentum<br><strong>Industry:</strong> Sector comparisons and context',
            position: 'right'
        },
        {
            selector: '[name="weight_roe"]',
            title: 'Metric Weights',
            content: 'Adjust how much each metric influences the analysis. Higher weights (60-100) make a metric more important, lower weights (0-40) reduce its impact.',
            position: 'right'
        }
    ];
    
    helpPoints.forEach(point => {
        const element = document.querySelector(point.selector);
        if (!element) return;
        
        // Don't add if already exists
        const parent = element.closest('.form-group, div');
        if (!parent || parent.querySelector('.help-icon')) return;
        
        const helpIcon = document.createElement('button');
        helpIcon.className = 'help-icon';
        helpIcon.type = 'button';
        helpIcon.innerHTML = `
            <svg fill="none" stroke="currentColor" viewBox="0 0 24 24" width="20" height="20">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path>
            </svg>
        `;
        helpIcon.setAttribute('aria-label', `Help: ${point.title}`);
        helpIcon.onclick = () => showHelpPopover(helpIcon, point);
        
        // Position icon
        if (element.tagName === 'INPUT') {
            const label = parent.querySelector('label');
            if (label && !label.querySelector('.help-icon')) {
                label.style.display = 'flex';
                label.style.alignItems = 'center';
                label.style.gap = '0.5rem';
                label.appendChild(helpIcon);
            }
        } else {
            parent.style.position = 'relative';
            helpIcon.style.position = 'absolute';
            helpIcon.style.top = '0.5rem';
            helpIcon.style.right = '0.5rem';
            parent.appendChild(helpIcon);
        }
    });
}

/**
 * Show help popover
 */
function showHelpPopover(trigger, helpPoint) {
    // Remove existing popover
    document.querySelector('.help-popover')?.remove();
    
    const popover = document.createElement('div');
    popover.className = 'help-popover';
    popover.setAttribute('role', 'tooltip');
    popover.innerHTML = `
        <div class="help-popover-header">
            <h4 class="font-semibold text-text-primary">${helpPoint.title}</h4>
            <button class="help-popover-close" onclick="this.closest('.help-popover').remove()" aria-label="Close help">
                <svg fill="none" stroke="currentColor" viewBox="0 0 24 24" width="16" height="16">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path>
                </svg>
            </button>
        </div>
        <div class="help-popover-body text-text-secondary">
            ${helpPoint.content}
        </div>
    `;
    
    document.body.appendChild(popover);
    
    // Position popover
    const rect = trigger.getBoundingClientRect();
    const popoverRect = popover.getBoundingClientRect();
    
    let left = rect.right + 10;
    let top = rect.top + (rect.height / 2) - (popoverRect.height / 2);
    
    // Keep within viewport
    if (left + popoverRect.width > window.innerWidth - 10) {
        left = rect.left - popoverRect.width - 10;
        popover.classList.add('left');
    }
    
    if (top < 10) top = 10;
    if (top + popoverRect.height > window.innerHeight - 10) {
        top = window.innerHeight - popoverRect.height - 10;
    }
    
    popover.style.left = `${left}px`;
    popover.style.top = `${top}px`;
    
    setTimeout(() => popover.classList.add('show'), 10);
    
    // Close on outside click
    setTimeout(() => {
        document.addEventListener('click', function closePopover(e) {
            if (!popover.contains(e.target) && e.target !== trigger) {
                popover.remove();
                document.removeEventListener('click', closePopover);
            }
        });
    }, 100);
}

/**
 * Add analysis type descriptions
 */
function enhanceAnalysisTypeDescriptions() {
    const descriptions = {
        'fundamental': 'Examines financial health through metrics like ROE, revenue growth, and debt ratios. Best for understanding company profitability and stability.',
        'technical': 'Analyzes price patterns, momentum indicators (RSI), and moving averages. Best for timing entry/exit points.',
        'industry': 'Compares company performance against sector peers and industry benchmarks. Best for context and competitive positioning.'
    };
    
    document.querySelectorAll('[name="analysis_types"]').forEach(checkbox => {
        const value = checkbox.value;
        const description = descriptions[value];
        
        if (description) {
            const container = checkbox.closest('label');
            const existingDesc = container.querySelector('.analysis-description');
            
            if (!existingDesc) {
                const descElement = document.createElement('p');
                descElement.className = 'analysis-description text-text-muted text-xs mt-2 ml-12';
                descElement.textContent = description;
                container.appendChild(descElement);
            }
        }
    });
}

/**
 * Make quiz more discoverable
 */
function enhanceQuizDiscoverability() {
    // This will be called after results are rendered
    // Add a prominent "Test Your Understanding" section
    const responseArea = document.getElementById('responseArea');
    if (!responseArea) return;
    
    const observer = new MutationObserver(() => {
        const quizSection = document.querySelector('[data-section-id="section-quiz"]');
        if (quizSection && !document.getElementById('quiz-callout')) {
            const callout = document.createElement('div');
            callout.id = 'quiz-callout';
            callout.className = 'quiz-callout card mb-6 bg-gradient-to-r from-accent-judgment to-accent-fundamental';
            callout.innerHTML = `
                <div class="card-body flex items-center justify-between">
                    <div>
                        <h3 class="text-xl font-bold text-white mb-1">🎯 Test Your Understanding</h3>
                        <p class="text-white text-opacity-90">Answer questions to reinforce what you've learned</p>
                    </div>
                    <button onclick="document.querySelector('[data-section-id=\\"section-quiz\\"]')?.scrollIntoView({behavior: 'smooth'})" class="btn bg-white text-accent-judgment hover:bg-opacity-90">
                        Take Quiz
                    </button>
                </div>
            `;
            
            // Insert before results
            responseArea.insertBefore(callout, responseArea.firstChild);
        }
    });
    
    observer.observe(responseArea, { childList: true, subtree: true });
}

/**
 * Add keyboard shortcuts guide
 */
function addKeyboardShortcutsGuide() {
    const guide = document.createElement('button');
    guide.className = 'keyboard-shortcuts-trigger';
    guide.innerHTML = '⌨️';
    guide.setAttribute('aria-label', 'Keyboard shortcuts');
    guide.title = 'Keyboard shortcuts';
    guide.onclick = showKeyboardShortcuts;
    
    document.body.appendChild(guide);
}

/**
 * Show keyboard shortcuts modal
 */
function showKeyboardShortcuts() {
    const modal = document.createElement('div');
    modal.className = 'modal-overlay';
    modal.innerHTML = `
        <div class="modal-content">
            <div class="modal-header">
                <h3 class="text-2xl font-bold text-text-primary">Keyboard Shortcuts</h3>
                <button onclick="this.closest('.modal-overlay').remove()" class="modal-close" aria-label="Close">×</button>
            </div>
            <div class="modal-body">
                <div class="shortcuts-list">
                    <div class="shortcut-item">
                        <kbd>Tab</kbd>
                        <span>Navigate between elements</span>
                    </div>
                    <div class="shortcut-item">
                        <kbd>Enter</kbd>
                        <span>Activate buttons and links</span>
                    </div>
                    <div class="shortcut-item">
                        <kbd>Space</kbd>
                        <span>Toggle checkboxes and expand sections</span>
                    </div>
                    <div class="shortcut-item">
                        <kbd>Esc</kbd>
                        <span>Close modals and tooltips</span>
                    </div>
                    <div class="shortcut-item">
                        <kbd>Arrow Keys</kbd>
                        <span>Navigate within groups</span>
                    </div>
                </div>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
    setTimeout(() => modal.classList.add('show'), 10);
}

/**
 * Initialize user guidance features
 */
function initializeUserGuidance() {
    // Show onboarding for first-time users
    showOnboarding();
    
    // Add contextual help icons
    addContextualHelp();
    
    // Enhance analysis type descriptions
    enhanceAnalysisTypeDescriptions();
    
    // Make quiz more discoverable
    enhanceQuizDiscoverability();
    
    // Add keyboard shortcuts guide
    addKeyboardShortcutsGuide();
}

// Expose to global scope for minification compatibility
window.showOnboarding = showOnboarding;
window.closeOnboarding = closeOnboarding;
window.showHelpPopover = showHelpPopover;
window.showKeyboardShortcuts = showKeyboardShortcuts;
window.initializeUserGuidance = initializeUserGuidance;

// Initialize when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initializeUserGuidance);
} else {
    initializeUserGuidance();
}
