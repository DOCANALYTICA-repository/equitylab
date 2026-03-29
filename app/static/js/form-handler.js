/**
 * EquityLab - Form Handler & Initialization
 * Handles form submission, loading states, and page initialization
 */

/**
 * Initialize form submission handler
 */
document.addEventListener('DOMContentLoaded', function() {
    const analysisForm = document.getElementById('analysisForm');
    if (!analysisForm) return;
    
    analysisForm.addEventListener('submit', handleFormSubmission);
});

/**
 * Handle analysis form submission with AJAX
 */
function handleFormSubmission(e) {
    e.preventDefault();
    
    const formData = new FormData(this);
    const responseArea = document.getElementById('responseArea');
    
    // Show enhanced loading state (from form-enhancements.js)
    if (typeof showLoadingState === 'function') {
        showLoadingState();
    } else {
        // Fallback loading state
        responseArea.innerHTML = createSkeletonLoader();
        responseArea.classList.add('show');
    }
    
    fetch('/run-analysis', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        if (data.status === 'error') {
            if (typeof resetFormState === 'function') resetFormState();
            responseArea.innerHTML = '';
            renderError(data.message || 'An error occurred during task creation');
            return;
        }
        
        // If Celery ran eagerly (e.g. Vercel deployment), we get the full result immediately
        if (data.status === 'success') {
            handleSuccessfulLoad(data, responseArea);
            return;
        }
        
        // We received a task_id! Start polling.
        const taskId = data.task_id;
        pollTaskStatus(taskId, responseArea);
        
    })
    .catch(error => {
        console.error('Error:', error);
        if (typeof resetFormState === 'function') resetFormState();
        renderError('Network error: Unable to connect to the server. Please try again.');
    });
}

/**
 * Poll the backend for Celery task status updates
 */
function pollTaskStatus(taskId, responseArea) {
    const statusInterval = setInterval(() => {
        fetch(`/api/task-status/${taskId}`)
            .then(res => res.json())
            .then(data => {
                // Update loading text
                const loadingText = document.getElementById('loadingText');
                if (loadingText && data.message) {
                    loadingText.textContent = data.message;
                }
                
                if (data.state === 'SUCCESS') {
                    clearInterval(statusInterval);
                    handleSuccessfulLoad(data.result, responseArea);
                    
                } else if (data.state === 'FAILURE' || data.state === 'error') {
                    clearInterval(statusInterval);
                    if (typeof resetFormState === 'function') resetFormState();
                    responseArea.innerHTML = '';
                    renderError(data.message || 'An error occurred during analysis');
                }
            })
            .catch(err => {
                console.error('Polling error', err);
            });
    }, 1000); // Polling every 1 second
}

/**
 * Handle data rendering upon successful task completion
 */
function handleSuccessfulLoad(data, responseArea) {
    if (typeof resetFormState === 'function') resetFormState();
    responseArea.innerHTML = '';
    
    if (data.status === 'error') {
        renderError(data.message || 'An error occurred during analysis');
        return;
    }
    
    // Quick summary
    if (typeof createQuickSummary === 'function') {
        responseArea.innerHTML += createQuickSummary(data);
    }
    
    // Render
    renderResults(data);
    responseArea.classList.add('show');
    
    const successIndicator = document.createElement('div');
    successIndicator.className = 'success-checkmark';
    successIndicator.innerHTML = '✓';
    responseArea.prepend(successIndicator);
    
    setTimeout(() => successIndicator.remove(), 2000);
}
