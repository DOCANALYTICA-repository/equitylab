/**
 * Mobile & Touch Enhancements
 * Responsive behavior, touch gestures, and mobile-optimized interactions
 */

// Detect if device is touch-enabled
const isTouchDevice = 'ontouchstart' in window || navigator.maxTouchPoints > 0;

/**
 * Add mobile-specific classes
 */
function initializeMobileDetection() {
    if (isTouchDevice) {
        document.body.classList.add('touch-device');
    }
    
    // Detect mobile viewport
    const updateViewport = () => {
        if (window.innerWidth < 768) {
            document.body.classList.add('mobile-viewport');
            document.body.classList.remove('desktop-viewport');
        } else {
            document.body.classList.add('desktop-viewport');
            document.body.classList.remove('mobile-viewport');
        }
    };
    
    updateViewport();
    window.addEventListener('resize', updateViewport);
}

/**
 * Enhance touch interactions
 */
function enhanceTouchInteractions() {
    if (!isTouchDevice) return;
    
    // Add touch-friendly tap targets
    document.querySelectorAll('.collapsible-header, .show-more-btn, .copy-btn').forEach(el => {
        el.classList.add('touch-target');
    });
    
    // Prevent double-tap zoom on buttons
    document.querySelectorAll('button, .btn, [role="button"]').forEach(button => {
        button.addEventListener('touchend', (e) => {
            e.preventDefault();
            button.click();
        }, { passive: false });
    });
    
    // Add swipe gesture for section navigation (mobile only)
    if (window.innerWidth < 768) {
        addSwipeNavigation();
    }
}

/**
 * Add swipe navigation for mobile
 */
function addSwipeNavigation() {
    const responseArea = document.getElementById('responseArea');
    if (!responseArea) return;
    
    let touchStartX = 0;
    let touchEndX = 0;
    
    responseArea.addEventListener('touchstart', (e) => {
        touchStartX = e.changedTouches[0].screenX;
    }, { passive: true });
    
    responseArea.addEventListener('touchend', (e) => {
        touchEndX = e.changedTouches[0].screenX;
        handleSwipe();
    }, { passive: true });
    
    function handleSwipe() {
        const swipeThreshold = 50;
        const diff = touchStartX - touchEndX;
        
        if (Math.abs(diff) < swipeThreshold) return;
        
        // Get current section
        const currentSection = document.querySelector('.nav-section-btn.active');
        if (!currentSection) return;
        
        const allSections = Array.from(document.querySelectorAll('.nav-section-btn'));
        const currentIndex = allSections.indexOf(currentSection);
        
        if (diff > 0 && currentIndex < allSections.length - 1) {
            // Swipe left - next section
            allSections[currentIndex + 1].click();
        } else if (diff < 0 && currentIndex > 0) {
            // Swipe right - previous section
            allSections[currentIndex - 1].click();
        }
    }
}

/**
 * Optimize images for mobile
 */
function optimizeForMobile() {
    // Lazy load images
    const images = document.querySelectorAll('img[data-src]');
    const imageObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src;
                img.removeAttribute('data-src');
                imageObserver.unobserve(img);
            }
        });
    });
    
    images.forEach(img => imageObserver.observe(img));
    
    // Reduce motion for mobile if battery saver is on
    if (navigator.getBattery) {
        navigator.getBattery().then(battery => {
            if (!battery.charging && battery.level < 0.2) {
                document.body.classList.add('reduce-motion');
            }
        });
    }
}

/**
 * Add mobile-friendly navigation
 */
function addMobileNavigation() {
    if (window.innerWidth >= 768) return;
    
    // Make section navigator sticky on mobile
    const navigator = document.querySelector('.section-navigator');
    if (navigator) {
        navigator.classList.add('mobile-sticky');
    }
    
    // Add bottom navigation for mobile
    const responseArea = document.getElementById('responseArea');
    if (!responseArea || responseArea.children.length === 0) return;
    
    if (!document.getElementById('mobile-nav')) {
        const mobileNav = document.createElement('div');
        mobileNav.id = 'mobile-nav';
        mobileNav.className = 'mobile-bottom-nav';
        mobileNav.innerHTML = `
            <button class="mobile-nav-btn" onclick="window.scrollTo({top: 0, behavior: 'smooth'})" aria-label="Scroll to top">
                <svg fill="none" stroke="currentColor" viewBox="0 0 24 24" width="24" height="24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 10l7-7m0 0l7 7m-7-7v18"></path>
                </svg>
                <span>Top</span>
            </button>
            <button class="mobile-nav-btn" onclick="expandAllSections()" aria-label="Expand all sections">
                <svg fill="none" stroke="currentColor" viewBox="0 0 24 24" width="24" height="24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 8V4m0 0h4M4 4l5 5m11-1V4m0 0h-4m4 0l-5 5M4 16v4m0 0h4m-4 0l5-5m11 5l-5-5m5 5v-4m0 4h-4"></path>
                </svg>
                <span>Expand</span>
            </button>
            <button class="mobile-nav-btn" onclick="collapseAllSections()" aria-label="Collapse all sections">
                <svg fill="none" stroke="currentColor" viewBox="0 0 24 24" width="24" height="24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path>
                </svg>
                <span>Collapse</span>
            </button>
        `;
        
        document.body.appendChild(mobileNav);
    }
}

/**
 * Handle orientation changes
 */
function handleOrientationChange() {
    window.addEventListener('orientationchange', () => {
        // Refresh layout after orientation change
        setTimeout(() => {
            window.dispatchEvent(new Event('resize'));
            addMobileNavigation();
        }, 200);
    });
}

/**
 * Add pull-to-refresh indicator (visual only, no actual refresh)
 */
function addPullToRefreshIndicator() {
    if (!isTouchDevice || window.innerWidth >= 768) return;
    
    let startY = 0;
    let currentY = 0;
    const threshold = 80;
    
    document.addEventListener('touchstart', (e) => {
        if (window.scrollY === 0) {
            startY = e.touches[0].clientY;
        }
    }, { passive: true });
    
    document.addEventListener('touchmove', (e) => {
        if (window.scrollY === 0 && startY > 0) {
            currentY = e.touches[0].clientY;
            const pullDistance = currentY - startY;
            
            if (pullDistance > 0 && pullDistance < threshold) {
                // Show visual feedback (optional enhancement)
            }
        }
    }, { passive: true });
    
    document.addEventListener('touchend', () => {
        startY = 0;
        currentY = 0;
    }, { passive: true });
}

/**
 * Initialize mobile enhancements
 */
function initializeMobileEnhancements() {
    initializeMobileDetection();
    enhanceTouchInteractions();
    optimizeForMobile();
    handleOrientationChange();
    
    // Add mobile navigation when results are loaded
    const observer = new MutationObserver(() => {
        addMobileNavigation();
    });
    
    const responseArea = document.getElementById('responseArea');
    if (responseArea) {
        observer.observe(responseArea, { childList: true });
    }
}

// Initialize when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initializeMobileEnhancements);
} else {
    initializeMobileEnhancements();
}
