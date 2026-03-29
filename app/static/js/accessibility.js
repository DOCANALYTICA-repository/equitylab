/**
 * Accessibility Enhancements Module
 * ARIA labels, keyboard navigation, screen reader announcements, and inclusive design
 */

/**
 * Announce message to screen readers
 */
function announceToScreenReader(message, priority = 'polite') {
    let announcer = document.getElementById('sr-announcer');
    
    if (!announcer) {
        announcer = document.createElement('div');
        announcer.id = 'sr-announcer';
        announcer.className = 'sr-only';
        announcer.setAttribute('role', 'status');
        announcer.setAttribute('aria-live', priority);
        announcer.setAttribute('aria-atomic', 'true');
        document.body.appendChild(announcer);
    }
    
    // Clear and set new message
    announcer.textContent = '';
    setTimeout(() => {
        announcer.textContent = message;
    }, 100);
}

/**
 * Add ARIA labels to interactive elements
 */
function enhanceAriaLabels() {
    // Form inputs
    document.querySelectorAll('input[type="checkbox"]').forEach(checkbox => {
        if (!checkbox.getAttribute('aria-label')) {
            const label = checkbox.closest('label')?.textContent.trim() || 'Option';
            checkbox.setAttribute('aria-label', label);
        }
    });
    
    // Range sliders
    document.querySelectorAll('input[type="range"]').forEach(slider => {
        if (!slider.getAttribute('aria-label')) {
            const name = slider.name.replace('weight_', '').replace(/_/g, ' ');
            slider.setAttribute('aria-label', `${name} weight: ${slider.value}`);
        }
        
        // Update aria-label on change
        slider.addEventListener('input', function() {
            const name = this.name.replace('weight_', '').replace(/_/g, ' ');
            this.setAttribute('aria-label', `${name} weight: ${this.value}`);
        });
        
        // Add aria-valuemin, max, now
        slider.setAttribute('aria-valuemin', slider.min);
        slider.setAttribute('aria-valuemax', slider.max);
        slider.setAttribute('aria-valuenow', slider.value);
        slider.setAttribute('role', 'slider');
        
        slider.addEventListener('input', function() {
            this.setAttribute('aria-valuenow', this.value);
        });
    });
    
    // Buttons
    document.querySelectorAll('button:not([aria-label])').forEach(button => {
        const text = button.textContent.trim();
        if (text && text.length < 50) {
            button.setAttribute('aria-label', text);
        }
    });
    
    // Cards and sections
    document.querySelectorAll('.card').forEach((card, index) => {
        if (!card.getAttribute('role')) {
            card.setAttribute('role', 'article');
        }
        
        const heading = card.querySelector('h1, h2, h3, h4, h5, h6');
        if (heading && !card.getAttribute('aria-labelledby')) {
            if (!heading.id) {
                heading.id = `card-heading-${index}`;
            }
            card.setAttribute('aria-labelledby', heading.id);
        }
    });
}

/**
 * Improve keyboard navigation
 */
function enhanceKeyboardNavigation() {
    // Skip to main content link
    if (!document.getElementById('skip-to-main')) {
        const skipLink = document.createElement('a');
        skipLink.id = 'skip-to-main';
        skipLink.href = '#analysisForm';
        skipLink.className = 'skip-link';
        skipLink.textContent = 'Skip to main content';
        document.body.insertBefore(skipLink, document.body.firstChild);
    }
    
    // Focus management for modals and dynamic content
    document.addEventListener('keydown', (e) => {
        // Escape key closes tooltips, modals, etc.
        if (e.key === 'Escape') {
            hideTooltip();
            closeOnboarding();
            
            // Close any open modals
            document.querySelectorAll('.modal.show, .dropdown.open').forEach(el => {
                el.classList.remove('show', 'open');
            });
        }
    });
    
    // Focus visible indicator enhancement
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Tab') {
            document.body.classList.add('keyboard-navigation');
        }
    });
    
    document.addEventListener('mousedown', () => {
        document.body.classList.remove('keyboard-navigation');
    });
    
    // Arrow key navigation for radio/checkbox groups
    document.querySelectorAll('[role="group"], [role="radiogroup"]').forEach(group => {
        const items = group.querySelectorAll('input[type="checkbox"], input[type="radio"]');
        
        items.forEach((item, index) => {
            item.addEventListener('keydown', (e) => {
                let nextIndex;
                
                if (e.key === 'ArrowDown' || e.key === 'ArrowRight') {
                    e.preventDefault();
                    nextIndex = (index + 1) % items.length;
                    items[nextIndex].focus();
                } else if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') {
                    e.preventDefault();
                    nextIndex = (index - 1 + items.length) % items.length;
                    items[nextIndex].focus();
                }
            });
        });
    });
}

/**
 * Add visual patterns in addition to colors (for colorblind users)
 */
function enhanceColorIndependence() {
    // Add icons to trend indicators
    document.querySelectorAll('.trend-badge, .confidence-badge').forEach(badge => {
        const text = badge.textContent.toLowerCase();
        
        // Trend icons
        if (text.includes('improving') || text.includes('positive') || text.includes('bullish')) {
            if (!badge.querySelector('.trend-icon')) {
                const icon = document.createElement('span');
                icon.className = 'trend-icon';
                icon.innerHTML = '↗';
                icon.setAttribute('aria-hidden', 'true');
                badge.prepend(icon);
            }
        } else if (text.includes('declining') || text.includes('negative') || text.includes('bearish')) {
            if (!badge.querySelector('.trend-icon')) {
                const icon = document.createElement('span');
                icon.className = 'trend-icon';
                icon.innerHTML = '↘';
                icon.setAttribute('aria-hidden', 'true');
                badge.prepend(icon);
            }
        } else if (text.includes('stable') || text.includes('neutral')) {
            if (!badge.querySelector('.trend-icon')) {
                const icon = document.createElement('span');
                icon.className = 'trend-icon';
                icon.innerHTML = '→';
                icon.setAttribute('aria-hidden', 'true');
                badge.prepend(icon);
            }
        }
        
        // Confidence icons
        if (text.includes('high') && text.includes('confidence')) {
            badge.style.borderStyle = 'solid';
            badge.style.borderWidth = '2px';
        } else if (text.includes('low') && text.includes('confidence')) {
            badge.style.borderStyle = 'dashed';
            badge.style.borderWidth = '2px';
        } else if (text.includes('medium') && text.includes('confidence')) {
            badge.style.borderStyle = 'dotted';
            badge.style.borderWidth = '2px';
        }
    });
    
    // Add patterns to status indicators
    document.querySelectorAll('.status-success, .status-danger, .status-warning').forEach(status => {
        if (!status.querySelector('.status-icon')) {
            const icon = document.createElement('span');
            icon.className = 'status-icon';
            icon.setAttribute('aria-hidden', 'true');
            
            if (status.classList.contains('status-success')) {
                icon.innerHTML = '✓';
            } else if (status.classList.contains('status-danger')) {
                icon.innerHTML = '✗';
            } else if (status.classList.contains('status-warning')) {
                icon.innerHTML = '⚠';
            }
            
            status.prepend(icon);
        }
    });
}

/**
 * Add focus trap for modals
 */
function addFocusTrap(container) {
    const focusableElements = container.querySelectorAll(
        'a[href], button:not([disabled]), textarea:not([disabled]), input:not([disabled]), select:not([disabled]), [tabindex]:not([tabindex="-1"])'
    );
    
    if (focusableElements.length === 0) return;
    
    const firstElement = focusableElements[0];
    const lastElement = focusableElements[focusableElements.length - 1];
    
    container.addEventListener('keydown', (e) => {
        if (e.key !== 'Tab') return;
        
        if (e.shiftKey) {
            if (document.activeElement === firstElement) {
                e.preventDefault();
                lastElement.focus();
            }
        } else {
            if (document.activeElement === lastElement) {
                e.preventDefault();
                firstElement.focus();
            }
        }
    });
    
    // Focus first element when trap is activated
    firstElement.focus();
}

/**
 * Initialize accessibility features
 */
function initializeAccessibility() {
    enhanceAriaLabels();
    enhanceKeyboardNavigation();
    enhanceColorIndependence();
    
    // Add live region for dynamic content announcements
    if (!document.getElementById('sr-announcer')) {
        const announcer = document.createElement('div');
        announcer.id = 'sr-announcer';
        announcer.className = 'sr-only';
        announcer.setAttribute('role', 'status');
        announcer.setAttribute('aria-live', 'polite');
        announcer.setAttribute('aria-atomic', 'true');
        document.body.appendChild(announcer);
    }
    
    // Announce when analysis completes
    const observer = new MutationObserver((mutations) => {
        mutations.forEach((mutation) => {
            if (mutation.addedNodes.length > 0) {
                mutation.addedNodes.forEach(node => {
                    if (node.nodeType === 1 && node.classList?.contains('card')) {
                        enhanceAriaLabels();
                        enhanceColorIndependence();
                    }
                });
            }
        });
    });
    
    const responseArea = document.getElementById('responseArea');
    if (responseArea) {
        observer.observe(responseArea, { childList: true, subtree: true });
    }
}

// Expose to global scope for minification compatibility
window.announceToScreenReader = announceToScreenReader;
window.addFocusTrap = addFocusTrap;
window.initializeAccessibility = initializeAccessibility;

// Initialize when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initializeAccessibility);
} else {
    initializeAccessibility();
}
