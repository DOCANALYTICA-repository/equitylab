/**
 * EquityLab - Agile & Micro-Learning Frontend Controller
 */

// Global State
let activeSprint = null;
let gamificationStats = null;
let allModules = [];

// Canvas Confetti Engine (Self-contained, physics-based, premium dual-corner spray)
function triggerConfetti() {
    const canvas = document.getElementById('confetti-canvas');
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    
    // Set size to window dimensions
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
    
    const colors = ['#3b82f6', '#06b6d4', '#10b981', '#8b5cf6', '#f59e0b', '#ec4899', '#fbbf24'];
    const particles = [];
    
    // Left corner spray
    for (let i = 0; i < 90; i++) {
        particles.push({
            x: 0,
            y: canvas.height * 0.85,
            vx: Math.random() * 18 + 6,
            vy: -Math.random() * 22 - 12,
            r: Math.random() * 5 + 4,
            color: colors[Math.floor(Math.random() * colors.length)],
            rotation: Math.random() * 360,
            rotationSpeed: (Math.random() - 0.5) * 12
        });
    }
    
    // Right corner spray
    for (let i = 0; i < 90; i++) {
        particles.push({
            x: canvas.width,
            y: canvas.height * 0.85,
            vx: -Math.random() * 18 - 6,
            vy: -Math.random() * 22 - 12,
            r: Math.random() * 5 + 4,
            color: colors[Math.floor(Math.random() * colors.length)],
            rotation: Math.random() * 360,
            rotationSpeed: (Math.random() - 0.5) * 12
        });
    }
    
    let active = true;
    function animate() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        let stillActive = false;
        
        for (let p of particles) {
            p.x += p.vx;
            p.y += p.vy;
            p.vy += 0.5; // gravity
            p.vx *= 0.98; // drag
            p.rotation += p.rotationSpeed;
            
            if (p.y < canvas.height + 20 && p.x > -20 && p.x < canvas.width + 20) {
                stillActive = true;
            }
            
            ctx.save();
            ctx.translate(p.x, p.y);
            ctx.rotate(p.rotation * Math.PI / 180);
            ctx.fillStyle = p.color;
            ctx.fillRect(-p.r, -p.r, p.r * 2, p.r * 2);
            ctx.restore();
        }
        
        if (stillActive) {
            requestAnimationFrame(animate);
        } else {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
        }
    }
    animate();
}

// Window resizing handler for confetti canvas
window.addEventListener('resize', () => {
    const canvas = document.getElementById('confetti-canvas');
    if (canvas) {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
    }
});

// Toast Notification Helper
function showToast(message, type = 'info') {
    const toastContainer = document.getElementById('toast-container');
    if (!toastContainer) return;
    
    const toast = document.createElement('div');
    toast.className = `alert alert-${type} flex items-center justify-between shadow-xl backdrop-blur-md border animate-bounce z-50`;
    toast.role = 'alert';
    
    let icon = 'ℹ️';
    if (type === 'success') icon = '🎉';
    if (type === 'danger') icon = '⚠️';
    
    toast.innerHTML = `
        <div class="flex items-center gap-3">
            <span class="text-xl">${icon}</span>
            <span class="font-medium">${message}</span>
        </div>
        <button type="button" class="text-text-primary hover:text-text-secondary ml-4" onclick="this.parentElement.remove()">&times;</button>
    `;
    
    toastContainer.appendChild(toast);
    
    // Auto remove after 4 seconds
    setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transition = 'opacity 300ms';
        setTimeout(() => toast.remove(), 300);
    }, 4000);
}

// Level Up Modal Handler
function showLevelUpModal(newLevel) {
    const overlay = document.getElementById('levelup-overlay');
    const levelDisplay = document.getElementById('levelup-number');
    if (!overlay || !levelDisplay) return;
    
    levelDisplay.textContent = newLevel;
    overlay.classList.add('active');
    triggerConfetti();
}

function closeLevelUpModal() {
    const overlay = document.getElementById('levelup-overlay');
    if (overlay) {
        overlay.classList.remove('active');
    }
}

// Initial Loading of Data
async function loadDashboardData() {
    try {
        const [sprintRes, statsRes, modulesRes] = await Promise.all([
            fetch('/api/agile/sprint/active'),
            fetch('/api/agile/stats'),
            fetch('/api/agile/modules')
        ]);
        
        activeSprint = await sprintRes.json();
        gamificationStats = await statsRes.json();
        const modulesData = await modulesRes.json();
        allModules = modulesData.modules;
        
        renderGamificationSidebar();
        renderSprintDashboard();
    } catch (err) {
        console.error('Failed to load dashboard data:', err);
        showToast('Error retrieving agile progress dashboard. Please try reloading.', 'danger');
    }
}

// Render Gamification Sidebar
function renderGamificationSidebar() {
    if (!gamificationStats) return;
    
    // Update XP and Level values
    document.getElementById('user-xp-value').textContent = gamificationStats.xp;
    document.getElementById('user-level-value').textContent = gamificationStats.level;
    document.getElementById('user-xp-to-next').textContent = gamificationStats.xp_to_next;
    
    // Set level title
    let levelTitle = 'Market Observer';
    if (gamificationStats.level >= 2) levelTitle = 'Leverage Apprentice';
    if (gamificationStats.level >= 3) levelTitle = 'Regime Strategist';
    if (gamificationStats.level >= 4) levelTitle = 'Sector Specialist';
    if (gamificationStats.level >= 5) levelTitle = 'Equity Master';
    document.getElementById('user-level-title').textContent = levelTitle;
    
    // Update Progress Bar
    const xpPercentage = gamificationStats.xp % 100;
    document.getElementById('user-xp-progress').style.width = `${xpPercentage}%`;
    
    // Render GitHub Commit Grid
    const commitGrid = document.getElementById('weekly-commits-grid');
    if (commitGrid) {
        commitGrid.innerHTML = '';
        gamificationStats.commits_grid.forEach(cell => {
            const dateObj = new Date(cell.date);
            const formattedDate = dateObj.toLocaleDateString('en-IN', { day: 'numeric', month: 'short' });
            let levelClass = 'commit-level-0';
            if (cell.count === 1) levelClass = 'commit-level-1';
            if (cell.count === 2) levelClass = 'commit-level-2';
            if (cell.count === 3) levelClass = 'commit-level-3';
            if (cell.count >= 4) levelClass = 'commit-level-4';
            
            const cellDiv = document.createElement('div');
            cellDiv.className = `commit-cell ${levelClass} custom-tooltip`;
            cellDiv.innerHTML = `
                <span class="custom-tooltip-text">${formattedDate}: ${cell.count} mastered</span>
            `;
            commitGrid.appendChild(cellDiv);
        });
    }
    
    // Render Badges Dock
    const badgesDock = document.getElementById('badges-dock');
    if (badgesDock) {
        badgesDock.innerHTML = '';
        
        // Define all badges with lock state
        const allBadges = [
            { id: 'sol_scholar', name: 'Solvency Scholar', desc: 'Master all fundamental balance sheet leverage modules.', icon: '🏆' },
            { id: 'reg_master', name: 'Regime Master', desc: 'Master all technical momentum and trend indicator modules.', icon: '⚡' },
            { id: 'sec_spec', name: 'Sector Specialist', desc: 'Master advanced multi-domain sector alignment benchmarks.', icon: '🧬' }
        ];
        
        allBadges.forEach(badge => {
            const unlockedBadge = gamificationStats.badges.find(b => b.id === badge.id);
            const isLocked = !unlockedBadge;
            
            const badgeCard = document.createElement('div');
            badgeCard.className = `badge-card ${isLocked ? 'locked' : ''} custom-tooltip`;
            badgeCard.innerHTML = `
                <div class="badge-icon-wrapper">${badge.icon}</div>
                <div class="text-sm font-semibold text-text-primary mt-1">${badge.name}</div>
                <span class="custom-tooltip-text">${isLocked ? 'Locked: ' + badge.desc : 'Unlocked! ' + badge.desc}</span>
            `;
            badgesDock.appendChild(badgeCard);
        });
    }
}

// Render Kanban / Sprint Dashboard
function renderSprintDashboard() {
    const mainArea = document.getElementById('agile-sprint-area');
    if (!mainArea) return;
    
    if (!activeSprint || !activeSprint.active) {
        // Show Empty State (No Active Sprint)
        mainArea.innerHTML = `
            <div class="empty-state-container glow-box glow-fundamental">
                <div class="text-6xl mb-4">🚀</div>
                <h2 class="text-3xl font-bold text-text-primary mb-3">No Active Learning Sprint</h2>
                <p class="text-text-secondary max-w-lg mx-auto mb-6">
                    Break down stock analysis complex concepts into structured bite-sized sprints. Plan, master, and unlock badges.
                </p>
                <button onclick="openCreateSprintModal()" class="btn btn-primary px-8 py-3 text-lg rounded-xl shadow-lg hover:scale-105 transition-all">
                    Initiate Sprint Goal
                </button>
            </div>
        `;
        return;
    }
    
    // Calculate Days Left
    const endsDate = new Date(activeSprint.ends_at);
    const today = new Date();
    const diffTime = endsDate - today;
    const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24));
    const isOverdue = diffDays < 0;
    
    // Construct Sprint Dashboard Interface
    mainArea.innerHTML = `
        <!-- Active Sprint Header -->
        <div class="glass-panel p-6 mb-8 flex flex-col lg:flex-row justify-between items-start lg:items-center gap-6">
            <div class="flex-1">
                <div class="flex items-center gap-3 mb-2">
                    <span class="px-2.5 py-1 text-xs font-bold bg-amber-900 text-amber-300 border border-amber-700 rounded-full uppercase tracking-wider">Active Sprint</span>
                    <span class="text-text-muted text-sm">Ends ${endsDate.toLocaleDateString('en-IN', { day: 'numeric', month: 'short' })}</span>
                </div>
                <h2 class="text-2xl font-bold text-text-primary mb-2">Sprint: ${activeSprint.sprint_goal}</h2>
                <p class="text-text-secondary text-sm">Targeting masteries with conceptual velocity target of <strong>${activeSprint.target_velocity} points</strong>.</p>
            </div>
            
            <div class="flex flex-col sm:flex-row items-stretch sm:items-center gap-6 w-full lg:w-auto">
                <!-- Velocity Tracker -->
                <div class="flex-1 lg:flex-none text-center sm:text-left">
                    <div class="text-xs text-text-muted mb-1 font-semibold uppercase tracking-wider">Sprint Velocity</div>
                    <div class="text-2xl font-bold text-text-primary mb-1">${activeSprint.achieved_velocity} / ${activeSprint.target_velocity} <span class="text-sm text-text-muted font-normal">Points</span></div>
                    <div class="progress-container w-40 mx-auto sm:mx-0">
                        <div class="progress-bar-xp" style="width: ${Math.min(100, (activeSprint.achieved_velocity / activeSprint.target_velocity) * 100)}%"></div>
                    </div>
                </div>
                
                <!-- Time remaining -->
                <div class="text-center sm:text-left">
                    <div class="text-xs text-text-muted mb-1 font-semibold uppercase tracking-wider">Time Remaining</div>
                    <div class="text-2xl font-bold ${isOverdue ? 'text-status-danger' : 'text-status-success'}">
                        ${isOverdue ? 'Overdue' : diffDays + (diffDays === 1 ? ' Day' : ' Days')}
                    </div>
                </div>
            </div>
        </div>
        
        <!-- Kanban Grid -->
        <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
            <!-- TO DO column -->
            <div class="kanban-column flex flex-col p-4" id="column-to_do">
                <div class="flex justify-between items-center mb-4 pb-2 border-b border-dark-border">
                    <h3 class="font-bold text-text-primary flex items-center gap-2">
                        <span class="w-3 h-3 rounded-full bg-accent-fundamental"></span>
                        Backlog (To Learn)
                    </h3>
                    <span class="px-2 py-0.5 rounded-full text-xs bg-dark-elevated text-text-secondary font-bold" id="count-to_do">0</span>
                </div>
                <div class="flex-1 space-y-3 card-dropzone" data-status="to_do"></div>
            </div>
            
            <!-- IN PROGRESS column -->
            <div class="kanban-column flex flex-col p-4" id="column-in_progress">
                <div class="flex justify-between items-center mb-4 pb-2 border-b border-dark-border">
                    <h3 class="font-bold text-text-primary flex items-center gap-2">
                        <span class="w-3 h-3 rounded-full bg-accent-context"></span>
                        Active Learning
                    </h3>
                    <span class="px-2 py-0.5 rounded-full text-xs bg-dark-elevated text-text-secondary font-bold" id="count-in_progress">0</span>
                </div>
                <div class="flex-1 space-y-3 card-dropzone" data-status="in_progress"></div>
            </div>
            
            <!-- DONE column -->
            <div class="kanban-column flex flex-col p-4" id="column-done">
                <div class="flex justify-between items-center mb-4 pb-2 border-b border-dark-border">
                    <h3 class="font-bold text-text-primary flex items-center gap-2">
                        <span class="w-3 h-3 rounded-full bg-accent-industry"></span>
                        Mastered
                    </h3>
                    <span class="px-2 py-0.5 rounded-full text-xs bg-dark-elevated text-text-secondary font-bold" id="count-done">0</span>
                </div>
                <div class="flex-1 space-y-3 card-dropzone" data-status="done"></div>
            </div>
        </div>
    `;
    
    // Sort and inject Kanban cards
    let toDoCount = 0;
    let inProgressCount = 0;
    let doneCount = 0;
    
    const toDoZone = document.querySelector('#column-to_do .card-dropzone');
    const inProgressZone = document.querySelector('#column-in_progress .card-dropzone');
    const doneZone = document.querySelector('#column-done .card-dropzone');
    
    activeSprint.backlog.forEach(item => {
        const card = createKanbanCard(item);
        
        if (item.status === 'to_do') {
            toDoZone.appendChild(card);
            toDoCount++;
        } else if (item.status === 'in_progress') {
            inProgressZone.appendChild(card);
            inProgressCount++;
        } else if (item.status === 'done') {
            doneZone.appendChild(card);
            doneCount++;
        }
    });
    
    document.getElementById('count-to_do').textContent = toDoCount;
    document.getElementById('count-in_progress').textContent = inProgressCount;
    document.getElementById('count-done').textContent = doneCount;
    
    // Setup Drag-and-Drop Event Listeners
    setupDragAndDrop();
}

// Helper to create Kanban card elements
function createKanbanCard(item) {
    const card = document.createElement('div');
    card.className = `kanban-card p-4 interactive-card card-glow-${item.category}`;
    card.draggable = true;
    card.id = `backlog-item-${item.id}`;
    card.setAttribute('data-item-id', item.id);
    
    // XP difficulty tags
    let diffName = 'Beginner';
    if (item.difficulty_points === 20) diffName = 'Intermediate';
    if (item.difficulty_points === 30) diffName = 'Advanced';
    
    // Navigation / Quiz CTA if in progress
    let actionCta = '';
    if (item.status === 'in_progress') {
        let topicKey = 'fundamental';
        if (item.category === 'technical') topicKey = 'technical';
        if (item.category === 'industry') topicKey = 'industry';
        
        actionCta = `
            <a href="/learning/quiz?topic=${topicKey}&difficulty=${diffName.toLowerCase()}" class="mt-3 block text-center bg-accent-fundamental/20 border border-accent-fundamental/40 hover:bg-accent-fundamental hover:text-white text-xs font-semibold py-1.5 px-3 rounded-md transition-colors no-underline">
                Practice & Master Module
            </a>
        `;
    }
    
    // Fallback action buttons for accessible quick moves
    let movementButtons = '';
    if (item.status === 'to_do') {
        movementButtons = `
            <button onclick="moveCard(${item.id}, 'in_progress')" class="quick-move-btn px-2 py-1 text-xs bg-dark-elevated border border-dark-border hover:bg-accent-context hover:text-white rounded transition-colors">
                Start Learning
            </button>
        `;
    } else if (item.status === 'in_progress') {
        movementButtons = `
            <button onclick="moveCard(${item.id}, 'to_do')" class="quick-move-btn px-2 py-1 text-xs bg-dark-elevated border border-dark-border hover:bg-dark-hover rounded transition-colors mr-2">
                Move Back
            </button>
            <button onclick="moveCard(${item.id}, 'done')" class="quick-move-btn px-2 py-1 text-xs bg-accent-industry/20 border border-status-success/40 hover:bg-accent-industry hover:text-white rounded transition-colors font-semibold">
                Quick Master
            </button>
        `;
    } else if (item.status === 'done') {
        movementButtons = `
            <span class="text-xs text-status-success font-semibold flex items-center gap-1">✅ Mastered</span>
        `;
    }
    
    card.innerHTML = `
        <div class="flex justify-between items-start gap-3 mb-2">
            <span class="category-pill category-pill-${item.category}">${item.category}</span>
            <span class="px-2 py-0.5 rounded text-xs font-bold bg-amber-900 bg-opacity-40 border border-amber-700 text-amber-300">+${item.difficulty_points} XP</span>
        </div>
        <h4 class="font-bold text-text-primary text-base mb-1">${item.title}</h4>
        <p class="text-text-muted text-xs mb-3 line-clamp-2">${item.description}</p>
        ${actionCta}
        <div class="flex justify-between items-center mt-3 pt-2 border-t border-dark-border/40">
            <span class="text-xs text-text-muted font-medium">${diffName}</span>
            <div class="flex items-center">
                ${movementButtons}
            </div>
        </div>
    `;
    
    return card;
}

// Setup HTML5 Drag and Drop listeners
function setupDragAndDrop() {
    const cards = document.querySelectorAll('.kanban-card');
    const dropzones = document.querySelectorAll('.card-dropzone');
    
    cards.forEach(card => {
        card.addEventListener('dragstart', (e) => {
            e.dataTransfer.setData('text/plain', card.getAttribute('data-item-id'));
            card.classList.add('dragging');
        });
        
        card.addEventListener('dragend', () => {
            card.classList.remove('dragging');
        });
    });
    
    dropzones.forEach(zone => {
        const column = zone.closest('.kanban-column');
        
        zone.addEventListener('dragover', (e) => {
            e.preventDefault();
        });
        
        zone.addEventListener('dragenter', (e) => {
            e.preventDefault();
            column.classList.add('drag-over');
        });
        
        zone.addEventListener('dragleave', () => {
            column.classList.remove('drag-over');
        });
        
        zone.addEventListener('drop', async (e) => {
            e.preventDefault();
            column.classList.remove('drag-over');
            
            const itemId = e.dataTransfer.getData('text/plain');
            const targetStatus = zone.getAttribute('data-status');
            
            if (itemId && targetStatus) {
                await moveCard(parseInt(itemId), targetStatus);
            }
        });
    });
}

// Submit Kanban card shift request
async function moveCard(itemId, newStatus) {
    try {
        const response = await fetch('/api/agile/kanban/move', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                backlog_item_id: itemId,
                status: newStatus
            })
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            showToast(data.error || 'Failed to shift card.', 'danger');
            return;
        }
        
        if (data.no_change) return;
        
        // Success cues
        if (newStatus === 'done') {
            showToast(`Mastered! Earned +${data.xp_gained} XP`, 'success');
        } else {
            showToast('Kanban backlog card moved.');
        }
        
        // Sprint Completion cues
        if (data.sprint_just_completed) {
            triggerConfetti();
            showToast('CONGRATULATIONS! You completed all sprint goals! 🏆', 'success');
        }
        
        // Level Up animations
        if (data.leveled_up) {
            showLevelUpModal(data.new_level);
        }
        
        // Refresh values
        await loadDashboardData();
    } catch (err) {
        console.error('Failed to move kanban card:', err);
        showToast('Connection failed moving kanban card.', 'danger');
    }
}

// Sprint Creation Modal Wizards
function openCreateSprintModal() {
    const modal = document.getElementById('create-sprint-modal');
    if (!modal) return;
    
    // Seed and render options inside modal
    const container = document.getElementById('modal-modules-selector');
    if (container) {
        container.innerHTML = '';
        
        // Filter out already mastered modules
        const incompleteModules = allModules.filter(m => m.status !== 'done');
        
        if (incompleteModules.length === 0) {
            container.innerHTML = `<p class="text-text-muted text-sm py-4">Perfect score! You have already mastered all available learning modules.</p>`;
        } else {
            incompleteModules.forEach(m => {
                let catText = 'fundamental';
                if (m.category === 'technical') catText = 'technical';
                if (m.category === 'industry') catText = 'industry';
                
                const card = document.createElement('label');
                card.className = `flex gap-4 p-3 bg-dark-surface/40 hover:bg-dark-hover/60 border border-dark-border/40 rounded-lg cursor-pointer transition-colors items-start select-none`;
                card.innerHTML = `
                    <input type="checkbox" name="module_checkbox" value="${m.id}" onchange="updateDynamicVelocity()" class="mt-1 rounded border-dark-border bg-dark-surface text-accent-fundamental focus:ring-accent-fundamental">
                    <div class="flex-1">
                        <div class="flex justify-between items-center mb-1">
                            <span class="font-bold text-text-primary text-sm">${m.title}</span>
                            <span class="category-pill category-pill-${m.category}">${catText}</span>
                        </div>
                        <p class="text-text-muted text-xs">${m.description}</p>
                    </div>
                `;
                container.appendChild(card);
            });
        }
    }
    
    updateDynamicVelocity();
    modal.classList.remove('hidden');
    modal.classList.add('flex');
}

function closeCreateSprintModal() {
    const modal = document.getElementById('create-sprint-modal');
    if (modal) {
        modal.classList.remove('flex');
        modal.classList.add('hidden');
    }
}

// Dynamically calculate proposed sprint velocity
function updateDynamicVelocity() {
    const checkedCheckboxes = document.querySelectorAll('input[name="module_checkbox"]:checked');
    let totalVelocity = 0;
    
    checkedCheckboxes.forEach(checkbox => {
        const modId = checkbox.value;
        const module = allModules.find(m => m.id === modId);
        if (module) {
            totalVelocity += module.difficulty_points;
        }
    });
    
    const velocityCounter = document.getElementById('modal-dynamic-velocity');
    if (velocityCounter) {
        velocityCounter.textContent = totalVelocity;
    }
}

// Submit Sprint Launch API
async function submitSprintLaunch() {
    const goalInput = document.getElementById('sprint-goal-input');
    const durationInput = document.getElementById('sprint-duration-input');
    
    if (!goalInput || !durationInput) return;
    
    const sprintGoal = goalInput.value.trim();
    const durationDays = parseInt(durationInput.value);
    
    if (!sprintGoal) {
        showToast('Sprint goal description is required.', 'danger');
        return;
    }
    
    const checkedCheckboxes = document.querySelectorAll('input[name="module_checkbox"]:checked');
    const moduleIds = Array.from(checkedCheckboxes).map(c => c.value);
    
    if (moduleIds.length === 0) {
        showToast('Select at least one module for the backlog.', 'danger');
        return;
    }
    
    try {
        const response = await fetch('/api/agile/sprint/start', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                sprint_goal: sprintGoal,
                duration_days: durationDays,
                backlog_module_ids: moduleIds
            })
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            showToast(data.error || 'Failed to trigger new sprint.', 'danger');
            return;
        }
        
        showToast('Agile Learning Sprint initiated successfully!', 'success');
        closeCreateSprintModal();
        
        // Reset Inputs
        goalInput.value = '';
        durationInput.value = '3';
        
        await loadDashboardData();
    } catch (err) {
        console.error('Failed to start sprint:', err);
        showToast('Error connecting to start new sprint.', 'danger');
    }
}

// Trigger initial load on page ready
document.addEventListener('DOMContentLoaded', () => {
    loadDashboardData();
});
