"""
Agile and Micro-Learning routes for EquityLab
"""
from flask import Blueprint, request, jsonify, session, render_template
from datetime import datetime, timedelta, timezone
from app.extensions import db
from app.auth import login_required
from app.models import User, UserProgress
from app.models.micro_learning import MicroModule, UserMicroProgress
from app.models.agile_learning import LearningSprint, SprintBacklogItem

agile_bp = Blueprint('agile', __name__)

def seed_micro_modules():
    """Seed the database with initial micro modules if empty"""
    if MicroModule.query.first() is None:
        modules = [
            # Fundamental Modules (10 XP - Beginner)
            MicroModule(
                id='fund_roe',
                category='fundamental',
                title='Return on Equity (ROE)',
                description='Learn how efficiently a company uses shareholders\' equity to generate profits.',
                difficulty_points=10
            ),
            MicroModule(
                id='fund_rev',
                category='fundamental',
                title='Revenue Growth',
                description='Master year-over-year revenue expansion to identify top-line business momentum.',
                difficulty_points=10
            ),
            MicroModule(
                id='fund_de',
                category='fundamental',
                title='Debt to Equity Ratio',
                description='Understand balance sheet leverage, capital structure, and solvency risks.',
                difficulty_points=10
            ),
            # Technical Modules (20 XP - Intermediate)
            MicroModule(
                id='tech_rsi',
                category='technical',
                title='RSI Regimes',
                description='Learn how the Relative Strength Index (RSI) identifies overbought and oversold price levels.',
                difficulty_points=20
            ),
            MicroModule(
                id='tech_sma',
                category='technical',
                title='SMA Crossovers',
                description='Master Simple Moving Average (SMA) crossovers for price trend regime identification.',
                difficulty_points=20
            ),
            # Industry & Dual-Domain Modules (30 XP - Advanced)
            MicroModule(
                id='ind_bench',
                category='industry',
                title='Dual-Domain Alignment',
                description='Synthesize metric deviations against sector benchmarks to detect value traps and industry attributions.',
                difficulty_points=30
            )
        ]
        for module in modules:
            db.session.add(module)
        db.session.commit()

@agile_bp.route('/agile/dashboard')
@login_required
def agile_dashboard():
    """Render the Agile Sprint Kanban dashboard view"""
    seed_micro_modules()
    user = db.session.get(User, session['user_id'])
    return render_template('pages/agile_dashboard.html', user=user)

@agile_bp.route('/api/agile/modules', methods=['GET'])
@login_required
def get_agile_modules():
    """List all available modules with user's completion status"""
    seed_micro_modules()
    user_id = session['user_id']
    modules = MicroModule.query.all()
    
    # Get user completed module IDs
    completed = {p.module_id for p in UserMicroProgress.query.filter_by(user_id=user_id).all()}
    
    # Get active sprint items status if any
    active_sprint = LearningSprint.query.filter_by(user_id=user_id, is_completed=False).first()
    backlog_status = {}
    if active_sprint:
        backlog_status = {item.module_id: item.status for item in active_sprint.backlog_items}
        
    result = []
    for m in modules:
        status = 'to_do'
        if m.id in completed:
            status = 'done'
        elif m.id in backlog_status:
            status = backlog_status[m.id]
            
        result.append({
            'id': m.id,
            'category': m.category,
            'title': m.title,
            'description': m.description,
            'difficulty_points': m.difficulty_points,
            'status': status,
            'is_completed': m.id in completed
        })
        
    return jsonify({'modules': result})

@agile_bp.route('/api/agile/sprint/active', methods=['GET'])
@login_required
def get_active_sprint():
    """Query current active learning sprint and backlog items"""
    seed_micro_modules()
    user_id = session['user_id']
    sprint = LearningSprint.query.filter_by(user_id=user_id, is_completed=False).first()
    
    if not sprint:
        return jsonify({'active': False})
        
    backlog = []
    for item in sprint.backlog_items:
        backlog.append({
            'id': item.id,
            'module_id': item.module_id,
            'title': item.module.title,
            'description': item.module.description,
            'difficulty_points': item.module.difficulty_points,
            'category': item.module.category,
            'status': item.status
        })
        
    return jsonify({
        'active': True,
        'sprint_id': sprint.id,
        'sprint_goal': sprint.sprint_goal,
        'duration_days': sprint.duration_days,
        'started_at': sprint.started_at.isoformat(),
        'ends_at': sprint.ends_at.isoformat(),
        'target_velocity': sprint.target_velocity,
        'achieved_velocity': sprint.achieved_velocity,
        'backlog': backlog
    })

@agile_bp.route('/api/agile/sprint/start', methods=['POST'])
@login_required
def start_sprint():
    """Start a new learning sprint"""
    seed_micro_modules()
    user_id = session['user_id']
    
    # Check if there is an active sprint
    existing = LearningSprint.query.filter_by(user_id=user_id, is_completed=False).first()
    if existing:
        return jsonify({'error': 'You already have an active sprint. Complete or abandon it first.'}), 400
        
    data = request.get_json(silent=True) or {}
    sprint_goal = str(data.get('sprint_goal', '')).strip()
    duration_days = data.get('duration_days', 3)
    module_ids = data.get('backlog_module_ids', [])
    
    if not sprint_goal:
        return jsonify({'error': 'Sprint goal is required.'}), 400
        
    if duration_days not in [1, 3, 5, 7, 14]:
        duration_days = 3
        
    if not module_ids or not isinstance(module_ids, list):
        return jsonify({'error': 'Select at least one learning module for the sprint.'}), 400
        
    # Verify modules exist
    modules = MicroModule.query.filter(MicroModule.id.in_(module_ids)).all()
    if not modules:
        return jsonify({'error': 'No valid modules selected.'}), 400
        
    # Calculate target velocity
    target_velocity = sum(m.difficulty_points for m in modules)
    
    started_at = datetime.now(timezone.utc)
    ends_at = started_at + timedelta(days=duration_days)
    
    sprint = LearningSprint(
        user_id=user_id,
        sprint_goal=sprint_goal,
        duration_days=duration_days,
        started_at=started_at,
        ends_at=ends_at,
        target_velocity=target_velocity,
        achieved_velocity=0,
        is_completed=False
    )
    
    db.session.add(sprint)
    db.session.flush()  # populate sprint.id
    
    for m in modules:
        item = SprintBacklogItem(
            sprint_id=sprint.id,
            module_id=m.id,
            status='to_do'
        )
        db.session.add(item)
        
    db.session.commit()
    
    return jsonify({
        'success': True,
        'sprint_id': sprint.id,
        'target_velocity': target_velocity
    })

@agile_bp.route('/api/agile/kanban/move', methods=['POST'])
@login_required
def move_kanban_card():
    """API for moving Kanban card and awarding XP on completion"""
    user_id = session['user_id']
    data = request.get_json(silent=True) or {}
    
    backlog_item_id = data.get('backlog_item_id')
    new_status = data.get('status')
    
    if not backlog_item_id or new_status not in ['to_do', 'in_progress', 'done']:
        return jsonify({'error': 'Invalid backlog_item_id or status.'}), 400
        
    item = db.session.get(SprintBacklogItem, backlog_item_id)
    if not item or item.sprint.user_id != user_id:
        return jsonify({'error': 'Sprint backlog item not found.'}), 404
        
    sprint = item.sprint
    if sprint.is_completed:
        return jsonify({'error': 'Cannot modify items in a completed sprint.'}), 400
        
    old_status = item.status
    if old_status == new_status:
        return jsonify({'success': True, 'no_change': True})
        
    # Update status
    item.status = new_status
    
    leveled_up = False
    new_level = None
    xp_gained = 0
    sprint_just_completed = False
    
    # If moved to 'done', award XP
    if new_status == 'done' and old_status != 'done':
        # Check if already completed this module historically
        already_completed = UserMicroProgress.query.filter_by(
            user_id=user_id,
            module_id=item.module_id
        ).first()
        
        if not already_completed:
            # Save progress
            progress = UserMicroProgress(user_id=user_id, module_id=item.module_id)
            db.session.add(progress)
            
            # Award XP to user
            user = db.session.get(User, user_id)
            xp_gained = item.module.difficulty_points
            leveled_up = user.add_xp(xp_gained)
            new_level = user.level
            
        # Update sprint achieved velocity
        sprint.achieved_velocity += item.module.difficulty_points
        
        # Check if sprint is completely done
        undone = SprintBacklogItem.query.filter(
            SprintBacklogItem.sprint_id == sprint.id,
            SprintBacklogItem.status != 'done'
        ).count()
        
        if undone == 0:
            sprint.is_completed = True
            sprint_just_completed = True
            
    # If moved away from 'done' (e.g. back to in_progress), reduce achieved velocity
    elif old_status == 'done' and new_status != 'done':
        sprint.achieved_velocity = max(0, sprint.achieved_velocity - item.module.difficulty_points)
        
    db.session.commit()
    
    return jsonify({
        'success': True,
        'item_id': item.id,
        'status': item.status,
        'sprint_completed': sprint.is_completed,
        'sprint_just_completed': sprint_just_completed,
        'achieved_velocity': sprint.achieved_velocity,
        'xp_gained': xp_gained,
        'leveled_up': leveled_up,
        'new_level': new_level
    })

@agile_bp.route('/api/agile/stats', methods=['GET'])
@login_required
def get_agile_stats():
    """Retrieve user experience, badges, levels, and GitHub-style commits calendar grid"""
    user_id = session['user_id']
    user = db.session.get(User, user_id)
    
    # Calculate unlocked badges
    completed_modules = UserMicroProgress.query.filter_by(user_id=user_id).all()
    completed_ids = {item.module_id for item in completed_modules}
    
    badges = []
    
    # sol_scholar: all fundamental
    fund_modules = MicroModule.query.filter_by(category='fundamental').all()
    if fund_modules and all(m.id in completed_ids for m in fund_modules):
        badges.append({
            'id': 'sol_scholar',
            'name': 'Solvency Scholar',
            'description': 'Mastered all fundamental solvency and efficiency modules.',
            'icon': '🏆'
        })
        
    # reg_master: all technical
    tech_modules = MicroModule.query.filter_by(category='technical').all()
    if tech_modules and all(m.id in completed_ids for m in tech_modules):
        badges.append({
            'id': 'reg_master',
            'name': 'Regime Master',
            'description': 'Mastered all technical price crossover and RSI regime modules.',
            'icon': '⚡'
        })
        
    # sec_spec: all industry
    ind_modules = MicroModule.query.filter_by(category='industry').all()
    if ind_modules and all(m.id in completed_ids for m in ind_modules):
        badges.append({
            'id': 'sec_spec',
            'name': 'Sector Specialist',
            'description': 'Mastered advanced multi-domain sector alignment benchmarks.',
            'icon': '🧬'
        })
        
    # Generate weekly commits calendar grid for last 28 days
    commits = {}
    today = datetime.now(timezone.utc).date()
    for i in range(28):
        date_str = (today - timedelta(days=i)).isoformat()
        commits[date_str] = 0
        
    for progress in completed_modules:
        date_str = progress.completed_at.date().isoformat()
        if date_str in commits:
            commits[date_str] += 1
            
    commits_grid = [{'date': d, 'count': c} for d, c in sorted(commits.items())]
    
    return jsonify({
        'xp': user.xp,
        'level': user.level,
        'xp_to_next': 100 - (user.xp % 100),
        'badges': badges,
        'commits_grid': commits_grid
    })
