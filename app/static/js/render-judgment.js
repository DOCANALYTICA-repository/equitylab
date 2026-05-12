/**
 * EquityLab - Judgment Workspace Renderer
 * Handles analyst judgment workspace, scenario thinking, and completion messages
 */

/**
 * Render Analyst Judgment Workspace
 */
function renderAnalystJudgmentWorkspace(data) {
    let html = '<div id="section-judgment" class="analysis-section feature-reveal judgment-workspace">';
    html += createSectionHeader('🎓', 'Analyst Judgment Workspace', 'Advanced');
    html += createSectionRole('This section helps you reflect on the analysis and form your own independent view.');
    
    // System transparency
    html += '<div class="system-transparency">';
    html += '<strong>What this system does:</strong> Describes metrics, highlights patterns, provides context. ';
    html += '<strong>What it does not do:</strong> Give advice, make predictions, or tell you what to decide.';
    html += '</div>';
    
    html += '<div class="boundary-reminder boundary-reminder-learning">';
    html += '<span class="boundary-reminder-icon">🎓</span>';
    html += '<strong>This is a learning space:</strong> Your reflections help you practice judgment formation. They are not stored, evaluated, or used to generate recommendations.';
    html += '</div>';
    
    // Judgment framing
    html += renderJudgmentFraming(data);
    
    // Initial impression
    html += renderInitialTake();
    
    // Scenario thinking prompts
    html += renderScenarioThinkingPrompts(data);
    
    // Reflection check
    html += renderDriftCheckMirror();
    
    // Drift articulation
    html += renderDriftArticulationToggle();
    
    // Assumption awareness
    html += renderAssumptionAwareness();
    
    // Fragility check
    html += renderFragilityCheck();
    
    // User judgment box
    html += renderUserJudgmentBox();
    
    html += '</div>';
    return html;
}

/**
 * Render Judgment Framing block
 */
function renderJudgmentFraming(data) {
    let html = '<div class="judgment-framing-block">';
    html += '<h6>🧩 Analyst Judgment Framing</h6>';
    html += '<p>Based on the analysis so far:</p>';
    html += '<ul>';
    
    // Strongest supporting signals
    html += '<li><strong>Strongest supporting signals:</strong></li>';
    const dominantSignals = getDominantSignals(data);
    if (dominantSignals.length > 0) {
        dominantSignals.forEach(signal => {
            html += `<li class="sub-item">${escapeHtml(signal.name)} — ${escapeHtml(signal.reason)}</li>`;
        });
    } else {
        html += '<li class="sub-item">No high-confidence signals identified</li>';
    }
    
    // Key offsets or tensions
    html += '<li class="spaced-item"><strong>Key offsets or tensions:</strong></li>';
    const conflicts = getConflictsAndRisks(data);
    if (conflicts.length > 0) {
        conflicts.forEach(conflict => {
            html += `<li class="sub-item">${escapeHtml(conflict)}</li>`;
        });
    } else {
        html += '<li class="sub-item">No significant conflicts detected</li>';
    }
    
    // Current balance of evidence
    html += '<li class="spaced-item"><strong>Current balance of evidence:</strong></li>';
    const balance = getEvidenceBalance(data);
    html += `<li class="sub-item">${balance}</li>`;
    
    // Confidence level
    html += '<li class="spaced-item"><strong>Confidence level of this picture:</strong></li>';
    const confidenceAssessment = getOverallConfidence(data);
    html += `<li class="sub-item">${confidenceAssessment}</li>`;
    
    html += '</ul>';
    html += '</div>';
    return html;
}

/**
 * Render Initial Take input
 */
function renderInitialTake() {
    let html = '<div class="initial-take-box">';
    html += '<h6>💭 Initial Impression</h6>';
    html += '<p>Before reviewing the scenarios, what\'s your first instinct? (1 sentence)</p>';
    html += '<input type="text" placeholder="Your immediate impression. Not stored or referenced later." ';
    html += 'aria-label="Initial take" maxlength="200" ';
    html += 'oninput="showReflectionAcknowledgment(this)">';
    html += '<div class="reflection-acknowledged">✓ Reflection noted</div>';
    html += '</div>';
    return html;
}

/**
 * Render Scenario Thinking Prompts
 */
function renderScenarioThinkingPrompts(data) {
    let html = '<div class="scenario-prompts">';
    html += '<h6>🧠 Scenario Thinking Prompts</h6>';
    html += '<ul>';
    
    const questions = generateScenarioQuestions(data);
    questions.forEach(question => {
        html += `<li>${escapeHtml(question)}</li>`;
    });
    
    html += '</ul>';
    html += '</div>';
    return html;
}

/**
 * Render Drift Check Mirror
 */
function renderDriftCheckMirror() {
    let html = '<div class="drift-check-mirror">';
    html += '<h6>🔄 Reflection Check</h6>';
    html += '<ul>';
    html += '<li>Did your initial instinct shift after reviewing the scenarios?</li>';
    html += '<li>Which scenario question influenced your thinking most, if any?</li>';
    html += '<li>Are you more or less certain now than when you started?</li>';
    html += '<li>What aspect of the analysis feels most unclear to you at this moment?</li>';
    html += '</ul>';
    html += '</div>';
    return html;
}

/**
 * Render Drift Articulation Toggle
 */
function renderDriftArticulationToggle() {
    let html = '<div class="drift-articulation-toggle">';
    html += '<h6>🧭 What changed most, if anything?</h6>';
    html += '<div class="drift-options">';
    
    const options = [
        'My confidence level shifted',
        'I interpreted conflicting signals differently',
        'I noticed new tensions or risks',
        'My view remained essentially the same',
        'I\'m less certain than before'
    ];
    
    options.forEach((option, index) => {
        html += `<div class="drift-option">`;
        html += `<input type="radio" name="drift-toggle" id="drift-${index}" value="${escapeHtml(option)}">`;
        html += `<label for="drift-${index}">${escapeHtml(option)}</label>`;
        html += `</div>`;
    });
    
    html += '</div>';
    html += '</div>';
    return html;
}

/**
 * Render Assumption Awareness
 */
function renderAssumptionAwareness() {
    let html = '<div class="assumption-awareness">';
    html += '<h6>🧩 Assumption Awareness</h6>';
    html += '<ul>';
    html += '<li>Which part of your current view relies most on things staying as they are?</li>';
    html += '<li>What condition are you implicitly assuming will continue?</li>';
    html += '<li>Which signal matters only if a certain trend persists?</li>';
    html += '<li>What assumption feels least tested right now?</li>';
    html += '</ul>';
    html += '</div>';
    return html;
}

/**
 * Render Fragility Check
 */
function renderFragilityCheck() {
    let html = '<div class="fragility-check">';
    html += '<h6>🧨 Fragility Check</h6>';
    html += '<ul>';
    html += '<li>Which part of your view would change with the smallest new piece of information?</li>';
    html += '<li>What signal, if weakened, would most undermine your confidence?</li>';
    html += '<li>Is your view robust to small changes, or dependent on one key factor?</li>';
    html += '<li>Where does your judgment feel least stable?</li>';
    html += '</ul>';
    html += '</div>';
    return html;
}

/**
 * Render User Judgment Box
 */
function renderUserJudgmentBox() {
    let html = '<div class="user-judgment-box">';
    html += '<h6>✍️ Your Take (Optional)</h6>';
    html += '<p>In 3–5 lines, describe your current view. What convinces you most? What concerns you most?</p>';
    html += '<textarea placeholder="This is for your own practice. Your input is not stored or analyzed." ';
    html += 'aria-label="Your judgment notes" ';
    html += 'oninput="showReflectionAcknowledgment(this)"></textarea>';
    html += '<div class="reflection-acknowledged">✓ Reflection noted</div>';
    html += '</div>';
    return html;
}

/**
 * Render Analysis Completion Message
 */
function renderCompletionMessage(data) {
    let bodyContent = '';
    
    bodyContent += '<p class="summary-intro">You\'ve completed your analysis journey. Here\'s what you explored:</p>';
    
    // Concepts encountered
    bodyContent += '<div class="bg-dark-hover rounded-lg p-6">';
    bodyContent += '<h6 class="text-xl font-semibold text-text-primary mb-4">💡 Key Concepts Encountered</h6>';
    bodyContent += '<div class="concept-grid">';
    
    const concepts = [
        { name: 'Industry Context', desc: 'Understanding sector norms and cyclicality' },
        { name: 'Fundamental Metrics', desc: 'Financial health through numbers' },
        { name: 'Technical Indicators', desc: 'Price patterns and market behavior' },
        { name: 'Attribution Analysis', desc: 'Identifying key drivers' },
        { name: 'Signal Alignment', desc: 'Cross-validating different approaches' },
        { name: 'Analyst Judgment', desc: 'Synthesizing information into a stance' }
    ];
    
    concepts.forEach(concept => {
        bodyContent += `<div class="concept-item">`;
        bodyContent += `<strong>${escapeHtml(concept.name)}</strong>`;
        bodyContent += `<span>${escapeHtml(concept.desc)}</span>`;
        bodyContent += `</div>`;
    });
    bodyContent += '</div></div>';
    
    // Sections completed
    bodyContent += '<div class="bg-dark-hover rounded-lg p-6">';
    bodyContent += '<h6 class="text-xl font-semibold text-text-primary mb-4">✓ Sections Completed</h6>';
    bodyContent += '<div class="sections-checklist">';
    
    const sections = [
        '🏭 Industry Context',
        '📊 Fundamental Analysis',
        '📰 Current Context',
        '🔍 Attribution Analysis',
        '📈 Technical Analysis',
        '🎯 Signal Alignment',
        '🎓 Analyst Judgment'
    ];
    
    sections.forEach(section => {
        bodyContent += `<div class="checklist-item"><span class="check-icon">✓</span>${escapeHtml(section)}</div>`;
    });
    bodyContent += '</div></div>';
    
    // Next steps
    bodyContent += '<div class="bg-accent-fundamental/10 border-2 border-accent-fundamental rounded-lg p-6">';
    bodyContent += '<h6 class="text-xl font-semibold text-text-primary mb-4">🚀 Next Steps</h6>';
    bodyContent += '<ul class="next-steps-list">';
    bodyContent += '<li>Review any section using the navigation above</li>';
    bodyContent += '<li>Test your knowledge with embedded quizzes</li>';
    bodyContent += '<li>Run analysis on a different stock to compare patterns</li>';
    bodyContent += '<li>Reflect on how different signals interact</li>';
    bodyContent += '</ul></div>';
    
    return createCard(
        bodyContent,
        '<h5 class="text-2xl font-bold text-text-primary">🎓 Session Summary</h5>',
        'mb-6 border-2 border-accent-fundamental'
    );
}
