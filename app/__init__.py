"""
EquityLab - Flask Application Factory
A data-driven web application for explainable stock analysis in Indian markets.
"""
from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
import logging
import sys
import sys
from datetime import datetime, timedelta
import uuid
import json
import os

# Import database and models
from app.models import db, User, UserProgress, QuizAttempt, AnalysisHistory

# Import extensions
from app.extensions import cache, make_celery

# Import analysis services
from app.services.data_fetcher import fetch_stock_data
from app.services.data_normalizer import normalize_stock_data
from app.services.fundamental_analyzer import analyze_fundamentals
from app.services.insight_attributor import attribute_fundamental_insights, attribute_technical_insights
from app.services.technical_analyzer import analyze_technical
from app.services.signal_aligner import align_signals
from app.services.industry_analyzer import analyze_industry
from app.services.industry_company_attributor import classify_industry_company_attribution
from app.services.current_affairs_context import get_current_affairs_context
from app.services.quiz_generator import QuizGenerator


def create_app():
    """
    Application factory function to create and configure the Flask app.
    
    Returns:
        Flask: Configured Flask application instance
    """
    # Detect serverless environment reliably
    is_serverless = any([
        os.environ.get('VERCEL') == '1',
        os.environ.get('VERCEL_ENV'),
        os.environ.get('VERCEL_URL'),
        os.environ.get('AWS_EXECUTION_ENV')
    ])

    # Testing envs may render serverless paths inappropriate (memory backend issues).
    # If CI or PyTest is detected, force non-serverless mode to enable eager execution
    # and avoid Celery backend imports during tests.
    if os.environ.get('CI') or os.environ.get('PYTEST_CURRENT_TEST'):
        is_serverless = False
    # Extra guard for pytest environments: explicitly disable serverless to avoid memory backend
    if 'pytest' in sys.modules:
        is_serverless = False

    app = Flask(
        __name__,
        static_folder='static',
        static_url_path='/static',
        template_folder='templates',
        instance_path='/tmp/instance' if is_serverless else None
    )
    
    # Basic configuration
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['DEBUG'] = True
    app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0  # Disable caching in development
    
    # Database configuration
    # Check for Postgres or fall back to sqlite. Store in /tmp on Vercel.
    database_url = os.environ.get('DATABASE_URL')
    if not database_url:
        if is_serverless:
            database_url = 'sqlite:////tmp/equitylab.db'
        else:
            database_url = 'sqlite:///equitylab.db'
            
    app.config['SQLALCHEMY_DATABASE_URI'] = database_url
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize database
    db.init_app(app)
    
    # Create tables
    with app.app_context():
        db.create_all()
        
    # Configure Celery (serverless/test-safe mode)
    # In serverless/CI/test environments, disable Celery entirely and run synchronously
    has_redis = bool(os.environ.get('REDIS_URL'))
    if is_serverless or not has_redis or os.environ.get('CI') or os.environ.get('PYTEST_CURRENT_TEST') or ('pytest' in sys.modules):
        app.config['DISABLE_CELERY'] = True
        class _DummyCelery:
            def AsyncResult(self, task_id):
                class _R:
                    state = 'SUCCESS'
                    info = {'message': 'completed', 'current': 1, 'total': 1}
                return _R()
        celery = _DummyCelery()
    else:
        app.config['DISABLE_CELERY'] = False
        app.config['broker_url'] = os.environ.get('REDIS_URL', 'redis://localhost:6379/0')
        app.config['result_backend'] = os.environ.get('REDIS_URL', 'redis://localhost:6379/1')
        celery = make_celery(app)
    
    # Configure Cache
    if is_serverless:
        app.config['CACHE_TYPE'] = 'SimpleCache'
        app.config.pop('CACHE_REDIS_URL', None)
    else:
        app.config['CACHE_TYPE'] = 'RedisCache'
        app.config['CACHE_REDIS_URL'] = os.environ.get('REDIS_URL', 'redis://localhost:6379/2')
    app.config['CACHE_DEFAULT_TIMEOUT'] = 3600
    cache.init_app(app)
    
    # Configure logging
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)
    
    # Helper functions for authentication and user management
    def get_current_user():
        """Get current logged-in user or None"""
        if 'user_id' in session:
            return User.query.get(session['user_id'])
        return None
    
    def login_user(user):
        """Log in a user"""
        session['user_id'] = user.id
        session['username'] = user.username
        session['authenticated'] = True
        user.last_login = datetime.utcnow()
        db.session.commit()
    
    def logout_user():
        """Log out current user"""
        session.clear()
    
    def get_or_create_progress(user_id):
        """Get or create user progress record"""
        progress = UserProgress.query.filter_by(user_id=user_id).first()
        if not progress:
            progress = UserProgress(user_id=user_id)
            db.session.add(progress)
            db.session.commit()
        return progress
    
    def track_analysis(user_id, ticker, company_name=''):
        """Track an analysis run"""
        try:
            # Update progress
            progress = get_or_create_progress(user_id)
            progress.analyses_run += 1
            
            # Add to history
            history = AnalysisHistory(
                user_id=user_id,
                ticker=ticker,
                company_name=company_name
            )
            db.session.add(history)
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            logger.error(f"Error tracking analysis for user {user_id}: {str(e)}")
    
    def track_section_visit(user_id, section_id):
        """Track section visit"""
        progress = get_or_create_progress(user_id)
        progress.add_section_visited(section_id)
        db.session.commit()
    
    def get_user_stats(user_id):
        """Get user statistics"""
        progress = get_or_create_progress(user_id)
        return {
            'analyses_run': progress.analyses_run,
            'sections_visited': progress.get_sections_visited(),
            'quiz_attempts': progress.quiz_total_attempts,
            'quiz_accuracy': progress.get_quiz_accuracy()
        }
    
    # ===================================================================
    # AUTHENTICATION ROUTES
    # ===================================================================
    
    @app.route('/register', methods=['GET', 'POST'])
    def register():
        """User registration"""
        if request.method == 'POST':
            username = request.form.get('username', '').strip()
            password = request.form.get('password', '')
            email = request.form.get('email', '').strip()
            
            # Validation
            if not username or not password:
                flash('Username and password are required', 'danger')
                return render_template('register.html')
            
            if len(username) < 3:
                flash('Username must be at least 3 characters', 'danger')
                return render_template('register.html')
            
            if len(password) < 6:
                flash('Password must be at least 6 characters', 'danger')
                return render_template('register.html')
            
            # Check if username exists
            existing_user = User.query.filter_by(username=username).first()
            if existing_user:
                flash('Username already taken', 'danger')
                return render_template('register.html')
            
            # Create user
            user = User(username=username, email=email if email else None)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            
            # Create progress record
            get_or_create_progress(user.id)
            
            # Log in the user
            login_user(user)
            
            flash(f'Welcome to EquityLab, {username}!', 'success')
            return redirect(url_for('index'))
        
        return render_template('register.html')
    
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        """User login"""
        if request.method == 'POST':
            username = request.form.get('username', '').strip()
            password = request.form.get('password', '')
            
            if not username or not password:
                flash('Username and password are required', 'danger')
                return render_template('login.html')
            
            user = User.query.filter_by(username=username).first()
            
            if user and user.check_password(password):
                login_user(user)
                flash(f'Welcome back, {username}!', 'success')
                
                # Redirect to next page or dashboard
                next_page = request.args.get('next')
                return redirect(next_page if next_page else url_for('dashboard'))
            else:
                flash('Invalid username or password', 'danger')
        
        return render_template('login.html')
    
    @app.route('/logout')
    def logout():
        """User logout"""
        logout_user()
        flash('You have been logged out', 'info')
        return redirect(url_for('landing'))
    
    @app.route('/dashboard')
    def dashboard():
        """User dashboard - requires authentication"""
        user = get_current_user()
        if not user:
            flash('Please log in to view your dashboard', 'warning')
            return redirect(url_for('login'))
        
        # Get user statistics
        progress = get_or_create_progress(user.id)
        
        # Get recent analyses
        recent_analyses = AnalysisHistory.query.filter_by(user_id=user.id)\
            .order_by(AnalysisHistory.run_at.desc())\
            .limit(10)\
            .all()
        
        # Calculate 30-day streak data
        thirty_days_ago = datetime.utcnow() - timedelta(days=30)
        activity_records = AnalysisHistory.query.filter(
            AnalysisHistory.user_id == user.id,
            AnalysisHistory.run_at >= thirty_days_ago
        ).all()
        
        # Build activity map (YYYY-MM-DD -> count)
        activity_map = {}
        for record in activity_records:
            day_str = record.run_at.strftime('%Y-%m-%d')
            activity_map[day_str] = activity_map.get(day_str, 0) + 1
            
        # Generate list of last 30 dates for the grid
        last_30_days = []
        for i in range(29, -1, -1):
            d = datetime.utcnow() - timedelta(days=i)
            last_30_days.append(d.strftime('%Y-%m-%d'))
            
        # Get quiz statistics
        total_quizzes = QuizAttempt.query.filter_by(user_id=user.id).count()
        correct_quizzes = QuizAttempt.query.filter_by(user_id=user.id, is_correct=True).count()
        
        stats = {
            'analyses_run': progress.analyses_run,
            'sections_visited': progress.get_sections_visited(),
            'sections_mastered': len(progress.get_sections_visited()),
            'quiz_attempts': progress.quiz_total_attempts,
            'quiz_accuracy': progress.get_quiz_accuracy(),
            'recent_analyses': recent_analyses,
            'activity_map': activity_map,
            'last_30_days': last_30_days
        }
        
        return render_template('dashboard.html', user=user, stats=stats)
    
    @app.route('/learn')
    def learn():
        """Learning hub with categorized quizzes"""
        user = get_current_user()
        
        # Quiz data organized by category
        quiz_categories = {
            'industry': {
                'name': 'Industry Analysis',
                'difficulty': 'Beginner',
                'questions': 2,
                'description': 'Learn about industry context, cyclicality, and sector norms'
            },
            'fundamental': {
                'name': 'Fundamental Metrics',
                'difficulty': 'Beginner',
                'questions': 3,
                'description': 'Master P/E ratios, ROIC, revenue growth, and financial health'
            },
            'technical': {
                'name': 'Technical Indicators',
                'difficulty': 'Intermediate',
                'questions': 2,
                'description': 'Understand RSI, moving averages, and price patterns'
            }
        }
        
        # Get user's quiz performance if logged in
        quiz_performance = {}
        if user:
            for category in quiz_categories.keys():
                attempts = QuizAttempt.query.filter_by(user_id=user.id, section=category).count()
                correct = QuizAttempt.query.filter_by(user_id=user.id, section=category, is_correct=True).count()
                quiz_performance[category] = {
                    'attempts': attempts,
                    'correct': correct,
                    'accuracy': round((correct / attempts * 100) if attempts > 0 else 0, 1)
                }
        
        return render_template('learn.html', user=user, categories=quiz_categories, performance=quiz_performance)
    
    @app.route('/learn/quiz')
    def quiz():
        """Interactive quiz page"""
        user = get_current_user()
        topic = request.args.get('topic', 'fundamental')
        difficulty = request.args.get('difficulty', 'beginner')
        
        # Validate topic
        valid_topics = ['industry', 'fundamental', 'technical']
        if topic not in valid_topics:
            topic = 'fundamental'
        
        # Validate difficulty
        valid_difficulties = ['beginner', 'intermediate']
        if difficulty not in valid_difficulties:
            difficulty = 'beginner'
        
        return render_template('quiz.html', user=user, topic=topic, difficulty=difficulty)
    
    @app.route('/api/generate-quiz', methods=['POST'])
    def api_generate_quiz():
        """Generate a quiz using GenAI"""
        data = request.json
        topic = data.get('topic', 'fundamental')
        difficulty = data.get('difficulty', 'beginner')
        
        # Get user context if logged in
        context = None
        user = get_current_user()
        if user:
            # Get user's recent analyses for context
            recent_analyses = AnalysisHistory.query.filter_by(user_id=user.id).order_by(AnalysisHistory.run_at.desc()).limit(5).all()
            if recent_analyses:
                context = {
                    'recent_tickers': [a.ticker for a in recent_analyses]
                }
        
        # Generate quiz
        quiz_gen = QuizGenerator()
        questions = quiz_gen.generate_quiz(topic, difficulty, context)
        
        return jsonify({'questions': questions})
    
    @app.route('/api/submit-quiz-answer', methods=['POST'])
    def api_submit_quiz_answer():
        """Submit a quiz answer and track it"""
        data = request.json
        topic = data.get('topic')
        question_index = data.get('question_index')
        selected_answer = data.get('selected_answer')
        correct_answer = data.get('correct_answer')
        
        is_correct = (selected_answer == correct_answer)
        
        user = get_current_user()
        if user:
            # Track quiz attempt in database
            progress = get_or_create_progress(user.id)
            progress.quiz_total_attempts += 1
            if is_correct:
                progress.quiz_correct_answers += 1
            
            # Store individual attempt
            attempt = QuizAttempt(
                user_id=user.id,
                section=topic,
                question_key=f"{topic}_q{question_index}",
                selected_answer=selected_answer,
                is_correct=is_correct
            )
            db.session.add(attempt)
            db.session.commit()
            
            return jsonify({
                'success': True,
                'is_correct': is_correct,
                'total_attempts': progress.quiz_total_attempts,
                'accuracy': progress.get_quiz_accuracy()
            })
        else:
            # Guest user - no persistence
            return jsonify({
                'success': True,
                'is_correct': is_correct,
                'guest': True
            })
    
    @app.route('/profile', methods=['GET', 'POST'])
    def profile():
        """User profile and settings"""
        user = get_current_user()
        if not user:
            flash('Please log in to view your profile', 'warning')
            return redirect(url_for('login'))
        
        if request.method == 'POST':
            # Update dark mode preference
            dark_mode = request.form.get('dark_mode') == 'on'
            user.dark_mode = dark_mode
            db.session.commit()
            flash('Settings updated successfully', 'success')
        
        return render_template('profile.html', user=user)
    
    # ===================================================================
    # MAIN APPLICATION ROUTES
    # ===================================================================
    
    # Landing page route
    @app.route('/')
    def landing():
        """
        Render the landing page explaining EquityLab.
        """
        return render_template('landing.html')
    
    # Analysis app route - renders the main analysis form
    @app.route('/app')
    def index():
        """
        Render the analysis application interface.
        Allows both authenticated and guest users.
        """
        user = get_current_user()
        if user:
            stats = get_user_stats(user.id)
            return render_template('index.html', user=user, user_stats=stats)
        else:
            # Guest user
            return render_template('index.html', user=None, user_stats={
                'analyses_run': 0,
                'sections_visited': [],
                'quiz_attempts': 0,
                'quiz_accuracy': 0
            })
    
    def clean_json_types(obj):
        """Recursively convert numpy types & NaNs to standard JSON-serializable Python types."""
        if isinstance(obj, dict):
            return {str(k): clean_json_types(v) for k, v in obj.items()}
        elif isinstance(obj, (list, tuple)):
            return [clean_json_types(i) for i in obj]
        elif hasattr(obj, 'item') and callable(getattr(obj, 'item')):
            # Numpy numeric types have an `.item()` method that returns standard Python scalar
            try:
                val = obj.item()
                import math
                if isinstance(val, float) and (math.isnan(val) or math.isinf(val)):
                    return None
                return val
            except Exception:
                return str(obj)
        else:
            import math
            import pandas as pd
            if isinstance(obj, pd.Timestamp):
                return obj.isoformat()
            if isinstance(obj, float) and (math.isnan(obj) or math.isinf(obj)):
                return None
        return obj

    # Analysis route - handles form submission
    @app.route('/run-analysis', methods=['POST'])
    def run_analysis():
        """
        Handle stock analysis form submission.
        Orchestrates the complete analysis pipeline:
        1. Fetch raw stock data
        2. Normalize into snapshot
        3. Run requested analyses
        4. Return structured results
        """
        # Initialize safe defaults
        stock_ticker = ''
        analysis_types = []
        try:
            # Extract form data
            stock_ticker = request.form.get('stock_ticker', '').strip().upper()
            
            # Validate ticker
            if not stock_ticker:
                return jsonify({
                    'status': 'error',
                    'message': 'Stock ticker is required',
                    'data': None
                }), 400
            
            # Track user analysis
            user = get_current_user()
            if user:
                # For authenticated users, track properly with company name
                # We'll get company name from snapshot later
                pass
            
            # Extract selected analysis types
            analysis_types = request.form.getlist('analysis_types')
            
            # Guided mode: use sensible, pre-defined weights and do not expose user-editable weights
            metric_weights = {
                'roe': 40.0,
                'revenue_growth': 30.0,
                'debt_equity': 30.0,
                'pe_ratio': 0.0,
                'rsi': 0.0,
                'moving_average': 0.0,
            }
            
            # If running in a serverless/CI environment with Celery disabled, run synchronously
            disable_celery = app.config.get('DISABLE_CELERY', False) or is_serverless
            if disable_celery:
                logger.info("Running synchronous guided analysis (no Celery) due to environment")
                from app.tasks import run_analysis_task
                class _DummyTask:
                    def update_state(self, state, meta):
                        pass
                dummy = _DummyTask()
                result = run_analysis_task.run(dummy, stock_ticker, analysis_types, metric_weights)
                cleaned_result = clean_json_types(result)
                return jsonify(cleaned_result)

            # Log the request
            logger.info("=" * 60)
            logger.info("Stock Analysis Request")
            logger.info("=" * 60)
            logger.info(f"Ticker: {stock_ticker}")
            logger.info(f"Analysis Types: {analysis_types}")
            logger.info(f"Metric Weights: (guided defaults)")
            
            # Dispatch to Celery background task
            from app.tasks import run_analysis_task
            task = run_analysis_task.delay(stock_ticker, analysis_types, metric_weights)

            # Track analysis for authenticated users
            if user:
                track_analysis(user.id, stock_ticker, "")

            logger.info(f"Dispatched Celery task {task.id} for {stock_ticker}")

            if task.ready():
                result = task.get()
                # Clean up any lingering numpy types for safe serialization
                cleaned_result = clean_json_types(result)
                return jsonify(cleaned_result)

            return jsonify({
                'status': 'accepted',
                'task_id': task.id,
                'ticker': stock_ticker
            }), 202
        except Exception as e:
            # Fallback: try to run the analysis synchronously using a dummy task object
            logger.error(f"Error dispatching analysis task: {e}. Trying synchronous fallback.")
            try:
                from app.tasks import run_analysis_task
                class _DummyTask:
                    def update_state(self, state, meta):
                        pass
                dummy = _DummyTask()
                result = run_analysis_task.run(dummy, stock_ticker, analysis_types, metric_weights)
                cleaned_result = clean_json_types(result)
                return jsonify(cleaned_result)
            except Exception as e2:
                logger.error(f"Synchronous fallback failed: {e2}")
                return jsonify({
                    'status': 'error',
                    'message': 'Analysis could not be executed at this time. Please try again later.'
                }), 500

    @app.route('/api/task-status/<task_id>', methods=['GET'])
    def task_status(task_id):
        """Poll the status of a Celery background task."""
        from app.extensions import celery
        task = celery.AsyncResult(task_id)
        
        if task.state == 'PENDING':
            response = {
                'state': task.state,
                'message': 'Queued for processing...',
                'current': 0, 'total': 1
            }
        elif task.state != 'FAILURE':
            # SUCCESS or PROGRESS state
            response = {
                'state': task.state,
                'message': task.info.get('message', '') if isinstance(task.info, dict) else '',
                'current': task.info.get('current', 0) if isinstance(task.info, dict) else 0,
                'total': task.info.get('total', 1) if isinstance(task.info, dict) else 1
            }
            if task.state == 'SUCCESS':
                response['result'] = task.info
        else:
            response = {
                'state': task.state,
                'message': str(task.info)
            }
        
        # Clean numpy types for safe serialization
        cleaned_response = clean_json_types(response)
        return jsonify(cleaned_response)
    
    # User stats endpoint
    @app.route('/api/user-stats', methods=['GET'])
    def user_stats():
        """
        Get current user's progress statistics.
        """
        user = get_current_user()
        if user:
            stats = get_user_stats(user.id)
            return jsonify({
                'user_id': user.username,
                'stats': stats
            })
        else:
            return jsonify({
                'user_id': 'guest',
                'stats': {
                    'analyses_run': 0,
                    'sections_visited': [],
                    'quiz_attempts': 0,
                    'quiz_accuracy': 0
                }
            })
    
    # Track section visit endpoint
    @app.route('/api/track-section', methods=['POST'])
    def track_section():
        """
        Track when a user visits a section.
        """
        section = request.json.get('section')
        if section:
            user = get_current_user()
            if user:
                track_section_visit(user.id, section)
            return jsonify({'status': 'success'})
        return jsonify({'status': 'error', 'message': 'Section name required'}), 400
    
    # Submit quiz answer endpoint
    @app.route('/api/submit-quiz', methods=['POST'])
    def submit_quiz():
        """
        Record quiz attempt and return feedback.
        """
        data = request.json
        section = data.get('section')
        question_id = data.get('question_id')
        selected_answer = data.get('answer')
        correct_answer = data.get('correct')
        
        is_correct = (selected_answer == correct_answer)
        
        user = get_current_user()
        if user:
            # Track quiz attempt in database
            progress = get_or_create_progress(user.id)
            progress.quiz_total_attempts += 1
            if is_correct:
                progress.quiz_correct_answers += 1
            
            # Store individual attempt
            attempt = QuizAttempt(
                user_id=user.id,
                section=section,
                question_key=question_id,
                selected_answer=selected_answer,
                is_correct=is_correct
            )
            db.session.add(attempt)
            db.session.commit()
            
            return jsonify({
                'is_correct': is_correct,
                'total_attempts': progress.quiz_total_attempts,
                'accuracy': progress.get_quiz_accuracy()
            })
        else:
            # Guest user - no persistence
            return jsonify({
                'is_correct': is_correct,
                'total_attempts': 0,
                'accuracy': 0
            })
    
    @app.route('/api/update-theme', methods=['POST'])
    def update_theme():
        """
        Update user's theme preference.
        """
        user = get_current_user()
        if not user:
            return jsonify({'success': False, 'message': 'Not authenticated'}), 401
        
        data = request.json
        theme = data.get('theme')
        
        if theme not in ['light', 'dark']:
            return jsonify({'success': False, 'message': 'Invalid theme'}), 400
        
        user.dark_mode = (theme == 'dark')
        db.session.commit()
        
        return jsonify({'success': True, 'theme': theme})
    
    return app


# Create the app instance
app = create_app()
