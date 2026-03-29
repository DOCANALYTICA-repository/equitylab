/**
 * EquityLab - Command Palette (Cmd+K)
 * Provides quick actions for power users via a search interface.
 */

document.addEventListener('DOMContentLoaded', () => {
    // 1. Inject the HTML into the body
    const paletteHTML = `
        <div id="cmd-k-modal" class="fixed inset-0 z-50 flex items-start justify-center pt-24 hidden" role="dialog" aria-modal="true">
            <!-- Backdrop -->
            <div id="cmd-k-backdrop" class="fixed inset-0 bg-dark-page/80 backdrop-blur-sm transition-opacity opacity-0"></div>
            
            <!-- Modal panel -->
            <div id="cmd-k-panel" class="relative w-full max-w-2xl bg-dark-surface border border-dark-border rounded-xl shadow-2xl overflow-hidden transform transition-all scale-95 opacity-0">
                <div class="flex items-center px-4 py-3 border-b border-dark-border">
                    <span class="text-text-muted mr-3 text-xl">🔍</span>
                    <input type="text" id="cmd-k-input" class="w-full bg-transparent text-text-primary text-lg focus:outline-none placeholder-text-muted" placeholder="Type a command or search..." autocomplete="off">
                    <span class="ml-3 text-xs text-text-muted bg-dark-elevated px-2 py-1 rounded border border-dark-border">ESC</span>
                </div>
                
                <div id="cmd-k-results" class="max-h-96 overflow-y-auto p-2">
                    <!-- Results injected here -->
                </div>
            </div>
        </div>
    `;
    
    document.body.insertAdjacentHTML('beforeend', paletteHTML);
    
    const modal = document.getElementById('cmd-k-modal');
    const backdrop = document.getElementById('cmd-k-backdrop');
    const panel = document.getElementById('cmd-k-panel');
    const input = document.getElementById('cmd-k-input');
    const resultsContainer = document.getElementById('cmd-k-results');
    
    // 2. Define standard actions
    const defaultActions = [
        { id: 'analyze', title: 'Start New Analysis', icon: '⚡', action: () => window.location.href = '/app' },
        { id: 'dashboard', title: 'Go to Dashboard', icon: '📊', action: () => window.location.href = '/dashboard' },
        { id: 'learn', title: 'Learning Hub', icon: '📚', action: () => window.location.href = '/learn' },
        { id: 'quiz-fund', title: 'Quiz: Fundamentals', icon: '📈', action: () => window.location.href = '/learn/quiz?topic=fundamental&difficulty=beginner' },
        { id: 'quiz-tech', title: 'Quiz: Technicals', icon: '📉', action: () => window.location.href = '/learn/quiz?topic=technical&difficulty=intermediate' },
        { id: 'quiz-ind', title: 'Quiz: Industry Context', icon: '🏭', action: () => window.location.href = '/learn/quiz?topic=industry&difficulty=beginner' },
        { id: 'theme', title: 'Toggle Theme', icon: '🌗', action: () => {
            const btn = document.getElementById('theme-toggle');
            if (btn) btn.click();
            closeModal();
        }}
    ];
    
    // Popular Indian stocks for the "Analyze X" dynamic feature
    const popularStocks = ['RELIANCE', 'TCS', 'HDFCBANK', 'INFY', 'ICICIBANK', 'SBIN', 'BHARTIARTL', 'ITC', 'LT', 'BAJFINANCE'];
    
    let isShowing = false;
    let selectedIndex = 0;
    let currentResults = [];
    
    // 3. Setup Listeners
    // Cmd+K / Ctrl+K
    document.addEventListener('keydown', (e) => {
        if ((e.metaKey || e.ctrlKey) && e.key === 'k') {
            e.preventDefault();
            toggleModal();
        }
    });
    
    // Escape
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && isShowing) {
            closeModal();
        }
    });
    
    // Click outside
    backdrop.addEventListener('click', closeModal);
    
    // Input handling
    input.addEventListener('input', (e) => {
        renderResults(e.target.value);
    });
    
    // Navigation (up/down/enter)
    input.addEventListener('keydown', (e) => {
        if (!isShowing) return;
        
        if (e.key === 'ArrowDown') {
            e.preventDefault();
            selectedIndex = Math.min(selectedIndex + 1, currentResults.length - 1);
            updateSelection();
        } else if (e.key === 'ArrowUp') {
            e.preventDefault();
            selectedIndex = Math.max(selectedIndex - 1, 0);
            updateSelection();
        } else if (e.key === 'Enter') {
            e.preventDefault();
            if (currentResults[selectedIndex]) {
                currentResults[selectedIndex].action();
            }
        }
    });
    
    // 4. Core Logic
    function toggleModal() {
        if (isShowing) {
            closeModal();
        } else {
            openModal();
        }
    }
    
    function openModal() {
        isShowing = true;
        modal.classList.remove('hidden');
        // Trigger reflow
        void modal.offsetWidth;
        
        backdrop.classList.add('opacity-100');
        backdrop.classList.remove('opacity-0');
        
        panel.classList.add('scale-100', 'opacity-100');
        panel.classList.remove('scale-95', 'opacity-0');
        
        input.value = '';
        renderResults('');
        input.focus();
    }
    
    function closeModal() {
        isShowing = false;
        
        backdrop.classList.remove('opacity-100');
        backdrop.classList.add('opacity-0');
        
        panel.classList.remove('scale-100', 'opacity-100');
        panel.classList.add('scale-95', 'opacity-0');
        
        setTimeout(() => {
            if (!isShowing) {
                modal.classList.add('hidden');
            }
        }, 200);
    }
    
    function renderResults(query) {
        query = query.toLowerCase().trim();
        
        if (!query) {
            currentResults = [...defaultActions];
        } else {
            // Filter actions
            let filtered = defaultActions.filter(action => 
                action.title.toLowerCase().includes(query)
            );
            
            // Dynamic "Analyze" stock
            let analyzeMatches = popularStocks.filter(stock => stock.toLowerCase().includes(query));
            
            // If the user typed something completely custom, offer to analyze it explicitly
            if (!analyzeMatches.length && query.length >= 2 && !defaultActions.some(a => a.title.toLowerCase().includes(query))) {
                let ticker = query.toUpperCase();
                if (!ticker.includes('.NS')) ticker += '.NS';
                
                filtered.unshift({
                    id: 'custom-analyze',
                    title: `Analyze ${ticker}`,
                    icon: '🚀',
                    action: () => triggerAnalysis(ticker)
                });
            }
            
            // Add popular stock matches
            analyzeMatches.forEach(stock => {
                filtered.unshift({
                    id: `analyze-${stock}`,
                    title: `Analyze ${stock}.NS`,
                    icon: '🔬',
                    action: () => triggerAnalysis(`${stock}.NS`)
                });
            });
            
            currentResults = filtered.slice(0, 8); // Max 8 results
        }
        
        selectedIndex = 0;
        
        if (currentResults.length === 0) {
            resultsContainer.innerHTML = `
                <div class="px-4 py-8 text-center text-text-muted">
                    <div class="text-3xl mb-2">🤷‍♂️</div>
                    <p>No commands found</p>
                </div>
            `;
            return;
        }
        
        let html = '<div class="space-y-1">';
        currentResults.forEach((result, idx) => {
            html += `
                <div class="cmd-item flex items-center px-4 py-3 rounded-lg cursor-pointer text-text-primary" id="cmd-item-${idx}" data-idx="${idx}">
                    <span class="mr-3 text-xl">${result.icon}</span>
                    <span class="font-medium">${result.title}</span>
                    <span class="ml-auto text-xs text-text-muted opacity-0 arrow-indicator">↵</span>
                </div>
            `;
        });
        html += '</div>';
        
        resultsContainer.innerHTML = html;
        
        // Add click listeners to items
        document.querySelectorAll('.cmd-item').forEach(item => {
            item.addEventListener('mouseenter', (e) => {
                selectedIndex = parseInt(e.currentTarget.getAttribute('data-idx'));
                updateSelection();
            });
            item.addEventListener('click', (e) => {
                const idx = parseInt(e.currentTarget.getAttribute('data-idx'));
                currentResults[idx].action();
            });
        });
        
        updateSelection();
    }
    
    function updateSelection() {
        document.querySelectorAll('.cmd-item').forEach((item, idx) => {
            if (idx === selectedIndex) {
                item.classList.add('bg-accent-fundamental', 'bg-opacity-20');
                item.querySelector('.arrow-indicator').classList.remove('opacity-0');
                item.scrollIntoView({ block: 'nearest' });
            } else {
                item.classList.remove('bg-accent-fundamental', 'bg-opacity-20');
                item.querySelector('.arrow-indicator').classList.add('opacity-0');
            }
        });
    }
    
    function triggerAnalysis(ticker) {
        // Find if we are on the index page
        if (window.location.pathname === '/app') {
            const input = document.getElementById('stock_ticker');
            if (input) {
                input.value = ticker;
                closeModal();
                const form = document.getElementById('analysisForm');
                if (form) setTimeout(() => form.dispatchEvent(new Event('submit', { cancelable: true, bubbles: true })), 100);
            }
        } else {
            // Wait, we need to pass this state to /app. The easiest way is redirecting with query param.
            // But we don't have query param logic natively yet. We can use sessionStorage.
            sessionStorage.setItem('pendingAnalysis', ticker);
            window.location.href = '/app';
        }
    }
});
